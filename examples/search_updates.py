#!/usr/bin/env python3
"""同词查抖音视频与小红书笔记。No arguments: two synthetic rounds, offline.
python3 search_updates.py 咖啡 --max-spend 0.04          # quote only
python3 search_updates.py 咖啡 --max-spend 0.04 --yes    # one live round
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from decimal import Decimal
import hashlib
from http.client import HTTPException, HTTPSConnection
import json
import os
from pathlib import Path
import re
import tempfile
from typing import NamedTuple
from urllib.parse import urlencode
import uuid

SOURCE = "gh-douyin-api-search-updates"
DY, XHS = "douyin", "xiaohongshu"
SEARCH = {DY: "douyin.videos.search", XHS: "xiaohongshu.notes.search"}
PRICE = Decimal("0.02")
SORT = "latest"


def usd(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]+(?:\.[0-9]{1,6})?", value):
        raise ValueError("Expected a nonnegative USD amount")
    return Decimal(value)


def instant(value):
    if isinstance(value, str) and re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?(?:Z|[+-]\d\d:[0-5]\d)", value):
        try:
            return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)
        except (ValueError, OverflowError):
            pass
    return None


def now():
    return datetime.now(timezone.utc)


def get(path, params=None, receipt=None):
    # One HTTPS request. Never follow redirects or retry a page.
    headers = {"Authorization": "Bearer " + os.environ["DATAXAPI_API_KEY"], "X-Source": SOURCE}
    if receipt:
        headers.update({"X-Max-Price": str(PRICE), "Idempotency-Key": receipt})
    conn = HTTPSConnection("api.dataxapi.com", timeout=120)
    try:
        conn.request("GET", "/v1/" + path + ("?" + urlencode(params) if params else ""), headers=headers)
        response = conn.getresponse()
        body = json.load(response)
        if not isinstance(body, dict) or (response.status == 200) != (body.get("code") == "ok"):
            raise ValueError("Unexpected response")
        return body
    finally:
        conn.close()


def available():
    account = get("account")["data"]
    key = account["key"]
    if account["currency"] != "USD" or (key["scopes"] is not None and not set(SEARCH.values()) <= set(key["scopes"])):
        raise ValueError("Check currency and key scope")
    limits = [usd(account["balance"])]
    for period in ("daily", "monthly", "total"):
        remaining = key["budget"][period]["remaining"]
        if remaining is not None:
            limits.append(usd(remaining))
    return min(limits)


def charge(body):
    if body["code"] == "ok":
        meta = body["meta"]
        bill = meta["billing"]
        if bill["currency"] == "USD" and meta["replayed"] is False:
            return usd(bill["amount"])
    elif body["code"] not in ("settlement_unknown", "call_in_progress"):
        if body["charged"] is False:
            return Decimal("0")
        if body["charged"] is True:
            return usd(body["amount"])
    raise ValueError("Check receipt")


class Page(NamedTuple):
    items: list
    fetched: datetime
    received: datetime
    paging: dict
    paid: Decimal


def classify(items, seen, previous):
    rows, duplicates = [], 0
    for item, page in items:
        first_seen = page.received.isoformat()
        ident = item.get("id")
        published = instant(item.get("published_at"))
        if not published or published > page.fetched:
            published = None
        if not isinstance(ident, str) or not ident.strip():
            ident, kind = None, "missing_id"
        elif ident in seen:
            duplicates += 1
            continue
        else:
            seen[ident] = first_seen
            if not previous:
                kind = "baseline"
            elif not published:
                kind = "unknown_date"
            elif published > previous:
                kind = "new"
            else:
                kind = "older_first_seen"
        title = item.get("title") or item.get("text")
        url = item.get("url")
        rows.append(dict(kind=kind, id=ident, first_seen=first_seen,
                         published_at=published.isoformat() if published else None,
                         title=title if isinstance(title, str) else None,
                         url=url if isinstance(url, str) and url.startswith(("https://", "http://")) else None))
    return rows, duplicates


def run(query, state, budget, priority=XHS, request=get, clock=now):
    started = clock()
    report = dict(query=query, sort=SORT, source=SOURCE, started=started.isoformat(),
                  priority=priority, budget_usd=budget, charged_usd=Decimal("0"), pending_max_usd=0)
    sides = report["platforms"] = {
        name: dict(previous=state.get(name, {}).get("observed"), charged_usd=Decimal("0"), pending_max_usd=0)
        for name in SEARCH
    }
    pages = {name: [] for name in SEARCH}
    left = budget

    def fetch(name, cursor=None):
        nonlocal left
        side = sides[name]
        params = dict(query=query, sort=SORT)
        if cursor is not None:
            params["cursor"] = cursor
        token = str(uuid.uuid4())
        try:
            body = request(SEARCH[name].replace(".", "/"), params, token)
            paid = charge(body)
        except (OSError, HTTPException, ValueError, KeyError, TypeError, KeyboardInterrupt) as error:
            side.update(pending_max_usd=PRICE, check_idempotency_key=token)
            report["pending_max_usd"] = PRICE
            report["stop"] = "interrupted" if isinstance(error, KeyboardInterrupt) else "check_receipt"
            return

        side["charged_usd"] += paid
        report["charged_usd"] += paid
        left -= paid
        if paid > PRICE:
            report["stop"] = "unexpected_price"
        if body["code"] != "ok":
            side["error"] = body["code"]
            if body["code"] in ("insufficient_balance", "key_budget_exceeded", "unauthorized", "account_suspended"):
                report["stop"] = body["code"]
            return
        try:
            meta, items, page = body["meta"], body["data"]["items"], body["page"]
            fetched = instant(meta["fetched_at"])
            received = clock()
            if (meta["capability"] != SEARCH[name] or not fetched or fetched > received
                    or not isinstance(items, list) or not all(isinstance(i, dict) for i in items)
                    or meta["result_status"] != ("complete" if items else "empty")
                    or not isinstance(page.get("has_more"), bool) or (not items and page["has_more"])):
                raise ValueError
            balance = meta["billing"].get("balance_after")
            if balance is not None:
                left = min(left, usd(balance))
        except (ValueError, KeyError, TypeError, AttributeError):
            side["error"] = "invalid_page"
            return
        pages[name].append(Page(items, fetched, received, page, paid))
        if body.get("warnings") or page.get("returned") != len(items):
            side["warning"] = "check_page"

    if left < 2 * PRICE:
        report["stop"] = "budget"
    else:
        try:
            for name in SEARCH:
                if "stop" in report:
                    break
                if left < PRICE:
                    report["stop"] = "budget"
                    break
                fetch(name)
            if "stop" not in report and all(pages.values()):
                page = pages[priority][0].paging
                if page["has_more"]:
                    cursor = page.get("next_cursor")
                    expiry = instant(page.get("cursor_expires_at"))
                    if left < PRICE:
                        report["stop"] = "budget"
                    elif not isinstance(cursor, str) or not cursor.strip() or not expiry or expiry <= clock():
                        report["stop"] = "no_valid_cursor"
                    else:
                        fetch(priority, cursor)
        except KeyboardInterrupt:
            report["stop"] = "interrupted"

    for name, side in sides.items():
        history = state.setdefault(name, {})
        batch = pages[name]
        side.update(pages=len(batch), status="unavailable", coverage="incomplete", rows=None, duplicates=None)
        if batch:
            observed = batch[0].fetched
            items = [(item, page) for page in batch for item in page.items]
            # A failed extra page leaves the previous checkpoint and ID list intact.
            seen = history.get("seen", {}).copy()
            previous = instant(side["previous"])
            side["rows"], side["duplicates"] = classify(items, seen, previous)
            side["status"] = "results" if items else "empty"
            side["receipts"] = [dict(fetched_at=p.fetched.isoformat(), returned=len(p.items),
                                     charged_usd=p.paid, has_more=p.paging["has_more"]) for p in batch]
            last = batch[-1].paging
            if side.get("error") or side["pending_max_usd"]:
                side["status"] = "partial"
            elif previous and observed < previous:
                side["warning"] = "older_snapshot"
            else:
                history.update(observed=observed.isoformat(), seen=seen)
                if not last["has_more"] and not last.get("next_cursor") and "warning" not in side:
                    side["coverage"] = "end_of_results"
        if side["coverage"] == "incomplete":
            history.setdefault("first_gap", started.isoformat())
        side["first_gap"] = history.get("first_gap")
    return report


def demo():
    # Entirely synthetic. These are not recordings of searches.
    state = {}
    for day in (10, 11):
        when = datetime(2026, 12, day, 12, tzinfo=timezone.utc)

        def fixture(path, params, token):
            dy = path.startswith("douyin/")
            rows = [{"id": "1", "text": "手冲咖啡", "published_at": "2026-12-09T08:00:00Z"}]
            if day == 11:
                rows.append({"id": "2", "title": "冰咖啡", "published_at":
                             "2026-12-11T01:00:00Z" if dy else "2026-12-09T01:00:00Z"})
                if dy:
                    rows.append({"id": "3", "text": "咖啡豆"})
            more = day == 11 and not dy and "cursor" not in params
            if "cursor" in params:
                rows = rows[-1:]
            return dict(code="ok", data=dict(items=rows),
                        page=dict(has_more=more, returned=len(rows), next_cursor="demo" if more else None,
                                  cursor_expires_at="2026-12-11T13:00:00Z" if more else None),
                        meta=dict(capability=path.replace("/", "."), fetched_at=when.isoformat(),
                                  result_status="complete", replayed=False, billing=dict(currency="USD", amount="0.02")))

        yield dict(mode="synthetic_offline", actual_spend_usd="0",
                   simulated=run("咖啡", state, 3 * PRICE, request=fixture, clock=lambda: when))


def show(value):
    print(json.dumps(value, ensure_ascii=False, indent=2, default=str))


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("query", nargs="?")
    parser.add_argument("--yes", action="store_true", help="authorize one live round")
    parser.add_argument("--max-spend", type=usd, help="USD for this round")
    parser.add_argument("--priority", choices=SEARCH, default=XHS)
    args = parser.parse_args()
    if args.query is None and not args.yes and args.max_spend is None:
        show(list(demo()))
        return
    if not args.query or not args.query.strip():
        parser.error("Enter one query")
    if args.max_spend is not None and args.max_spend < 2 * PRICE:
        parser.error("Reserve at least $0.04 for both first pages. No calls made.")
    if not args.yes:
        show(dict(mode="quote_only", first_pages_usd="0.04", max_usd=min(args.max_spend or 3 * PRICE, 3 * PRICE)))
        return
    if args.max_spend is None or not os.environ.get("DATAXAPI_API_KEY"):
        parser.error("Live mode requires --max-spend and DATAXAPI_API_KEY")
    folder = Path.home() / ".dataxapi" / "search-updates"
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    digest = hashlib.sha256(json.dumps([args.query, SORT]).encode()).hexdigest()
    path = folder / (digest + ".json")
    state = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    try:
        budget = min(available(), args.max_spend)
    except (KeyError, TypeError, ValueError, HTTPException, OSError, KeyboardInterrupt):
        parser.error("Check account balance, key and scopes. No searches made.")
    if budget < 2 * PRICE:
        parser.error("Not enough balance or key budget for both pages. No searches made.")
    result = run(args.query, state, budget, args.priority)
    show(result)
    with tempfile.NamedTemporaryFile(dir=folder, mode="w", encoding="utf-8", delete=False) as tmp:
        json.dump(state, tmp)
    os.replace(tmp.name, path)
    if any(side["status"] in ("unavailable", "partial") for side in result["platforms"].values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
