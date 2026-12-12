"""Offline only. All posts, times, balances and charges below are invented."""
import io
import json
from contextlib import redirect_stderr, redirect_stdout
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import search_updates as s

DY, XHS = s.DY, s.XHS
T = "2026-12-10T12:00:00Z"
NEXT = "2026-12-11T12:00:00Z"
CAP = Decimal("0.06")
CURSOR = "c1.+/=%"
FAIL = dict(code="timeout", charged=False)


def page(name, rows=None, more=False, at=T, amount="0.02"):
    if rows is None:
        rows = [{"id": "1", "text": "咖啡"}]
    return dict(code="ok", data=dict(items=rows),
                page=dict(has_more=more, next_cursor=CURSOR if more else None, returned=len(rows),
                          cursor_expires_at="2026-12-11T13:00:00Z" if more else None),
                meta=dict(capability=s.SEARCH[name], result_status="complete" if rows else "empty",
                          fetched_at=at, replayed=False, billing=dict(amount=amount, currency="USD")))


class Search(unittest.TestCase):
    def setUp(self):
        self.state = {}
        offline = patch.object(s, "HTTPSConnection", side_effect=AssertionError("unexpected network"))
        offline.start()
        self.addCleanup(offline.stop)

    def check(self, *responses, budget=CAP, priority=XHS, at=T):
        self.calls = []

        def request(path, params, token):
            answer = responses[len(self.calls)]
            self.calls.append((path, params))
            if isinstance(answer, BaseException):
                raise answer
            return answer

        self.report = s.run("咖啡", self.state, budget, priority, request, lambda: s.instant(at))
        self.assertEqual(len(self.calls), len(responses))
        self.assertLessEqual(self.report["charged_usd"] + self.report["pending_max_usd"], budget)
        return self.report["platforms"]

    def test_two_rounds(self):
        a, b = list(s.demo())
        self.assertEqual(a["actual_spend_usd"], "0")
        for side in a["simulated"]["platforms"].values():
            self.assertEqual([r["kind"] for r in side["rows"]], ["baseline"])
        results = b["simulated"]["platforms"]
        self.assertEqual([r["kind"] for r in results[DY]["rows"]], ["new", "unknown_date"])
        self.assertEqual(results[XHS]["rows"][0]["kind"], "older_first_seen")
        self.assertEqual(results[XHS]["duplicates"], 2)
        self.assertEqual(results[DY]["duplicates"], 1)
        self.assertEqual(b["simulated"]["charged_usd"], CAP)

    def test_first_pages_then_one_extra_only(self):
        sides = self.check(page(DY, more=True), page(XHS, more=True), page(DY, more=True),
                           priority=DY, budget=Decimal("1"))
        params = dict(query="咖啡", sort="latest")
        self.assertEqual(self.calls, [("douyin/videos/search", params), ("xiaohongshu/notes/search", params),
                                      ("douyin/videos/search", dict(params, cursor=CURSOR))])
        self.assertEqual(sides[DY]["pages"], 2)
        self.assertEqual(sides[DY]["coverage"], "incomplete")
        next_round = self.check(page(DY, at=NEXT), page(XHS, at=NEXT), at=NEXT)
        self.assertEqual(next_round[DY]["first_gap"], sides[DY]["first_gap"])
        self.assertNotIn("cursor", self.calls[0][1])

    def test_ids_dates_and_caption(self):
        self.check(page(DY), page(XHS))
        rows = [{"id": "00092233720368547758081", "published_at": T, "text": "caption", "url": "https://example.org"},
                {"id": 123, "published_at": NEXT}, {"published_at": NEXT},
                {"id": "2", "published_at": "2026-12-12T00:00:00Z"},
                {"id": "3", "published_at": "2026-12-11"}, {"id": "4", "published_at": "2026-12-11T12:30:00+08:00"}]
        side = self.check(page(DY, rows, at=NEXT), page(XHS, at=NEXT), at=NEXT)[DY]
        self.assertEqual([r["kind"] for r in side["rows"]],
                         ["older_first_seen", "missing_id", "missing_id", "unknown_date", "unknown_date", "new"])
        self.assertEqual(side["rows"][0]["id"], rows[0]["id"])
        self.assertEqual(side["rows"][0]["title"], "caption")
        self.assertEqual(side["rows"][0]["url"], rows[0]["url"])
        self.assertEqual(len(self.state[DY]["seen"]), 5)

    def test_empty_vs_failure_and_recovery(self):
        self.check(page(DY), page(XHS))
        sides = self.check(FAIL, page(XHS, [], at=NEXT), at=NEXT)
        self.assertIsNone(sides[DY]["rows"])
        self.assertEqual(sides[XHS]["status"], "empty")
        self.assertEqual(sides[XHS]["charged_usd"], s.PRICE)
        self.assertEqual(s.instant(self.state[DY]["observed"]), s.instant(T))
        self.assertEqual(s.instant(self.state[XHS]["observed"]), s.instant(NEXT))
        recovered = self.check(page(DY, [{"id": "2", "published_at": NEXT}], at=NEXT), page(XHS, at=NEXT), at=NEXT)
        self.assertEqual(recovered[DY]["rows"][0]["kind"], "new")
        self.assertIsNotNone(recovered[DY]["first_gap"])

    def test_no_extra_after_failure(self):
        sides = self.check(FAIL, page(XHS, more=True))
        self.assertNotIn("observed", self.state[DY])
        self.assertEqual(sides[XHS]["coverage"], "incomplete")
        sides = self.check(page(DY), page(XHS, [{"id": "2"}], more=True, at=NEXT), FAIL, at=NEXT)
        self.assertEqual(sides[XHS]["status"], "partial")
        self.assertEqual(sides[XHS]["pages"], 1)
        self.assertEqual(sides[XHS]["rows"][0]["id"], "2")
        self.assertNotIn("2", self.state[XHS]["seen"])
        self.assertEqual(s.instant(self.state[XHS]["observed"]), s.instant(T))

    def test_bad_or_stale_page_does_not_move_checkpoint(self):
        self.check(page(DY, at=NEXT), page(XHS, at=NEXT), at=NEXT)
        invalid = page(DY, at=NEXT)
        del invalid["data"]
        result = self.check(invalid, page(XHS, [{"id": "2"}]), at=NEXT)
        self.assertEqual(result[DY]["status"], "unavailable")
        self.assertEqual(result[DY]["charged_usd"], s.PRICE)
        self.assertEqual(result[XHS]["warning"], "older_snapshot")
        self.assertEqual(s.instant(self.state[XHS]["observed"]), s.instant(NEXT))
        self.assertNotIn("2", self.state[XHS]["seen"])

    def test_receipt_replay_and_balance_drop(self):
        replay = page(DY, amount="0")
        replay["meta"]["replayed"] = True
        self.check(replay)
        self.assertEqual(self.report["pending_max_usd"], s.PRICE)
        dy = page(DY)
        dy["meta"]["billing"]["balance_after"] = "0.01"
        result = self.check(dy)
        self.assertEqual(result[XHS]["status"], "unavailable")
        self.assertEqual(self.report["stop"], "budget")

    def test_unknown_or_interrupted_stops(self):
        for error in (TimeoutError(), KeyboardInterrupt(), dict(code="settlement_unknown", charged=None),
                      page(XHS, amount=None), page(XHS, amount="NaN"), page(XHS, amount="-1")):
            with self.subTest(error=type(error)):
                sides = self.check(page(DY, more=True), error, priority=DY)
                self.assertEqual(self.report["pending_max_usd"], s.PRICE)
                self.assertEqual(self.report["charged_usd"], s.PRICE)
                self.assertTrue(sides[XHS]["check_idempotency_key"])
                self.assertNotIn("observed", self.state[XHS])
                self.assertIn("observed", self.state[DY])
        sides = self.check(TimeoutError())
        self.assertIsNone(sides[XHS]["rows"])

    def test_budget_and_actual_charges(self):
        self.check(budget=Decimal("0.039"))
        self.check(page(DY), page(XHS, more=True), budget=Decimal("0.04"))
        self.assertEqual(self.report["stop"], "budget")
        self.check(page(DY, amount="0"), page(XHS, more=True), page(XHS), budget=Decimal("0.04"))
        self.assertEqual(self.report["charged_usd"], Decimal("0.04"))
        self.check(dict(code="insufficient_balance", charged=False))
        self.assertEqual(self.report["charged_usd"], 0)
        self.check(dict(code="invalid_params", charged=True, amount="0.01"), page(XHS))
        self.assertEqual(self.report["charged_usd"], Decimal("0.03"))

    def test_cursor_missing_or_expired(self):
        for field, bad in (("next_cursor", None), ("cursor_expires_at", T), ("cursor_expires_at", None)):
            answer = page(XHS, more=True)
            answer["page"][field] = bad
            sides = self.check(page(DY), answer)
            self.assertEqual(sides[XHS]["coverage"], "incomplete")
            self.assertEqual(self.report["stop"], "no_valid_cursor")

    def test_live_requires_explicit_consent(self):
        with patch.dict(s.os.environ, {}, clear=True), redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            for args in ([], ["咖啡"], ["咖啡", "--max-spend", "0.06"]):
                with patch("sys.argv", ["script"] + args):
                    s.main()
            for args in (["--yes"], ["--yes", "--max-spend", "0.06"], ["--y", "--max-spend", "0.06"]):
                with patch("sys.argv", ["script", "咖啡"] + args), self.assertRaises(SystemExit):
                    s.main()
            with patch.dict(s.os.environ, DATAXAPI_API_KEY="fake-only"):
                for args in (["--yes"], ["--yes", "--max-spend", "0.03"], ["--y", "--max-spend", "0.06"]):
                    with patch("sys.argv", ["script", "咖啡"] + args), self.assertRaises(SystemExit):
                        s.main()

    def test_headers_scope_and_condition_isolation(self):
        budget = {period: dict(remaining=None) for period in ("daily", "monthly", "total")}
        account = dict(code="ok", data=dict(currency="USD", balance="1", key=dict(scopes=None, budget=budget)))
        with TemporaryDirectory() as root, patch.object(Path, "home", return_value=Path(root)), \
                patch.dict(s.os.environ, DATAXAPI_API_KEY="fake-only"), patch.object(s, "HTTPSConnection") as https:
            conn = https.return_value
            response = conn.getresponse.return_value
            response.status = 200
            tokens = set()
            for topic, kind in [("咖啡", "baseline"), ("咖啡", None), ("露营", "baseline")]:
                response.read.side_effect = [json.dumps(body) for body in (account, page(DY), page(XHS))]
                with patch("sys.argv", ["script", topic, "--max-spend", "0.04", "--yes"]), redirect_stdout(io.StringIO()) as out:
                    s.main()
                self.assertNotIn("fake-only", out.getvalue())
                rows = json.loads(out.getvalue())["platforms"][DY]["rows"]
                self.assertEqual([r["kind"] for r in rows], [kind] if kind else [])
                for call in conn.request.call_args_list[-2:]:
                    headers = call.kwargs["headers"]
                    self.assertEqual(headers["X-Source"], s.SOURCE)
                    self.assertEqual(headers["X-Max-Price"], "0.02")
                    tokens.add(headers["Idempotency-Key"])
            self.assertEqual(len(tokens), 6)
            files = list(Path(root).rglob("*.json"))
            self.assertEqual(len(files), 2)
            for file in files:
                self.assertEqual(set(json.loads(file.read_text())[DY]), {"observed", "seen"})
                self.assertNotIn("fake-only", file.read_text())
            for problem in ("limit", "scope"):
                budget["daily"]["remaining"] = "0.01" if problem == "limit" else None
                account["data"]["key"]["scopes"] = [s.SEARCH[DY]] if problem == "scope" else None
                response.read.side_effect = [json.dumps(account)]
                with patch("sys.argv", ["script", topic, "--max-spend", "0.06", "--yes"]), \
                        redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                    s.main()
                self.assertEqual(conn.request.call_args.args[1], "/v1/account")


if __name__ == "__main__":
    unittest.main()
