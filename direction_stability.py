"""Independent fixed-rule direction stress study, not live-model qualification."""
import argparse
import hashlib
import json
from datetime import datetime,timezone
from pathlib import Path

import numpy as np
import pandas as pd

from direction_research import SYMBOLS

SCHEMA="TIER1_FIXED_DIRECTION_STABILITY_V1"
HORIZONS=(1,5,10,20)
COSTS=(10,20)


def fixed_rules(c):
    """Fixed formulas, no parameter fit or candidate selection."""
    log=np.log(c)
    r=log.diff()
    vol=r.rolling(60,min_periods=60).std(ddof=0)
    z=(log-log.shift(60))/(vol.where(vol>0)*np.sqrt(60))
    short=np.sign(log-log.shift(20));long=np.sign(log-log.shift(120))
    agree=short.where(short==long,0).where(short.notna()&long.notna())
    # Deadband in standardized 60-session return; no trade in weak trend.
    confidence=np.sign(z).where(z.abs()>=1,0).where(z.notna())
    skew=r.rolling(20,min_periods=20).mean()
    risk=(vol/vol.rolling(252,min_periods=252).median().shift(1))
    quiet=np.sign(skew).where(risk<=1.25,0).where(risk.notna()&skew.notna())
    return {"risk_normalized_60_deadband_1":confidence,"20_120_trend_agreement":agree,
            "20_trend_low_normal_volatility":quiet}


def metrics(d):
    out={"windows":len(d),"active":int((d.side!=0).sum()),
         "first_signal":str(d.index[0].date()) if len(d) else None,
         "last_exit":str(d.exit.iloc[-1].date()) if len(d) else None,"costs":{}}
    for cost_bps in COSTS:
        cost=cost_bps/10000
        net=d.side*d.ret-d.side.abs()*cost
        baseline=d.ret-cost
        excess=net-baseline
        out["costs"][str(cost_bps)]={"mean_net_bps":float(net.mean()*1e4) if len(net) else None,
              "mean_matched_long_bps":float(baseline.mean()*1e4) if len(net) else None,
              "excess_vs_long_bps":float(excess.mean()*1e4) if len(net) else None,
              "mean_cash_bps":0.0}
    return out


def study(c,asof):
    if c.index.has_duplicates or not c.index.is_monotonic_increasing:
        raise ValueError("unordered or duplicate observed sessions")
    c=c.loc[c.index.date<asof.date()]
    c=c.where((c>0)&np.isfinite(c))
    rule=fixed_rules(c)
    if c.empty:
        return {"rows":[],"source_rows":0,"status":"NO_SOURCE"}
    all_rows=[]
    exit_dates=pd.Series(c.index,index=c.index)
    for h in HORIZONS:
        # Anchor before dropping missing data; never slide across null bars.
        valid=c.notna().rolling(h+2,min_periods=h+2).sum().shift(-(h+1))==h+2
        ret=(c.shift(-(h+1))/c.shift(-1)-1).where(valid)
        exits=exit_dates.shift(-(h+1))
        for name,signal in rule.items():
            data=pd.DataFrame({"side":signal,"ret":ret,"exit":exits}).iloc[::h+1].dropna()
            # Fixed two-year calendar folds. Exclude cross-boundary exits
            # from fold statistics; no training/selection on those returns.
            spans=[]
            for year in sorted(set(data.index.year//2*2)):
                stop=pd.Timestamp(year=year+2,month=1,day=1)
                start=pd.Timestamp(year=year,month=1,day=1)
                f=data.loc[(data.index>=start)&(data.index<stop)&(data.exit<stop)]
                m=metrics(f)
                spans.append({"from":str(start.date()),"until_exclusive":str(stop.date()),**m,
                             "adequate_30_windows":len(f)>=30})
            all_rows.append({"rule":name,"holding_observed_sessions":h,"all":metrics(data),
                              "folds":spans,"fold_boundary_excluded":len(data)-sum(x["windows"] for x in spans)})
    return {"status":"DESCRIPTIVE","source_rows":len(c),
            "first_date":str(c.index[0].date()),"last_date":str(c.index[-1].date()),"rows":all_rows,
            "source_data_sha256":hashlib.sha256(c.to_csv().encode()).hexdigest()}


def source(symbol,asof):
    """Use the same native research identity; archive fallback remains explicit."""
    import yfinance as yf
    start=(pd.Timestamp(asof.date())-pd.DateOffset(years=16)).date()
    try:
        df=yf.download(symbol,start=str(start),end=str(asof.date()),interval="1d",
                       auto_adjust=False,progress=False,threads=False,timeout=15)
        if isinstance(df.columns,pd.MultiIndex):
            df.columns=[x[0] for x in df.columns]
        c=pd.to_numeric(df["Close"],errors="coerce")
        c.index=pd.to_datetime(c.index).tz_localize(None).normalize()
        if len(c)>=400:return c,"YAHOO_NATIVE_16Y_CURRENT_VINTAGE"
    except (ValueError,KeyError,TypeError,RuntimeError,OSError):
        pass
    path=Path("ohlcv_history")/(symbol.replace("=F","_F")+"_1D.csv")
    if not path.exists():return pd.Series(dtype=float,index=pd.DatetimeIndex([])),"UNAVAILABLE"
    f=pd.read_csv(path)
    c=pd.Series(pd.to_numeric(f["Close"],errors="coerce").to_numpy(),
                index=pd.to_datetime(f["timestamp"],utc=True).dt.tz_localize(None).dt.normalize())
    return c,"REPO_NATIVE_DAILY_ARCHIVE_FALLBACK"


def main():
    p=argparse.ArgumentParser();p.add_argument("--out",required=True,type=Path)
    a=p.parse_args();now=datetime.now(timezone.utc)
    report={"schema":SCHEMA,"generated_at":now.isoformat(),"research_only":True,
            "paper_approved":False,"live_allowed":False,"untouched_oos":False,
            "no_rule_selection":True,"horizons":HORIZONS,"costs_bps":COSTS,
            "entry":"next observed close", "limitation":"Current-vintage prices; continuous futures are not executable contracts. No verified exchange-calendar, fills, or untouched prospective data.",
            "planned_rule_cells":len(SYMBOLS)*3*len(HORIZONS),"assets":{}}
    for asset,sym in SYMBOLS.items():
        try:
            c,origin=source(sym,now)
            result=study(c,now)
            report["assets"][asset]={"instrument":sym,"origin":origin,**result}
        except Exception as exc:
            report["assets"][asset]={"instrument":sym,"status":"UNAVAILABLE","error":type(exc).__name__}
    report["measured_rule_cells"]=sum(x["all"]["windows"]>0 for v in report["assets"].values() for x in v.get("rows",[]))
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(report,sort_keys=True,allow_nan=False)+"\n")
    print("DIRECTION_STABILITY",report["measured_rule_cells"],"/",report["planned_rule_cells"])
    for k,v in report["assets"].items():print(k,v.get("origin"),v.get("source_rows"),v["status"])
    if report["measured_rule_cells"]==0:raise SystemExit("NO_VERIFIED_MEASURED_WINDOWS")


if __name__=="__main__":main()
