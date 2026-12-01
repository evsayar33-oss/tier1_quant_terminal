import unittest
from datetime import datetime,timezone
from unittest.mock import Mock,patch
import pandas as pd
from official_volatility import fetch,expected_closed_date
class OfficialVolatilityTests(unittest.TestCase):
    def test_exact_close_only_and_no_unfinished_day(self):
        now=datetime(2026,12,1,18,tzinfo=timezone.utc)
        d=expected_closed_date(now)
        dates=pd.bdate_range(end=d,periods=25)
        raw="DATE,GVZ\n"+"\n".join(f"{x:%m/%d/%Y},{20+i/10}" for i,x in enumerate(dates))+"\n12/01/2026,99"
        get=Mock();get.return_value.content=raw.encode()
        result=fetch("^GVZ",now,get=get)
        self.assertEqual(list(result),["Close"])
        self.assertEqual(result.index[-1],d)
        self.assertFalse(result.attrs["execution_eligible"])
        self.assertEqual(result.attrs["source_provider"],"CBOE_OFFICIAL_DAILY")
        self.assertTrue(get.call_args.args[0].endswith("GVZ_History.csv"))
    def test_outdated_source_rejected(self):
        get=Mock();get.return_value.content=b"DATE,CLOSE\n11/20/2026,22"
        with self.assertRaises(ValueError):
            fetch("^VXN",datetime(2026,12,1,tzinfo=timezone.utc),get=get)
    def test_frozen_clock_never_calls_current_source(self):
        from data_engine import ResilientDataEngine
        from system_clock import set_frozen_now,clear_frozen_now
        set_frozen_now(datetime(2025,1,1,tzinfo=timezone.utc))
        try:
            self.assertTrue(ResilientDataEngine().fetch_official_volatility("^VXN").empty)
        finally:
            clear_frozen_now()
