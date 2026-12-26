"""Compare a fixed roster, one snapshot per ISO week. Run from the same folder."""
import argparse
import csv
import re
import sys
from datetime import date, timedelta
from pathlib import Path

from dataxapi import Api, ApiError, cell, need_key


def recent(items):
    posts = {p["id"]: p for p in items if p.get("id") and p.get("published_at")}
    return sorted(posts.values(), key=lambda p: p["published_at"], reverse=True)[:3]


def report(api, accounts, today):
    def path(day):
        return Path(day.strftime("creators-%G-W%V.csv"))

    previous = {}
    last = path(today - timedelta(days=7))
    if last.exists():
        with last.open(encoding="utf-8-sig", newline="") as f:
            previous = {(r["account"], r["post"]): r for r in csv.DictReader(f)}
    selected = {}
    for account in accounts:
        page = api.call("douyin.users.videos.list", id=account, max_price="0.002")
        for post in recent(page["data"]["items"]):
            selected[account, post["id"]] = "latest"
        # Refresh last week's three even if they have fallen off the first page.
        prior = [key for key, r in previous.items() if key[0] == account and r["group"] == "latest"]
        for key in prior[:3]:
            selected.setdefault(key, "prior")
    ids = list(dict.fromkeys(post for _, post in selected))
    if not ids:
        sys.exit("No dated posts / 没有带时间的作品")
    batch = api.call("douyin.videos.batch.get", ids=ids, max_price="0.023")
    fresh = {p["id"]: p for p in batch["data"]["items"] if p}
    output = path(today)
    with output.open("x", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["date", "account", "post", "group", "url", "likes", "comments", "prior_date", "delta_likes", "delta_comments"])
        for (account, post), group in selected.items():
            item = fresh.get(post, {})
            m = item.get("metrics") or {}
            old = previous.get((account, post), {})

            def change(key):
                if old.get(key) and m.get(key) is not None:
                    return m[key] - int(old[key])

            writer.writerow(map(cell, [today, account, post, group, item.get("url"), m.get("likes"), m.get("comments"),
                                       old.get("date"), change("likes"), change("comments")]))
    print(output, len(ids), "requested / 已查", len(fresh), "returned / 取到")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roster", help="One Douyin sec_uid per line / 每行一个抖音 sec_uid")
    parser.add_argument("--yes", action="store_true")
    parser.add_argument("--english", action="store_true", help="Use English API errors and key instructions")
    args = parser.parse_args()
    accounts = Path(args.roster).read_text(encoding="utf-8-sig").split()
    if not 1 <= len(accounts) <= 3 or len(set(accounts)) != len(accounts) or not all(
            re.fullmatch(r"MS4w[\w-]+", a, re.ASCII) for a in accounts):
        parser.error("1–3 distinct sec_uid values / 请填 1 至 3 个不同的 sec_uid")
    today = date.today()
    if Path(today.strftime("creators-%G-W%V.csv")).exists():
        sys.exit("This week already exists / 本周表已存在，不重复调用")
    print("Cap / 上限 $0.029 (1–3 × $0.002 + 1 × ≤$0.023)")
    if args.yes:
        need_key("https://dataxapi.com/zh/signin/?button=gh-douyin-api")
        api = Api("gh-douyin-api")
        try:
            report(api, accounts, today)
        except ApiError as error:
            sys.exit(str(error))
        finally:
            print(f"Charged / 实扣 ${api.charged}")
