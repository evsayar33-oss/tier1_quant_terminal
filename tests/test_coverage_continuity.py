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

    def test_combinadic_all_subsets_and_modes(self):
        import challenger_higher_order as h
        names=tuple('abcd');specs=[h.plan(names,k,r) for k in (3,4) for r in range(h.count(len(names),k))]
        self.assertEqual(len(specs),64)
        self.assertEqual(len({(v['mask'],v['kind'],v['threshold'],v['anchor'],v['reverse']) for v in specs}),len(specs))
        self.assertEqual(h.signal({'known':7,'up':3,'down':4},h.plan(names,3,2)),1)
        self.assertIsNone(h.signal({'known':3,'up':3,'down':0},h.plan(names,3,2)))

    def test_independent_late_combo_and_frozen_start(self):
        import challenger_higher_order as h
        names=tuple('abcd');t=pd.Timestamp('2026-01-01T10:00:00Z');state=h.initialize(names,(4,),t)
        first={'asset':'BTC','observed':t.isoformat(),'eligibility':'FRESH','signals':[1,1,None,1]}
        self.assertTrue(h.observe(state,first));self.assertFalse(h.observe(state,first))
        self.assertTrue(h.observe(state,{**first,'observed':(t+pd.Timedelta(hours=1)).isoformat(),'signals':[1,1,1,1]}))
        self.assertTrue(h.observe(state,{**first,'observed':(t+pd.Timedelta(hours=2)).isoformat(),'signals':[1,1,1,1]}))
        state['rows'][1]['labels']['4']={'status':'EXACT','log_return':.01}
        sp=h.plan(names,3,0);r=h.evaluate(state,sp,'BTC',4)
        self.assertEqual(r['scheduled'],1);self.assertEqual(r['undefined_signal'],1);self.assertEqual(r['overlap'],1)
        self.assertEqual(r['net_bps_per_exact_window']['10.0'],90)
        self.assertFalse(r['paper_approved'])
        with self.assertRaises(ValueError):h.observe(state,{**first,'observed':(t-pd.Timedelta(hours=1)).isoformat()})
