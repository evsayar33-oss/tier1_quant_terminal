from copy import deepcopy
from datetime import datetime, timedelta, timezone
import unittest
from seven_market import POLICY_ID, PROFILE, card, digest, replay

T=datetime(2026,1,1,tzinfo=timezone.utc)
def stamp(hours): return (T+timedelta(hours=hours)).isoformat()
def bar(i,unit,op=100.,hi=101.,lo=99.,cl=100.):
    return dict(start=stamp(i),end=stamp(i+unit),known_at=stamp(i+unit),
                series_id="synthetic",open=op,high=hi,low=lo,close=cl)
def fixture(a, direction=1):
    prod,venue,cal,cur,topics=PROFILE[a]
    bs=[bar(i,4) for i in range(-84,0,4)]
    ds=[bar(i,24) for i in range(-1200,0,24)]
    if direction==1:
        bs[-1].update(high=106.,close=105.); ds[-1].update(high=106.,close=105.)
    else:
        bs[-1].update(low=94.,close=95.); ds[-1].update(low=94.,close=95.)
    source=dict(receipt="synthetic",venue="TEST",venue_class=venue,product=prod,currency=cur,
                series_kind="SPOT" if venue=="SPOT" else "LISTED_CONTRACT")
    if venue!="SPOT": source["listed_contract"]="SYNTHETIC_H26"
    return dict(decision_at=stamp(0),price_source=source,bars=bs,daily=ds,
        contract_guard_at=stamp(200) if venue!="SPOT" else None,
        calendar_receipt=dict(receipt="synthetic",calendar=cal,known_at=stamp(-2),
            next_open=stamp(4),last_close=stamp(0),
            forward_slots=[(stamp(i),stamp(i+4)) for i in range(4,56,4)],
            intraday=[(b["start"],b["end"]) for b in bs],
            daily=[(b["start"],b["end"]) for b in ds]),
        cost=dict(receipt="synthetic",venue="TEST",product=prod,fee_bps=4,spread_bps=3,
                  slippage_bps=3,known_at=stamp(-3),valid_through=stamp(15)),
        event_calendar=dict(receipt="synthetic",covered_topics=topics,known_at=stamp(-2),
            valid_from=stamp(-5),valid_through=stamp(12),events=[]))
def execution(c,bars):
    return dict(receipt="synthetic",calendar=c["calendar"],price_receipt="synthetic",
        listed_contract=c["listed_contract"],as_of=stamp(56),
        slots=[(stamp(i),stamp(i+4)) for i in range(4,56,4)],bars=bars)

class TestSeven(unittest.TestCase):
    def test_all_seven_and_short_constraints(self):
        for a in PROFILE:
            with self.subTest(asset=a):
                c=card(a,fixture(a))
                self.assertEqual(c["status"],"FROZEN_RESEARCH_CARD")
                self.assertFalse(c["trade_authorized"])
                self.assertEqual((c["cost_1x_bps"],c["cost_2x_bps"]),(10,20))
                self.assertEqual(card(a,fixture(a,-1),-1)["status"],
                    "DIRECTION_NOT_SUPPORTED" if a in ("BTC","ETH") else "FROZEN_RESEARCH_CARD")
    def test_proxy_is_never_an_executable_product(self):
        x=fixture("SPX");x["price_source"]["product"]="SPX"
        self.assertEqual(card("SPX",x)["status"],"PRODUCT_UNVERIFIED")
        x=fixture("BRENT");x["price_source"]["series_kind"]="CONTINUOUS"
        self.assertEqual(card("BRENT",x)["status"],"PRODUCT_UNVERIFIED")
    def test_receipt_guards(self):
        x=fixture("BTC");x["bars"][-1]["known_at"]=stamp(1)
        self.assertEqual(card("BTC",x)["status"],"PRICE_WINDOWS_UNVERIFIED")
        x=fixture("BTC");x["calendar_receipt"]["next_open"]=stamp(0)
        self.assertEqual(card("BTC",x)["status"],"INVALID_ENTRY_CLOCK")
        x=fixture("BTC");x["cost"]["known_at"]=stamp(1)
        self.assertEqual(card("BTC",x)["status"],"COST_UNVERIFIED")
        x=fixture("XAU");del x["contract_guard_at"]
        self.assertEqual(card("XAU",x)["status"],"CONTRACT_EXPIRY_UNVERIFIED")
    def test_news_visible_at_decision_only_and_control(self):
        x=fixture("BTC")
        e=dict(at=stamp(4),known_at=stamp(-3),kind="FOMC",source_url="https://example.test/event")
        x["event_calendar"]["events"]=[e]
        c=card("BTC",x)
        self.assertEqual(c["event_filter"],"EVENT_BLACKOUT")
        self.assertEqual(replay(c,execution(c,[]),lane="event")["status"],"EVENT_BLACKOUT")
        self.assertEqual(replay(c,execution(c,[]))["status"],"AWAITING_ENTRY")
        e["known_at"]=stamp(1)
        self.assertEqual(card("BTC",x)["event_filter"],"CLEAR")
        del x["event_calendar"]
        self.assertEqual(card("BTC",x)["event_filter"],"EVENT_COVERAGE_UNVERIFIED")
    def test_dual_touch_stop_and_cost(self):
        c=card("BTC",fixture("BTC"))
        r=replay(c,execution(c,[bar(4,4,105,130,95,105)]))
        self.assertEqual((r["status"],r["ambiguous_intrabar"]),("STOP",True))
        self.assertAlmostEqual(r["net_1x_bps"]-r["net_2x_bps"],10)
    def test_gap_and_entry_bound(self):
        c=card("BTC",fixture("BTC"))
        r=replay(c,execution(c,[bar(4,4,105,106,102,105),bar(8,4,92,96,88,93)]))
        self.assertEqual((r["status"],r["exit"]),("STOP_GAP",92))
        self.assertEqual(replay(c,execution(c,[bar(4,4,115,116,110,113)]))["status"],
                         "ENTRY_BOUND_EXCEEDED")
    def test_frozen_card(self):
        c=card("BTC",fixture("BTC")); c["stop"]-=2
        self.assertEqual(replay(c,execution(c,[]))["status"],"CARD_CHANGED")
    def test_short_target(self):
        c=card("SPX",fixture("SPX",-1),-1)
        r=replay(c,execution(c,[bar(4,4,95,98,70,94)]))
        self.assertEqual(r["status"],"TARGET");self.assertGreater(r["net_1x_bps"],0)
    def test_missing_and_roll_guard(self):
        c=card("BRENT",fixture("BRENT"))
        self.assertEqual(replay(c,execution(c,[bar(8,4)]))["status"],"MISSING_OR_MISALIGNED_BARS")
        x=execution(c,[bar(4,4)]);x["listed_contract"]="SYNTHETIC_J26"
        self.assertEqual(replay(c,x)["status"],"EXECUTION_SERIES_UNVERIFIED")
        x=fixture("BRENT");x["contract_guard_at"]=stamp(6);c=card("BRENT",x)
        self.assertEqual(c["status"],"CONTRACT_HORIZON_CROSSES_GUARD")
    def test_expiry_eliminates_both_early_and_late_paths_before_replay(self):
        for asset in ("NQ", "SPX", "BRENT", "XAU", "XAG"):
            with self.subTest(asset=asset):
                x=fixture(asset); x["contract_guard_at"]=stamp(10); c=card(asset,x)
                self.assertEqual(c["status"],"CONTRACT_HORIZON_CROSSES_GUARD")
                early=[bar(4,4,105,130,103,112)]
                late=[bar(4,4,105,107,103,105),bar(8,4,105,108,103,105)]
                for path in (early, late):
                    self.assertEqual(replay(c,{"bars":path})["status"],"NO_FROZEN_CARD")
    def test_short_session_and_guard_boundary(self):
        x=fixture("BRENT"); x["calendar_receipt"]["forward_slots"][0]=(stamp(4),stamp(7))
        self.assertEqual(card("BRENT",x)["status"],"CONTRACT_HORIZON_UNVERIFIED")
        x=fixture("BRENT"); x["contract_guard_at"]=stamp(52)
        self.assertEqual(card("BRENT",x)["status"],"CONTRACT_HORIZON_CROSSES_GUARD")
        x["contract_guard_at"]=stamp(56)
        c=card("BRENT",x)
        self.assertEqual(c["status"],"FROZEN_RESEARCH_CARD")
        bars=[bar(i,4,105,106,104,105) for i in range(4,56,4)]
        self.assertEqual(replay(c,execution(c,bars))["status"],"TIME_EXIT")
        y=execution(c,bars); y["slots"][1]=(stamp(9),stamp(13))
        self.assertEqual(replay(c,y)["status"],"FROZEN_CONTRACT_CALENDAR_MISMATCH")
    def test_missing_horizon_blocks_futures_but_not_spot(self):
        for asset in ("SPX", "BTC"):
            x=fixture(asset); del x["calendar_receipt"]["forward_slots"]
            self.assertEqual(card(asset,x)["status"],
                "CONTRACT_HORIZON_UNVERIFIED" if asset=="SPX" else "FROZEN_RESEARCH_CARD")
    def test_legacy_futures_not_scored_under_new_rule(self):
        c=card("SPX",fixture("SPX")); del c["forward_slots"]; del c["card_sha256"]
        c["version"]=POLICY_ID; c["card_sha256"]=digest(c)
        self.assertEqual(replay(c,execution(c,[]))["status"],"LEGACY_CONTRACT_HORIZON_UNVERIFIED")
    def test_following_bar_trail_and_time_exit(self):
        c=card("ETH",fixture("ETH"))
        bars=[bar(i,4,105,106,104,105) for i in [4,8,12]]
        bars.append(bar(16,4,103,105,101,103))
        self.assertEqual(replay(c,execution(c,bars),variant="trail")["status"],"STOP_GAP")
        bars=[bar(i,4,105,106,104,105) for i in range(4,56,4)]
        self.assertEqual(replay(c,execution(c,bars))["status"],"TIME_EXIT")

if __name__=="__main__": unittest.main()
