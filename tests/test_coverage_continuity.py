import unittest
import pandas as pd
import challenger_research as c
from research_autopilot import study_id
class Continuity(unittest.TestCase):
    def test_late_method_gets_own_window(self):
        t=pd.Timestamp("2026-11-25T10:00:00Z")
        a,b=list(c.RULES)[:2]
        r1=c.make_row("BTC",t,"FRESH",{a:1})
        r2=c.make_row("BTC",t+pd.Timedelta(hours=1),"FRESH",{a:1,b:-1})
        rules={}
        c.reserve_independent(r1,rules);c.reserve_independent(r2,rules)
        self.assertIn(a,r1["rule_slots"]["4"])
        self.assertIn(b,r2["rule_slots"]["4"])
        self.assertNotIn(a,r2["rule_slots"]["4"])
        r2["labels"]["4"]={"status":"EXACT","log_return":-.01}
        archived=c.aggregate_independent([r2])
        self.assertEqual(archived["BTC"]["4"][b]["positive"],1)
    def test_study_identity_changes(self):
        m={"experiment_id":"A","start_utc":"2026-01-01","end_utc":"2026-01-31"}
        self.assertNotEqual(study_id(m),study_id({**m,"experiment_id":"B"}))
