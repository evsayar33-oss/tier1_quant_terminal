import unittest
import numpy as np
import pandas as pd
from direction_stability import fixed_rules,study

class FixedDirectionStability(unittest.TestCase):
    def setUp(self):
        self.c=pd.Series(np.exp(np.cumsum(np.random.default_rng(73).normal(.001,.01,1800))),
                         index=pd.bdate_range("2015-01-01",periods=1800))
        self.now=pd.Timestamp("2025-01-01")
    def test_fixed_rule_no_lookahead(self):
        a=fixed_rules(self.c);changed=self.c.copy();changed.iloc[-50:]*=3
        for k,v in a.items():pd.testing.assert_series_equal(v.iloc[:-50],fixed_rules(changed)[k].iloc[:-50])
    def test_all_horizon_folds_costs_and_no_boundary_leaks(self):
        r=study(self.c,self.now)
        self.assertEqual(len(r["rows"]),12)
        for x in r["rows"]:
            self.assertEqual(sum(f["windows"] for f in x["folds"])+x["fold_boundary_excluded"],x["all"]["windows"])
            for f in x["folds"]:
                if f["windows"]:self.assertLess(f["last_exit"],f["until_exclusive"])
            a=x["all"]
            if a["windows"]:
                self.assertAlmostEqual(a["costs"]["10"]["mean_net_bps"]-a["costs"]["20"]["mean_net_bps"],10*a["active"]/a["windows"])
    def test_exclude_acquisition_day(self):
        now=self.c.index[-1];a=study(self.c,now);self.c.iloc[-1]*=999
        self.assertEqual(a,study(self.c,now))
