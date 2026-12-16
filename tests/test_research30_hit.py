import copy
import unittest
from datetime import datetime, timedelta, timezone

import challenger_hit as hit
from evidence_windows import window


class HitNetResearchTest(unittest.TestCase):
    base = datetime(2026, 12, 1, tzinfo=timezone.utc)
    names = ("mom4_z05", "trend_confirm")

    def row(self, i, move=None):
        t = self.base + timedelta(hours=i*4, minutes=5)
        s = 1 if i % 2 else -1
        start, end = window(t, 4)
        label = dict(status="EXACT", start=start.isoformat(), end=end.isoformat(),
                     graded_at=(end + timedelta(hours=1)).isoformat(),
                     log_return=s*.002 if move is None else move)
        return dict(asset="SPX", eligibility="FRESH", observed=t.isoformat(),
                    slots=[4], signals=[-s, s], labels={"4": label})

    def test_select_freeze_no_backfill_and_complete_distinct_forward(self):
        old = [self.row(i) for i in range(50)]
        preserved = copy.deepcopy(old)
        registered_at = self.base + timedelta(hours=204)
        state, result = hit.run(old, ["SPX"], self.names, registered_at, None)
        c = state["candidates"]["SPX"]
        self.assertEqual(c["variant"], "trend_confirm")
        self.assertEqual(result["assets"]["SPX"]["forward"]["exact"], 0)
        self.assertEqual(old, preserved)
        when = self.base + timedelta(hours=620)
        new = [self.row(i) for i in range(51, 151)]
        state, result = hit.run(old + new, ["SPX"], self.names, when, state)
        c = state["candidates"]["SPX"]
        self.assertEqual(c["status"], "INDEPENDENT_REPLICATION_NEEDED")
        self.assertEqual(len(c["marks"]), 100)
        self.assertFalse(result["orders"])
        self.assertGreater(c["marks"][0][0], c["frozen_at"])
        self.assertEqual(hit.run(old+new, ["SPX"], self.names, when, state)[0], state)
        resumed, report = hit.run(old+new, ["SPX"], self.names, when+timedelta(days=1), state)
        self.assertNotIn("SPX", resumed["candidates"])
        self.assertEqual(len(resumed["completed"]["SPX"][0]["marks"]),100)
        self.assertEqual(report["assets"]["SPX"]["completed"][0]["forward"]["exact"],100)

    def test_high_hit_does_not_override_cost_and_missing_is_not_neutral(self):
        rows = [self.row(i, (1 if i % 2 else -1)*.0002) for i in range(50)]
        rows[0]["signals"][1] = None
        state, report = hit.run(rows, ["SPX"], self.names, self.base+timedelta(days=10), None)
        self.assertFalse(state["candidates"])
        m = report["assets"]["SPX"]["screen"]["trend_confirm"]
        self.assertEqual(m["exact"],49)
        self.assertEqual(m["hit"],1)
        self.assertLess(m["net_1x_bps_per_opportunity"],0)

    def test_parent_concurrence_can_raise_precision_by_abstaining(self):
        # Same-side agreement cannot beat the parent's hit on only the shared
        # active calls, but it can economically filter out parent misses.
        rows = [(1, 1, 25), (-1, -1, -25), (0, 1, -25), (0, -1, 25)]*12
        self.assertFalse(hit._passes(rows, 40, 20))
        self.assertTrue(hit._passes(rows, 40, 20, parent_filter=True))
        m = hit.metrics(rows)
        self.assertEqual(m["active_fraction"],.5)
        self.assertEqual(m["parent_hit_on_common_opportunities"],.5)

    def test_pending_blocks_newer_and_labels_cannot_be_from_future(self):
        t = self.base+timedelta(hours=204)
        old = [self.row(i) for i in range(50)]
        state, _ = hit.run(old, ["SPX"], self.names, t, None)
        p, confirmed = self.row(51), self.row(52)
        p["labels"]["4"] = {"status":"PENDING"}
        self.assertEqual(hit.run([p,confirmed], ["SPX"], self.names, t+timedelta(days=2), state)[0],state)
        future = self.row(53)
        future["labels"]["4"]["graded_at"] = (t + timedelta(days=100)).isoformat()
        result = hit.run([future], ["SPX"], self.names, t+timedelta(days=2), state)[1]
        self.assertEqual(result["assets"]["SPX"]["forward"]["exact"],0)
