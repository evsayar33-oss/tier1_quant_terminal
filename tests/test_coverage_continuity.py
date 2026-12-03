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

    def test_higher_order_revisits_pending_rank_without_waiting_catalog_wrap(self):
        import json
        import math
        import challenger_higher_order as h
        t=pd.Timestamp("2026-01-01T10:00:00Z")
        state=h.initialize(tuple("abcde"),(4,),t)
        h.observe(state,{"asset":"BTC","observed":t.isoformat(),"eligibility":"FRESH","signals":[1]*5})
        first=h.summarize(state,("BTC",))
        self.assertEqual(first["latest_materialized"][0]["cells"]["BTC"]["4"]["pending"],1)
        self.assertEqual(first["latest_revisited"],[])
        h.summarize(state,("BTC",))
        # Migrate an already-persisted historical state; all original IDs and
        # input observations must remain intact while the sweep is resumed.
        legacy=json.loads(json.dumps(state))
        for key in ("revisit","revisit_materializations"):
            legacy.pop(key,None)
        self.assertEqual(legacy["registration"],state["registration"])
        bars=pd.DataFrame({"Open":[100,101,102,103,104]},
                          index=pd.date_range(t+pd.Timedelta(hours=1),periods=5,freq="h"))
        h.settle(legacy,{"BTC":bars},t+pd.Timedelta(hours=6))
        rows=json.dumps(legacy["rows"],sort_keys=True)
        measured=h.summarize(legacy,("BTC",))
        self.assertEqual(measured["latest_materialized"][0]["spec"]["rank"],2)
        revisit=measured["latest_revisited"][0]
        self.assertEqual(revisit["spec"]["rank"],0)
        self.assertEqual(revisit["cells"]["BTC"]["4"]["exact"],1)
        self.assertAlmostEqual(revisit["cells"]["BTC"]["4"]["net_bps_per_exact_window"]["10.0"],
                               math.log(104/100)*10000-10)
        self.assertFalse(revisit["cells"]["BTC"]["4"]["live_allowed"])
        self.assertEqual(measured["completed_passes"]["3"],0)
        self.assertEqual(len(measured["latest_revisited"]),3)
        # No additional observation or price calls are needed to finish this
        # fixed prefix. It must not extend as new ranks materialize.
        last=h.summarize(legacy,("BTC",))
        self.assertEqual(last["latest_revisited"][0]["spec"]["rank"],1)
        self.assertEqual(last["revisit_progress"]["3"]["limit"],2)
        self.assertEqual(last["revisit_progress"]["3"]["passes"],1)
        self.assertEqual(h.summarize(legacy,("BTC",))["latest_revisited"],[])
        self.assertEqual(json.dumps(legacy["rows"],sort_keys=True),rows)
