from datetime import datetime, timezone
import unittest
from reference_breadth import RULES, shape, tier, brent, grade, eia_to_csv

NOW=datetime(2026,1,2,tzinfo=timezone.utc)
BASE={"observed":"2026-01-01T01:03:00Z","eligibility":"FRESH","slots":[4],
      "signals":[1,1,None],"labels":{"4":{"status":"EXACT","start":"2026-01-01T02:00:00Z",
                    "end":"2026-01-01T06:00:00Z","graded_at":"2026-01-01T07:00:00Z",
                    "start_price":100,"end_price":100,"log_return":0}}}

class TestReference(unittest.TestCase):
    def test_six_assets_and_control(self):
        rows=[{**BASE,"asset":x} for x in ("BTC","ETH","NQ","SPX","XAU","XAG")]
        result=tier({"rows":rows},{k:i for i,k in enumerate(RULES)},NOW)
        self.assertEqual(len(result),6)
        for dat in result.values():
            self.assertEqual(dat["rules"]["mom4_z05"]["exact"],1)
            self.assertEqual(dat["rules"]["macro_proxy"]["missing_signal"],1)
            self.assertEqual(dat["rules"]["macro_proxy"]["exact"],0)
            self.assertEqual(dat["execution_status"],"NOT_MEASURED_BY_THIS_LANE")
    def test_clock_and_overlap(self):
        r={**BASE,"asset":"NQ"}
        z=tier({"rows":[r,{**r,"observed":"2026-01-01T01:04:00Z"}]},
               {k:i for i,k in enumerate(RULES)},NOW)["NQ"]
        self.assertEqual(z["label_counts"],{"EXACT":1,"OVERLAP_EXCLUDED":1})
        r={**r,"observed":"2026-01-01T02:01:00Z"}
        self.assertEqual(grade(r,datetime.fromisoformat(r["observed"]),NOW),("INVALID_CLOCK",None))
    def test_bad_evidence_never_zeroed(self):
        r={**BASE,"asset":"XAG","labels":{"4":{"status":"MISSING_EXACT_WINDOW"}}}
        z=tier({"rows":[r]},{k:i for i,k in enumerate(RULES)},NOW)["XAG"]
        self.assertEqual(z["label_counts"],{"MISSING_EXACT_WINDOW":1})
        self.assertIsNone(z["rules"]["mom4_z05"]["hit"])
    def test_registry_must_match(self):
        keys=["mom4_z05","b","c","d","trend_confirm",*map(str,range(10)), "macro_proxy"]
        self.assertEqual(tuple(shape("RULES="+repr(dict.fromkeys(keys))).keys()),RULES)
        keys[0],keys[1]=keys[1],keys[0]
        with self.assertRaises(ValueError):
            shape("RULES="+repr(dict.fromkeys(keys)))
    def test_eia_midweek_publication_retains_blank(self):
        h="<title>Europe Brent Spot Price FOB</title><tr><td>2026 Dec-14 to Dec-18</td>"+''.join(f"<td>{x}</td>" for x in ("84.28","83.33","","",""))+"</tr>"
        csv=eia_to_csv(h)
        self.assertIn("2026-12-15,83.33",csv)
        self.assertIn("2026-12-16,\n",csv)
        with self.assertRaises(ValueError):
            eia_to_csv(h.replace("Europe Brent","WTI"))
    def test_brent_delayed_spot_not_executable(self):
        csv="observation_date,DCOILBRENTEU\n"+"".join(f"2025-12-{i:02},{50+i}\n" for i in range(1,9))
        r=brent(csv,NOW.date())
        self.assertEqual(r["rules"]["five_observation_momentum"]["exact"],2)
        self.assertFalse(r["point_in_time"])
        self.assertEqual(r["execution_status"],"ICE_CONTRACT_4H_NOT_MEASURED")
        with self.assertRaises(ValueError):
            brent(csv.replace("DCOILBRENTEU","WTI"),NOW.date())

if __name__=="__main__":unittest.main()
