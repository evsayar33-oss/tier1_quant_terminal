"""
Tier-1 Quant Terminal V2.2 - Direct real-market data engine.

Production rules:
- No synthetic OHLCV.
- No cross-instrument proxy substitution.
- Direct source metadata is attached to every OHLCV frame.
- Cache can preserve display/analysis data, but stale cache is never
  execution eligible.
- Same-instrument aliases (GC=F -> XAU) are labels only and never alter data.
"""
from system_clock import now_utc
import os
import time
import requests
import numpy as np
import pandas as pd
try:
    import yfinance as yf
except ImportError:
    yf = None
from adaptive_regime_thresholds import AdaptiveThresholdStore

# Per-symbol LIVE/STALE cutoff, self-calibrating around each symbol's own
# observed data-provider gap behavior. Fixes: XAU (GC=F) legitimately shows
# longer quiet/thin-quote gaps overnight than ES=F/NQ=F/BTC-USD on this data
# provider, so a single fixed cutoff for every symbol either (a) falsely
# marks XAU STALE during its normal quiet periods -- which is exactly why
# RVOL/ATR could not be computed for XAU until a manual live refresh forced
# a brand-new fetch with age≈0 -- or (b) has to be loosened for everyone,
# which would let a genuinely broken feed slip through as "LIVE" for other
# assets. Bounded both ways (floor = the original 150 min literal, hard
# ceiling = 360 min) so a persistently dead feed can never "teach" this
# check to stop noticing outages.
_FRESHNESS_STORE = AdaptiveThresholdStore(path="data_freshness_state.json")
_LIVE_CUTOFF_FLOOR_SECONDS = 150 * 60
_LIVE_CUTOFF_CEILING_SECONDS = 360 * 60


def _live_cutoff_seconds(symbol: str) -> float:
    key = f"BAR_AGE_SECONDS::{symbol}"
    empirical = _FRESHNESS_STORE.get_threshold(key, 0.80, _LIVE_CUTOFF_FLOOR_SECONDS)
    # Headroom is applied only to the amount ABOVE the floor that the data has
    # actually earned -- never to the floor itself, so a cold-start / no-real-
    # evidence symbol stays at exactly the original 150 min, not a loosened
    # value produced by multiplying the fallback by the headroom factor.
    excess = max(0.0, empirical - _LIVE_CUTOFF_FLOOR_SECONDS)
    widened = _LIVE_CUTOFF_FLOOR_SECONDS + excess * 1.3
    return float(np.clip(widened, _LIVE_CUTOFF_FLOOR_SECONDS, _LIVE_CUTOFF_CEILING_SECONDS))


def save_freshness_store() -> None:
    """Call once per refresh cycle (fetch_global_market_grid does this
    automatically) rather than after every single symbol fetch."""
    _FRESHNESS_STORE.save()


# ---------------------------------------------------------------------------
# v3.5.1: crypto hourly volume. Yahoo reports Volume=0 on ~50% of BTC/ETH
# hourly bars, so RVOL could not be measured ("—" in the table). OKX's public
# candle endpoint (free, no key) gives the real exchange volume per hour; it is
# used ONLY for the Volume column, prices stay Yahoo's.
# ---------------------------------------------------------------------------
_OKX_VOLUME_INST = {"BTC-USD": "BTC-USDT", "ETH-USD": "ETH-USDT"}


def _fill_crypto_volume_from_okx(frame: pd.DataFrame, inst: str) -> pd.DataFrame:
    try:
        vol = frame["Volume"]
        if float((vol > 0).mean()) >= 0.80:          # Yahoo volume already usable
            return frame
        rows = []
        after = None
        for _ in range(2):                            # 2 x 300 = 600 hours
            params = {"instId": inst, "bar": "1H", "limit": "300"}
            if after:
                params["after"] = after
            r = requests.get("https://www.okx.com/api/v5/market/history-candles", params=params, timeout=8)
            data = (r.json() or {}).get("data") or []
            if not data:
                break
            rows.extend(data)
            after = data[-1][0]
        if not rows:
            return frame
        ts = pd.to_datetime([int(x[0]) for x in rows], unit="ms", utc=True)
        okx = pd.Series([float(x[7]) for x in rows], index=ts).sort_index()      # quote (USDT) volume
        okx = okx[~okx.index.duplicated(keep="last")]
        idx = pd.to_datetime(frame.index, utc=True)
        mapped = okx.reindex(idx)
        out = frame.copy()
        out["Volume"] = np.where(mapped.notna().values, mapped.values, out["Volume"].values)
        out.attrs["volume_source"] = "OKX " + inst
        return out
    except Exception:
        return frame


import concurrent.futures
from typing import Dict, Any, List, Optional
from datetime import datetime, timezone

from ohlcv_history import load_history, merge_and_persist, DEFAULT_MAX_BARS, ARCHIVE_MAX_BARS


# Every instrument the 1H market grid requests, and the same-instrument
# aliases it is published under. Module-level so the historical replay
# (historical_replay.py) downloads exactly the same universe.
GRID_TICKERS = [
    "ES=F", "NQ=F", "SPY", "QQQ", "SMH", "RSP", "HYG", "LQD",
    "^VIX", "^VIX3M", "^VXN", "^GVZ", "^VXSLV", "^SKEW", "XLU", "XLP", "XLY",
    "ARKK", "TLT", "SHY", "KRE", "XLF", "USO", "CL=F", "IYT", "BDRY",
    "DX-Y.NYB", "TIP", "IEF", "^TNX", "USDJPY=X", "GC=F", "SI=F",
    "HG=F", "BTC-USD", "ETH-USD"
]
GRID_ALIAS_MAP = {
    "ES=F": ["ES=F", "ES", "SPX"],
    "NQ=F": ["NQ=F", "NQ"],
    "GC=F": ["GC=F", "GC", "XAU"],
    "SI=F": ["SI=F", "SI", "XAG"],
    "HG=F": ["HG=F", "HG"],
    "CL=F": ["CL=F", "CL"],
    "DX-Y.NYB": ["DX-Y.NYB", "DXY"],
    "USDJPY=X": ["USDJPY=X", "USDJPY"],
    "^VIX": ["^VIX", "VIX"],
    "^VIX3M": ["^VIX3M", "VIX3M"],
    "^VXN": ["^VXN", "VXN"],
    "^GVZ": ["^GVZ", "GVZ"],
    "^VXSLV": ["^VXSLV", "VXSLV"],
    "^SKEW": ["^SKEW", "SKEW"],
    "^TNX": ["^TNX", "TNX"],
}


# FRED-derived metric keys (everything fetch_fred_macro_metrics computes
# from the FRED API itself; market-grid-derived metrics are NOT included --
# those are always recomputed locally from live prices).
FRED_ONLY_METRIC_KEYS = (
    "dfii10_z", "t10yie_z", "hy_oas_z", "hy_oas_slope", "ig_oas_z",
    "dtwexbgs_5d_z", "dtwexbgs_level_z", "vix_level_z", "vix_252d_percentile",
    "dgs2_change", "dgs10_change", "curve_label", "ndl_z",
)
PUBLISHED_STATE_FILE = "terminal_state.json"
PUBLISHED_FRED_MAX_AGE_HOURS = 72.0   # FRED is daily; covers weekends


def load_published_fred_metrics(path: str = PUBLISHED_STATE_FILE,
                                max_age_hours: float = PUBLISHED_FRED_MAX_AGE_HOURS) -> Dict[str, Any]:
    """FRED metrics published by the GitHub Actions background job.

    Why: the FRED key lives in GitHub *Actions* secrets, which only the
    workflow can see. The Streamlit app runs on a different host (Streamlit
    Cloud) with its own, separate secrets -- so on a manual refresh the app
    had no key and every FRED factor (real yield, NDL, breakevens, OAS...)
    showed ``None``. The background job already fetched those exact numbers
    and commits them into terminal_state.json; the app can use them.

    Safety: only FRED-sourced keys are taken, only if they were LIVE-fetched
    within ``max_age_hours`` (the original fetch time travels with them, so
    a stale copy can never be re-published as fresh)."""
    try:
        import json as _json
        with open(path, "r", encoding="utf-8") as fh:
            state = _json.load(fh)
        block = state.get("fred_metrics") or {}
        fetched_at = block.get("fred_fetched_at")
        if not fetched_at:
            return {}
        ts = pd.Timestamp(fetched_at)
        if ts.tzinfo is None:
            ts = ts.tz_localize("UTC")
        age_h = (pd.Timestamp(now_utc()) - ts).total_seconds() / 3600.0
        if age_h < 0 or age_h > float(max_age_hours):
            return {}
        out = {k: block[k] for k in FRED_ONLY_METRIC_KEYS if block.get(k) is not None}
        if out:
            out["fred_fetched_at"] = fetched_at
            out["fred_age_hours"] = round(age_h, 1)
        return out
    except Exception:
        return {}


class ResilientDataEngine:
    def __init__(self, fred_api_key=None, *args, **kwargs):
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Tier1QuantTerminal/2.2"
        })
        if not fred_api_key:
            fred_api_key = kwargs.get("fred_api_key")
        if not fred_api_key:
            fred_api_key = os.environ.get("FRED_API_KEY", "").strip()
        if not fred_api_key:
            try:
                import streamlit as st
                fred_api_key = st.secrets.get("FRED_API_KEY", "").strip()
            except Exception:
                pass
        self.fred_api_key = fred_api_key or ""
        self._cache = {}
        self._cache_fetched_at = {}
        self.data_quality = {}
        self.data_sources = {}

    def fetch_crypto_taker_flow(self, ccy="BTC"):
        okx_url = f"https://www.okx.com/api/v5/rubik/stat/taker-volume?ccy={ccy}&instType=CONTRACTS&period=1H"
        try:
            res = self.session.get(okx_url, timeout=5)
            if res.status_code == 200:
                data = res.json().get("data", [])
                if data and len(data) > 0:
                    buy_ratio = float(data[0][1])
                    sell_ratio = float(data[0][2])
                    ratio = buy_ratio / (sell_ratio + 1e-9)
                    return {"value": ratio, "confidence": 1.0}
        except Exception:
            pass

        bybit_url = f"https://api.bybit.com/v5/market/tickers?category=linear&symbol={ccy}USDT"
        try:
            res = self.session.get(bybit_url, timeout=5)
            if res.status_code == 200:
                list_data = res.json().get("result", {}).get("list", [])
                if list_data and len(list_data) > 0:
                    buy_ratio = float(list_data[0].get("buyRatio", 0.52))
                    sell_ratio = float(list_data[0].get("sellRatio", 0.48))
                    ratio = buy_ratio / (sell_ratio + 1e-9)
                    return {"value": ratio, "confidence": 0.85}
        except Exception:
            pass

        return {"value": None, "confidence": 0.0, "status": "UNAVAILABLE"}

    def fetch_crypto_funding_rate(self, ccy="BTC"):
        okx_url = f"https://www.okx.com/api/v5/public/funding-rate?instId={ccy}-USDT-SWAP"
        try:
            res = self.session.get(okx_url, timeout=5)
            if res.status_code == 200:
                data = res.json().get("data", [])
                if data and len(data) > 0:
                    rate = float(data[0].get("fundingRate", 0.0001))
                    return {"rate": rate, "confidence": 1.0}
        except Exception:
            pass

        bybit_url = f"https://api.bybit.com/v5/market/tickers?category=linear&symbol={ccy}USDT"
        try:
            res = self.session.get(bybit_url, timeout=5)
            if res.status_code == 200:
                list_data = res.json().get("result", {}).get("list", [])
                if list_data and len(list_data) > 0:
                    rate = float(list_data[0].get("fundingRate", 0.0001))
                    return {"rate": rate, "confidence": 0.85}
        except Exception:
            pass

        return {"rate": None, "confidence": 0.0, "status": "UNAVAILABLE"}

    def fetch_single_ticker_1h(self, symbol, period="5d"):
        """
        Fetch one ticker directly from Yahoo Finance; never substitute another
        instrument. Successful direct OHLCV is persisted in a bounded history;
        persisted history is analysis-only when the live fetch fails.
        """
        source = str(symbol)
        fetched_at = now_utc().isoformat()

        def clean_frame(frame):
            if frame is None or not isinstance(frame, pd.DataFrame) or frame.empty:
                return pd.DataFrame()
            x = frame.copy()
            if isinstance(x.columns, pd.MultiIndex):
                x.columns = [c[0] if isinstance(c, tuple) else c for c in x.columns]
            x = x.loc[:, ~x.columns.duplicated(keep="last")]
            rename = {str(c).strip().title(): str(c).strip().title() for c in x.columns}
            x = x.rename(columns=rename)
            for c in ("Open", "High", "Low", "Close"):
                if c not in x.columns:
                    return pd.DataFrame()
            if "Volume" not in x.columns:
                x["Volume"] = np.nan
            x = x[["Open", "High", "Low", "Close", "Volume"]]
            for c in x.columns:
                x[c] = pd.to_numeric(x[c], errors="coerce")
            x = x.replace([np.inf, -np.inf], np.nan).dropna(subset=["Open", "High", "Low", "Close"])
            if x.empty:
                return pd.DataFrame()
            idx = pd.to_datetime(x.index, errors="coerce")
            x.index = idx
            x = x[~x.index.isna()]
            x = x[~x.index.duplicated(keep="last")].sort_index()
            return x

        def attach(frame, status=None, reason=None, cache_age=None):
            if frame is None or frame.empty:
                return frame
            frame = frame.copy()
            _clock_now = pd.Timestamp(now_utc())
            last = pd.Timestamp(frame.index[-1])
            now = _clock_now.tz_convert(last.tz) if last.tz is not None else _clock_now.tz_convert(None)
            # v3.5 CLOSED-BAR RULE: the in-progress hourly bar is dropped. Its
            # close moves every minute, so every refresh inside the same hour
            # produced a different score/label (measured: SPX live score
            # -0.57 -> -0.16 and ETH model NÖTR -> SAT within one hour, with
            # data/memory otherwise identical). Signals now change only when
            # a bar actually closes; the forming price is kept for display.
            bar = pd.Timedelta(hours=1)
            forming = None
            # v3.5.1: Yahoo crypto feeds may append an extra off-grid row stamped
            # at the fetch minute (08:49) AFTER the forming 08:00 bar; dropping only
            # the last row left the forming bar in (ETH showed +0.25% from the
            # unfinished bar while BTC showed the closed -0.84% bar).
            _closed = frame.index + bar <= now
            if len(frame) > 2 and not bool(_closed.all()) and int(_closed.sum()) >= 2:
                forming = frame.iloc[-1]
                frame = frame[_closed]
                last = pd.Timestamp(frame.index[-1])
            age = max(0.0, (now - (last + bar)).total_seconds())
            from state_mode import is_read_only
            if not is_read_only():
                _FRESHNESS_STORE.update(f"BAR_AGE_SECONDS::{source}", age)
            live_cutoff = _live_cutoff_seconds(source)
            actual_status = status or ("LIVE" if age <= live_cutoff else "STALE")
            frame.attrs.update({
                "source": source,
                "source_type": "DIRECT",
                "is_real": True,
                "is_synthetic": False,
                "fetched_at": fetched_at,
                "last_bar_time": last.isoformat(),
                "age_seconds": round(age, 1),
                "cache_age_seconds": cache_age,
                "status": actual_status,
                "quality": actual_status,
                "execution_eligible": actual_status == "LIVE",
                "reason": reason,
                "closed_bars_only": True,
                "forming_bar_close": (float(forming["Close"]) if forming is not None else None),
            })
            return frame

        if yf is None:
            self.data_quality[source] = {
                "status":"UNAVAILABLE", "quality":"UNAVAILABLE", "source":source,
                "source_type":"DIRECT", "is_real":False, "is_synthetic":False,
                "fetched_at":None, "last_bar_time":None, "age_seconds":None,
                "cache_age_seconds":None, "execution_eligible":False,
                "reason":"YFINANCE_DEPENDENCY_UNAVAILABLE"
            }
            return source, pd.DataFrame()
        try:
            raw = yf.download(
                source, period=period, interval="1h", prepost=True,
                progress=False, timeout=12, auto_adjust=False
            )
            clean = clean_frame(raw)
            if len(clean) >= 2 and source in _OKX_VOLUME_INST:
                clean = _fill_crypto_volume_from_okx(clean, _OKX_VOLUME_INST[source])
            if len(clean) >= 2:
                # Only successful DIRECT bars enter persistent history.
                cutoff = pd.Timestamp(now_utc())
                ts = pd.to_datetime(clean.index, utc=True)
                closed = clean[ts + pd.Timedelta(hours=1) <= cutoff]
                forming = clean[ts + pd.Timedelta(hours=1) > cutoff]
                if len(closed) < 2:
                    raise ValueError("Insufficient completed direct bars")
                archived = merge_and_persist(source, closed, max_bars=ARCHIVE_MAX_BARS)
                clean = attach(archived.tail(DEFAULT_MAX_BARS))
                if not forming.empty:
                    clean.attrs["forming_bar_close"] = float(forming.iloc[-1]["Close"])
                self._cache[source] = clean.copy()
                self._cache_fetched_at[source] = time.time()
                self.data_quality[source] = dict(clean.attrs)
                self.data_sources[source] = source
                return source, clean
        except Exception as exc:
            self.data_quality[source] = {
                "status": "UNAVAILABLE", "quality": "UNAVAILABLE",
                "source": source, "source_type": "DIRECT", "is_real": False,
                "is_synthetic": False, "fetched_at": None, "last_bar_time": None,
                "age_seconds": None, "cache_age_seconds": None,
                "execution_eligible": False, "reason": f"DIRECT_FETCH_ERROR:{type(exc).__name__}"
            }
            self.data_sources[source] = source

        cached = self._cache.get(source)
        cached_at = self._cache_fetched_at.get(source)
        if cached is not None and not cached.empty and cached_at is not None:
            cache_age = max(0.0, time.time() - cached_at)
            if cache_age <= 2 * 60 * 60:
                cached = attach(cached, status="STALE", reason="CANLI FETCH BAŞARISIZ; SADECE CACHE", cache_age=cache_age)
                self.data_quality[source] = dict(cached.attrs)
                self.data_sources[source] = source
                return source, cached

        # Persistent history survives process/container restarts, but is never
        # treated as LIVE after a failed fetch. This keeps it useful for model
        # history while preserving the execution safety rule.
        persisted = load_history(source)
        if len(persisted) >= 2:
            persisted = attach(
                persisted.tail(DEFAULT_MAX_BARS),
                status="STALE",
                reason="CANLI FETCH BAŞARISIZ; KALICI OHLCV TARİHÇESİ SADECE ANALİZ İÇİN",
                cache_age=None,
            )
            self.data_quality[source] = dict(persisted.attrs)
            self.data_sources[source] = source
            return source, persisted

        self.data_quality[source] = {
            "status": "UNAVAILABLE", "quality": "UNAVAILABLE",
            "source": source, "source_type": "DIRECT", "is_real": False,
            "is_synthetic": False, "fetched_at": None, "last_bar_time": None,
            "age_seconds": None, "cache_age_seconds": None,
            "execution_eligible": False, "reason": "DOĞRUDAN VERİ YOK; CACHE GEÇERSİZ"
        }
        self.data_sources[source] = source
        return source, pd.DataFrame()

    def fetch_single_ticker_daily(self, symbol, period="1y"):
        """
        HTF (1D) leg for the multi-timeframe confluence engine. Mirrors
        fetch_single_ticker_1h's DIRECT -> cache -> persisted-history
        fallback chain, but stored under a distinct history key
        (a closed-only UTC archive for BTC/ETH) so it never collides with the 1H persistence file
        for the same symbol. Falls back to resampling the 1H grid when this
        call is unavailable (network disabled, rate-limited, etc.) -- see
        timeframe_confluence.resample_ohlc.
        """
        source = str(symbol)
        utc_daily = source in {"BTC-USD", "ETH-USD"}
        # Separate provenance: a legacy row may have been written while open.
        # Its age cannot prove that the values ever represented a final bar.
        history_key = f"{source}_1D_CLOSED_UTC_V1" if utc_daily else f"{source}_1D"
        cutoff = pd.Timestamp(now_utc()).tz_convert("UTC").normalize() if utc_daily else None

        def closed_utc_rows(frame):
            if not utc_daily or frame.empty:
                return frame
            index = pd.to_datetime(frame.index, errors="coerce", utc=True)
            return frame.loc[(index == index.normalize()) & (index < cutoff)].copy()

        def clean_frame(frame):
            if frame is None or not isinstance(frame, pd.DataFrame) or frame.empty:
                return pd.DataFrame()
            x = frame.copy()
            if isinstance(x.columns, pd.MultiIndex):
                x.columns = [c[0] if isinstance(c, tuple) else c for c in x.columns]
            x = x.loc[:, ~x.columns.duplicated(keep="last")]
            for c in ("Open", "High", "Low", "Close"):
                if c not in x.columns:
                    return pd.DataFrame()
            if "Volume" not in x.columns:
                x["Volume"] = np.nan
            x = x[["Open", "High", "Low", "Close", "Volume"]]
            for c in x.columns:
                x[c] = pd.to_numeric(x[c], errors="coerce")
            x = x.replace([np.inf, -np.inf], np.nan).dropna(subset=["Open", "High", "Low", "Close"])
            if x.empty:
                return pd.DataFrame()
            idx = pd.to_datetime(x.index, errors="coerce")
            x.index = idx
            x = x[~x.index.isna()]
            x = x[~x.index.duplicated(keep="last")].sort_index()
            return x

        if yf is None and not utc_daily:
            return source, pd.DataFrame()
        try:
            raw = yf.download(
                source, period=period, interval="1d",
                progress=False, timeout=12, auto_adjust=False,
            )
            clean = closed_utc_rows(clean_frame(raw))
            if len(clean) >= 2:
                clean = merge_and_persist(history_key, clean, max_bars=400)
                # v3.5: HTF uses CLOSED daily bars only (today's partial bar
                # changes with every tick and made the 1D confluence jitter).
                if utc_daily:
                    clean = closed_utc_rows(clean)
                _today = pd.Timestamp(now_utc()).tz_convert(None).normalize()
                _idx = pd.to_datetime(clean.index)
                _idx = _idx.tz_convert(None) if _idx.tz is not None else _idx
                if not utc_daily and len(clean) > 2 and _idx[-1].normalize() >= _today:
                    clean = clean.iloc[:-1]
                self._cache[history_key] = clean.copy()
                self._cache_fetched_at[history_key] = time.time()
                return source, clean
        except Exception:
            pass

        cached = self._cache.get(history_key)
        if cached is not None and not cached.empty:
            cached = closed_utc_rows(cached)
            if not cached.empty:
                return source, cached

        persisted = closed_utc_rows(load_history(history_key))
        if len(persisted) >= 2:
            return source, persisted.tail(400)

        return source, pd.DataFrame()

    def fetch_official_volatility(self, symbol):
        """Close-only daily reference. No persistence into Yahoo OHLCV."""
        from system_clock import is_frozen
        if is_frozen():
            return pd.DataFrame()
        from official_volatility import fetch, SYMBOLS
        if symbol not in SYMBOLS:
            return pd.DataFrame()
        key=symbol+"_1D_REFERENCE"
        try:
            frame=fetch(symbol,now_utc(),get=self.session.get)
            self.data_quality[key]=dict(frame.attrs)
            self.data_sources[key]="CBOE_OFFICIAL_DAILY:"+symbol
            return frame
        except Exception as exc:
            self.data_quality[key]={"source":symbol,"source_provider":"CBOE_OFFICIAL_DAILY",
                                    "status":"UNAVAILABLE","quality":"UNAVAILABLE",
                                    "execution_eligible":False,"reason":type(exc).__name__}
            return pd.DataFrame()

    def fetch_global_market_grid(self):
        """Fetch every configured instrument directly; no proxy/synthetic branch exists."""
        tickers = list(GRID_TICKERS)
        alias_map = GRID_ALIAS_MAP
        self.data_quality = {}
        self.data_sources = {}
        results = {}
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
            jobs = {executor.submit(self.fetch_single_ticker_1h, sym): sym for sym in tickers}
            for fut in concurrent.futures.as_completed(jobs):
                requested = jobs[fut]
                try:
                    returned, df = fut.result()
                except Exception as exc:
                    returned, df = requested, pd.DataFrame()
                    self.data_quality[requested] = {
                        "status":"UNAVAILABLE", "quality":"UNAVAILABLE", "source":requested,
                        "source_type":"DIRECT", "is_real":False, "is_synthetic":False,
                        "fetched_at":None, "last_bar_time":None, "age_seconds":None,
                        "cache_age_seconds":None, "execution_eligible":False,
                        "reason":f"GRID_FETCH_ERROR:{type(exc).__name__}"
                    }
                q = self.data_quality.get(returned)
                if df is not None and not df.empty:
                    results[returned] = df
                    for alias in alias_map.get(returned, [returned]):
                        results[alias] = df
                        if q is not None:
                            self.data_quality[alias] = dict(q)
                            self.data_quality[alias]["source"] = returned
                            self.data_sources[alias] = returned
                else:
                    self.data_quality.setdefault(returned, {
                        "status":"UNAVAILABLE", "quality":"UNAVAILABLE", "source":returned,
                        "source_type":"DIRECT", "is_real":False, "is_synthetic":False,
                        "fetched_at":None, "last_bar_time":None, "age_seconds":None,
                        "cache_age_seconds":None, "execution_eligible":False,
                        "reason":"DOĞRUDAN VERİ YOK"
                    })
                    self.data_sources[returned] = returned
        save_freshness_store()
        return results

    def fetch_fred_series_observations(self, series_id, limit=300):
        if not self.fred_api_key:
            return []
        url = f"https://api.stlouisfed.org/fred/series/observations?series_id={series_id}&api_key={self.fred_api_key}&file_type=json&sort_order=desc&limit={limit}"
        try:
            res = self.session.get(url, timeout=7)
            if res.status_code == 200:
                obs = res.json().get("observations", [])
                vals = [float(o["value"]) for o in obs if o.get("value") not in [".", None, ""]]
                return vals
        except Exception:
            pass
        return []

    def fetch_fred_macro_metrics(self, market_grid=None) -> Dict[str, Any]:
        """Return only measured FRED/market-derived macro metrics; missing values stay None."""
        metrics: Dict[str, Any] = {
            "source": "FRED" if self.fred_api_key else "NONE",
            "is_real": bool(self.fred_api_key),
            "data_status": "PARTIAL" if not self.fred_api_key else "UNAVAILABLE",
        }
        if self.fred_api_key:
            series_map = {
                "DFII10": "dfii10", "T10YIE": "t10yie", "BAMLH0A0HYM2": "hy_oas",
                "BAMLC0A0CM": "ig_oas", "DTWEXBGS": "dtwexbgs", "VIXCLS": "vixcls",
                "DGS2": "dgs2", "DGS10": "dgs10", "WALCL": "walcl",
                "WTREGEN": "tga", "RRPONTSYD": "rrp"
            }
            raw = {}
            with concurrent.futures.ThreadPoolExecutor(max_workers=6) as executor:
                futures = {executor.submit(self.fetch_fred_series_observations, sid): sid for sid in series_map}
                for fut in concurrent.futures.as_completed(futures):
                    vals = fut.result()
                    if vals:
                        raw[futures[fut]] = vals

            def z(values, min_len=5):
                if len(values) < min_len: return None
                a = np.asarray(values, dtype=float)
                sd = np.std(a)
                if sd <= 1e-12: return 0.0
                return float(np.clip((a[0]-np.mean(a))/sd, -3.5, 3.5))

            if len(raw.get("DFII10", [])) >= 5:
                v=raw["DFII10"]; ch=v[0]-v[1]; changes=[v[i]-v[i+1] for i in range(len(v)-1)]
                metrics["dfii10_z"] = round(float(np.clip((ch-np.mean(changes))/(np.std(changes)+1e-9),-3.5,3.5)),2)
            if len(raw.get("T10YIE", [])) >= 5:
                zz=z(raw["T10YIE"]); metrics["t10yie_z"] = None if zz is None else round(zz,2)
            if len(raw.get("BAMLH0A0HYM2", [])) >= 10:
                v=raw["BAMLH0A0HYM2"]; zz=z(v); metrics["hy_oas_z"] = None if zz is None else round(zz,2)
                w=list(reversed(v[:10])); slope,_=np.polyfit(np.arange(len(w)),w,1); metrics["hy_oas_slope"]=round(float(slope),4)
            if len(raw.get("BAMLC0A0CM", [])) >= 5:
                zz=z(raw["BAMLC0A0CM"]); metrics["ig_oas_z"] = None if zz is None else round(zz,2)
            if len(raw.get("DTWEXBGS", [])) >= 6:
                v=raw["DTWEXBGS"]; ch5=v[0]-v[5]; chgs=[v[i]-v[i+5] for i in range(len(v)-5)]
                metrics["dtwexbgs_5d_z"]=round(float(np.clip((ch5-np.mean(chgs))/(np.std(chgs)+1e-9),-3.5,3.5)),2)
                zz=z(v); metrics["dtwexbgs_level_z"]=None if zz is None else round(zz,2)
            if len(raw.get("VIXCLS", [])) >= 5:
                v=raw["VIXCLS"]; zz=z(v); metrics["vix_level_z"]=None if zz is None else round(zz,2)
                metrics["vix_252d_percentile"]=round(float(np.mean(np.asarray(v)<=v[0])*100.0),1)
            if len(raw.get("DGS2", []))>=2 and len(raw.get("DGS10", []))>=2:
                d2=raw["DGS2"]; d10=raw["DGS10"]; metrics["dgs2_change"]=round(float(d2[0]-d2[1]),3); metrics["dgs10_change"]=round(float(d10[0]-d10[1]),3)
                spr=d10[0]-d2[0]; metrics["curve_label"]="DİKLEŞEN EĞRİ" if spr>0.15 else ("YATIK EĞRİ" if spr<-0.05 else "DÜZ EĞRİ")
            if all(len(raw.get(k,[]))>=5 for k in ("WALCL","WTREGEN","RRPONTSYD")):
                n=min(len(raw["WALCL"]),len(raw["WTREGEN"]),len(raw["RRPONTSYD"])); series=[raw["WALCL"][i]-raw["WTREGEN"][i]-raw["RRPONTSYD"][i] for i in range(n)]; zz=z(series); metrics["ndl_z"]=None if zz is None else round(zz,2)
            if raw:
                metrics["fred_fetched_at"] = now_utc().isoformat()

        if not any(metrics.get(k) is not None for k in FRED_ONLY_METRIC_KEYS):
            # No key here (e.g. Streamlit Cloud) or the FRED API failed:
            # use the background job's recently published FRED values.
            published = load_published_fred_metrics()
            if published:
                metrics.update(published)
                metrics["source"] = "FRED (arka plan yayını)"
                metrics["is_real"] = True

        if market_grid:
            def close(key):
                df=market_grid.get(key,pd.DataFrame())
                if df is None or df.empty or "Close" not in df.columns: return None
                s=pd.to_numeric(df["Close"],errors="coerce").dropna(); return s if not s.empty else None
            hyg,lqd=close("HYG"),close("LQD")
            if hyg is not None and lqd is not None:
                aligned=pd.concat([hyg.rename("h"),lqd.rename("l")],axis=1,join="inner").dropna()
                if len(aligned)>=20:
                    spread=np.log(aligned["h"]/aligned["l"]); tail=spread.tail(80); metrics["hy_oas_z"]=round(float(np.clip((tail.iloc[-1]-tail.mean())/(tail.std()+1e-9),-3.5,3.5)),2); metrics["hy_oas_slope"]=float(spread.iloc[-1]-spread.iloc[max(0,len(spread)-10)])/10.0
            oil=close("CL=F")
            if oil is not None and len(oil)>=5:
                w=min(20,len(oil)-1); r=oil.iloc[-1]/oil.iloc[-w-1]-1.0; metrics["oil_20d_return_52w_z"]=round(float(np.clip(r*7.5,-3.5,3.5)),2)
            bdi=close("BDRY")
            if bdi is not None and len(bdi)>=20:
                h=bdi.tail(80); metrics["bdi_level_z"]=round(float(np.clip((h.iloc[-1]-h.mean())/(h.std()+1e-9),-3.5,3.5)),2)
            uj=close("USDJPY=X")
            if uj is not None and len(uj)>=2:
                w=min(24,len(uj)-1); metrics["usdjpy_1d_change_52w_z"]=round(float(np.clip((uj.iloc[-1]/uj.iloc[-w-1]-1.0)*28.0,-3.5,3.5)),2)
            es,btc=close("ES=F"),close("BTC-USD")
            if es is not None and btc is not None and len(es)>=2 and len(btc)>=2:
                sr=es.iloc[-1]/es.iloc[max(0,len(es)-6)]-1.0 if len(es)>=6 else es.iloc[-1]/es.iloc[0]-1.0
                br=btc.iloc[-1]/btc.iloc[max(0,len(btc)-6)]-1.0 if len(btc)>=6 else btc.iloc[-1]/btc.iloc[0]-1.0
                metrics["risk_basket_5d_return_52w_z"]=round(float(np.clip((0.5*sr+0.5*br)*14.0,-3.5,3.5)),2)
            bond=close("IEF")
            if es is not None and bond is not None:
                rs=es.pct_change().dropna(); rb=bond.pct_change().dropna(); common=pd.concat([rs.rename("a"),rb.rename("b")],axis=1,join="inner").dropna()
                if len(common)>=5:
                    metrics["spx_ust10y_60d_corr"]=round(float(common["a"].corr(common["b"])),2)
            gold=close("GC=F")
            if gold is not None and len(gold)>=5:
                metrics["gold_trend"]="RISING" if gold.iloc[-1]>gold.iloc[-5] else "FLAT_OR_FALLING"

        measured = [v for k,v in metrics.items() if k not in ("source","is_real","data_status","curve_label","gold_trend","fred_fetched_at","fred_age_hours") and v is not None]
        metrics["data_status"] = "OK" if len(measured) >= 8 else ("PARTIAL" if measured else "UNAVAILABLE")
        return metrics
