"""Cboe daily closing levels for the exact volatility index, not hourly OHLCV."""
from io import BytesIO
import hashlib
import pandas as pd
import requests

SYMBOLS={"^VXN":"VXN","^GVZ":"GVZ","^VXSLV":"VXSLV"}
BASE="https://cdn.cboe.com/api/global/us_indices/daily_prices/"

def expected_closed_date(now):
    import pandas_market_calendars as mcal
    day=pd.Timestamp(now).tz_convert("America/New_York").normalize().tz_localize(None)
    # Match the existing daily-leg convention: never use today's forming bar.
    schedule=mcal.get_calendar("NYSE").schedule(start_date=day-pd.Timedelta(days=14),end_date=day-pd.Timedelta(days=1))
    return schedule.index[-1].normalize()

def fetch(symbol,now,*,get=requests.get):
    name=SYMBOLS[symbol]
    url=BASE+name+"_History.csv"
    response=get(url,timeout=10)
    response.raise_for_status()
    raw=response.content
    frame=pd.read_csv(BytesIO(raw))
    value_col=name if name in frame else "CLOSE"
    if "DATE" not in frame or value_col not in frame:
        raise ValueError("Invalid native Cboe index schema")
    idx=pd.to_datetime(frame["DATE"],format="%m/%d/%Y",errors="raise")
    prices=pd.to_numeric(frame[value_col],errors="coerce")
    out=pd.DataFrame({"Close":prices.to_numpy()},index=pd.DatetimeIndex(idx))
    out=out[out.Close.gt(0)&out.Close.lt(float("inf"))].sort_index()
    if out.index.has_duplicates:
        raise ValueError("Duplicate native Cboe index dates")
    expected=expected_closed_date(now)
    out=out.loc[out.index<=expected].tail(400)
    if len(out)<20 or out.index[-1]!=expected:
        raise ValueError("Native Cboe daily source missing latest completed session")
    out.attrs.update(source=symbol,source_provider="CBOE_OFFICIAL_DAILY",source_url=url,
                     source_sha256=hashlib.sha256(raw).hexdigest(),fetched_at=pd.Timestamp(now).isoformat(),
                     last_bar_time=out.index[-1].date().isoformat(),status="DAILY_REFERENCE",
                     quality="DAILY_REFERENCE",is_real=True,is_synthetic=False,execution_eligible=False)
    return out
