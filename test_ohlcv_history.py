from __future__ import annotations

import os
import tempfile

import numpy as np
import pandas as pd

import ohlcv_history as hist


def make_frame(start: str, n: int, start_price: float = 100.0) -> pd.DataFrame:
    idx = pd.date_range(start, periods=n, freq="h", tz="UTC")
    p = np.linspace(start_price, start_price + n * 0.1, n)
    return pd.DataFrame(
        {"Open": p, "High": p + 0.2, "Low": p - 0.2, "Close": p + 0.05, "Volume": np.full(n, 1000.0)},
        index=idx,
    )


def test_merge_and_dedupe():
    with tempfile.TemporaryDirectory() as td:
        os.environ["OHLCV_HISTORY_DIR"] = td
        a = make_frame("2026-09-01", 80)
        b = make_frame("2026-09-02", 80, 108.0)
        m1 = hist.merge_and_persist("ES=F", a)
        assert len(m1) == 80
        m2 = hist.merge_and_persist("ES=F", b)
        assert len(m2) == 104
        assert m2.index.is_unique
        assert len(hist.load_history("ES=F")) == 104


def test_bounded_to_200():
    with tempfile.TemporaryDirectory() as td:
        os.environ["OHLCV_HISTORY_DIR"] = td
        frame = make_frame("2026-01-01", 250)
        merged = hist.merge_and_persist("NQ=F", frame, max_bars=200)
        assert len(merged) == 200
        assert len(hist.load_history("NQ=F")) == 200


def test_missing_volume_is_not_fabricated():
    with tempfile.TemporaryDirectory() as td:
        os.environ["OHLCV_HISTORY_DIR"] = td
        frame = make_frame("2026-09-01", 75)
        frame["Volume"] = np.nan
        merged = hist.merge_and_persist("GC=F", frame)
        assert merged["Volume"].isna().all()


if __name__ == "__main__":
    test_merge_and_dedupe()
    test_bounded_to_200()
    test_missing_volume_is_not_fabricated()
    print("Persistent OHLCV history tests: PASS")


import tempfile
import unittest
from datetime import datetime
from unittest.mock import patch

import pandas as pd

from data_engine import ResilientDataEngine
from ohlcv_history import history_path, load_history, merge_and_persist


def frame(*days):
    index = pd.to_datetime(days, utc=True)
    return pd.DataFrame({"Open": 1., "High": 3., "Low": 1., "Close": 2., "Volume": 5.}, index=index)


def engine():
    obj = ResilientDataEngine.__new__(ResilientDataEngine)
    obj._cache, obj._cache_fetched_at = {}, {}
    return obj


class ClosedCryptoDailyTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        env = patch.dict("os.environ", {"OHLCV_HISTORY_DIR": directory.name})
        env.start()
        self.addCleanup(env.stop)
        self.clock = patch("data_engine.now_utc", return_value=datetime.fromisoformat("2026-12-18T15:00:00+00:00")).start()
        self.addCleanup(patch.stopall)
        self.yahoo = patch("data_engine.yf").start()

    def test_partial_never_persists_or_returns_after_restart(self):
        self.yahoo.download.return_value = frame("2026-12-16", "2026-12-17", "2026-12-18")
        live = engine().fetch_single_ticker_daily("BTC-USD")[1]
        self.assertEqual(len(live), 2)
        disk = load_history("BTC-USD_1D_CLOSED_UTC_V1")
        self.assertListEqual(list(disk.index), list(live.index))
        self.yahoo.download.side_effect = OSError("offline")
        restarted = engine().fetch_single_ticker_daily("BTC-USD")[1]
        self.assertListEqual(list(restarted.index), list(live.index))

    def test_two_row_frame_does_not_return_partial(self):
        self.yahoo.download.return_value = frame("2026-12-17", "2026-12-18")
        self.assertTrue(engine().fetch_single_ticker_daily("ETH-USD")[1].empty)

    def test_legacy_partial_not_promoted_by_age_or_modified(self):
        key = "BTC-USD_1D"
        merge_and_persist(key, frame("2026-12-17", "2026-12-18"))
        before = history_path(key).read_bytes()
        self.clock.return_value = datetime.fromisoformat("2026-12-19T15:00:00+00:00")
        self.yahoo.download.side_effect = OSError("offline")
        self.assertTrue(engine().fetch_single_ticker_daily("BTC-USD")[1].empty)
        self.assertEqual(history_path(key).read_bytes(), before)

    def test_fallback_reapplies_cutoff(self):
        key = "ETH-USD_1D_CLOSED_UTC_V1"
        merge_and_persist(key, frame("2026-12-16", "2026-12-17", "2026-12-18"))
        obj = engine()
        obj._cache[key] = frame("2026-12-16", "2026-12-17", "2026-12-18")
        self.yahoo.download.side_effect = OSError("offline")
        for candidate in (obj, engine()):
            with self.subTest(candidate=candidate):
                result = candidate.fetch_single_ticker_daily("ETH-USD")[1]
                self.assertEqual(len(result), 2)
                self.assertEqual(result.index[-1], pd.Timestamp("2026-12-17", tz="UTC"))
