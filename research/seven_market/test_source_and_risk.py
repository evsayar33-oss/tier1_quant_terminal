from copy import deepcopy
import unittest

from seven_market import card
from test_seven_market import fixture, stamp
from source_and_risk import inspect_spot_bars, macro, risk_limit, sampled_spread, eia_inventory_text

def actual():
    return dict(kind="EIA_OIL",url="https://www.eia.gov/example",receipt_id="A",first_seen=stamp(1),
                kind_of_time="PUBLISHED",published_at=stamp(0),actual=-2.1,metric="commercial_crude_change",
                period="week",unit="millions_bbl")
def consent():
    return dict(kind="EIA_OIL",url="https://licensed.example/test",verified_host="licensed.example",
                provenance_verified=True,receipt_id="C",published_at=stamp(-2),first_seen=stamp(-1),
                value=.5,metric="commercial_crude_change",period="week",unit="millions_bbl")
def book_for(asset="BTC"):
    c=card(asset,fixture(asset))
    terms=dict(currency="USD",product=c["product"],listed_contract=c["listed_contract"],
               known_at=stamp(-3),valid_through=stamp(3),receipt="T",
               quantity_step="0.001" if asset=="BTC" else "1",min_quantity="0.001" if asset=="BTC" else "1",
               multiplier="1" if asset=="BTC" else "2",margin_usd_per_unit="20",gap_buffer_usd_per_unit="1")
    b=dict(currency="USD",receipt="B",as_of=stamp(-1),valid_through=stamp(1),open_risk_usd="50",
           daily_loss_usd="10",free_collateral_usd="1000",group_open_usd={"CRYPTO":"48","US_EQUITY":"48"})
    p=dict(receipt="P",known_at=stamp(-4),valid_through=stamp(1),per_trade_usd="45",
           daily_loss_usd="100",total_open_usd="65",group_open_usd={"CRYPTO":"50","US_EQUITY":"50"})
    return c,terms,b,p

class TestOverlay(unittest.TestCase):
    def test_release_no_guess(self):
        a=actual()
        self.assertEqual(macro(a,stamp(2))["status"],"ACTUAL_ONLY_NO_PRE_RELEASE_CONSENSUS")
        self.assertIsNone(macro(a,stamp(2))["asset_direction"])
        a["kind_of_time"]="DATE_ONLY"
        self.assertEqual(macro(a,stamp(2))["status"],"DATE_ONLY_FIRST_SEEN_CONTEXT")
    def test_release_causality(self):
        a=actual(); e=consent()
        self.assertEqual(macro(a,stamp(0),e)["status"],"NOT_FIRST_SEEN_AT_DECISION")
        self.assertAlmostEqual(macro(a,stamp(2),e)["surprise"],-2.6)
        for k,bad in [("first_seen",stamp(0)),("unit","barrels"),("provenance_verified",False)]:
            x={**e,k:bad}
            self.assertEqual(macro(a,stamp(2),x)["status"],"ACTUAL_ONLY_CONSENSUS_UNVERIFIED")
        a["url"]="https://www.eia.gov.evil.test/"
        self.assertEqual(macro(a,stamp(2),e)["status"],"SOURCE_NOT_ELIGIBLE")
    def test_alpaca_bar_no_fill(self):
        row=dict(symbol="BTC/USD",timestamp=stamp(0),open=111,high=112,low=110,close=111)
        response={"request":{"feed":"us"},"bars":{"BTC/USD":[row,{**row,"timestamp":stamp(4)}]}}
        d=inspect_spot_bars(response,"BTC",4,stamp(0),stamp(4),stamp(5))
        self.assertEqual((d["closed_expected"],d["closed_valid"],d["execution_verified"]),(1,1,False))
        response["bars"]["BTC/USD"].append(row)
        self.assertEqual(inspect_spot_bars(response,"BTC",4,stamp(0),stamp(4),stamp(5))["closed_valid"],0)
        self.assertEqual(inspect_spot_bars(response,"BTC",4,stamp(0),stamp(8),stamp(5))["status"],"SOURCE_UNVERIFIED")
    def test_quote_window(self):
        q={"quotes":{"BTC/USD":[dict(symbol="BTC/USD",timestamp=stamp(0),bid_price=99,ask_price=101)]}}
        d=sampled_spread(q,"BTC","2025-12-31T23:59:59Z","2026-01-01T00:00:01Z")
        self.assertEqual((d["n"],d["median_bps"],d["use"]),(1,200,"DESCRIPTIVE_ONLY"))
    def test_eia_payload_not_same_as_release_timestamp(self):
        raw="For the week ending December 11, 2026, ... Commercial crude oil inventories (excluding the Strategic Petroleum Reserve) decreased 2.1 million barrels to 422.5 million barrels"
        url="https://www.eia.gov/petroleum/supply/weekly/archive/2026/2026_12_16/download/summary.txt"
        e=eia_inventory_text(raw,url,"2026-12-17T10:09:00Z")
        self.assertEqual((e["actual"],e["level"],e["period"]),(-2.1,422.5,"2026-12-11"))
        self.assertEqual(macro(e,"2026-12-17T10:10:00Z")["status"],"DATE_ONLY_FIRST_SEEN_CONTEXT")
        self.assertIsNone(eia_inventory_text(raw,url,"2026-12-17T10:09:00Z","2026-12-18T10:09:00Z","https://www.eia.gov/calendar"))
    def test_group_and_day_cap(self):
        c,t,b,p=book_for()
        r=risk_limit(c,t,b,p)
        self.assertEqual(r["status"],"SIMULATED_RISK_SIZE")
        self.assertFalse(r["trade_authorized"])
        self.assertLessEqual(float(r["model_risk_usd"]),2)
        b["daily_loss_usd"]="51"
        self.assertEqual(risk_limit(c,t,b,p)["status"],"RISK_LIMIT_REACHED")
    def test_model_uses_spot_cash(self):
        c,t,b,p=book_for()
        b["group_open_usd"]["CRYPTO"]="0"; b["free_collateral_usd"]="4"
        r=risk_limit(c,t,b,p)
        self.assertEqual(r["status"],"SIMULATED_RISK_SIZE")
        self.assertLessEqual(float(r["model_collateral_usd"]),4)
    def test_fractional_futures_blocked_and_stale(self):
        c,t,b,p=book_for("NQ");t["quantity_step"]="0.5"
        self.assertEqual(risk_limit(c,t,b,p)["status"],"CONTRACT_QUANTITY_MUST_BE_INTEGER")
        t["quantity_step"]="1";b["valid_through"]=stamp(-.1)
        self.assertEqual(risk_limit(c,t,b,p)["status"],"RISK_INPUT_STALE_OR_UNVERIFIED")

if __name__=="__main__": unittest.main()
