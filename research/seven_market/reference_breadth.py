"""Seven fixed reference research lanes. Never measures broker fills or promotes trades."""
import argparse
import ast
import csv
from collections import Counter
import hashlib
from html.parser import HTMLParser
from datetime import date, datetime, timedelta, timezone
import io
import json
import math
from pathlib import Path
import re
import statistics

from seven_market import PROFILE, utc

RULES = ("mom4_z05", "trend_confirm", "macro_proxy")
ASSETS = {"BTC":"BTC-USD","ETH":"ETH-USD","NQ":"NQ=F","SPX":"ES=F","XAU":"GC=F","XAG":"SI=F"}
SOURCE = "https://www.eia.gov/dnav/pet/hist/rbrted.htm"
MODE = "REFERENCE_ONLY_NO_EXECUTION"
CAP = 12_000_000

def shape(raw):
    """Ensure this version of Tier-1 has the known base-rule slots."""
    for node in ast.parse(raw).body:
        if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="RULES" for t in node.targets):
            keys=list(ast.literal_eval(node.value))
            if len(keys)<16 or [keys[i] for i in (0,4,15)]!=list(RULES):
                raise ValueError("base rule registry changed")
            return {k:keys.index(k) for k in RULES}
    raise ValueError("base rule registry missing")

def metrics(pairs):
    n=len(pairs)
    active=[(s,r) for s,r in pairs if s]
    return {"exact":n,"active":len(active),
            "hit":sum(s*r>0 for s,r in active)/len(active) if active else None,
            "gross_proxy_bps_per_opportunity":round(statistics.mean(s*r for s,r in pairs),4) if n else None,
            "matched_always_long_gross_bps_per_opportunity":round(statistics.mean(r for _,r in pairs),4) if n else None}

def grade(row, observed, now):
    label=row.get("labels",{}).get("4",{})
    status=label.get("status","PENDING")
    if status!="EXACT":
        return status,None
    try:
        start=observed.replace(minute=0,second=0,microsecond=0)+timedelta(hours=1)
        end=start+timedelta(hours=4)
        if utc(label["start"])!=start or utc(label["end"])!=end or not end<=utc(label["graded_at"])<=now:
            return "INVALID_CLOCK",None
        p0,p1=float(label["start_price"]),float(label["end_price"])
        r=float(label["log_return"])
        if min(p0,p1)<=0 or not math.isclose(math.log(p1/p0),r,abs_tol=1e-10,rel_tol=1e-8):
            return "INVALID_RETURN",None
        value=10000*math.expm1(r)
        if not math.isfinite(value):
            return "INVALID_RETURN",None
        return "EXACT",value
    except (ValueError,TypeError,KeyError,OverflowError,ZeroDivisionError):
        return "INVALID_LABEL",None

def tier(ledger, slots, now):
    buckets={a:[] for a in ASSETS}
    for r in ledger["rows"]:
        a=r.get("asset")
        if a in buckets and r.get("eligibility")=="FRESH" and 4 in r.get("slots",[]):
            t=utc(r["observed"])
            if t<now:
                buckets[a].append((t,r))
    out={}
    for asset,rows in buckets.items():
        labels=Counter()
        samples={k:[] for k in RULES}
        missing=Counter()
        last=None
        for t,r in sorted(rows,key=lambda x:x[0]):
            begin=t.replace(minute=0,second=0,microsecond=0)+timedelta(hours=1)
            if last is not None and begin<last:
                labels["OVERLAP_EXCLUDED"]+=1
                continue
            last=begin+timedelta(hours=4)
            status,val=grade(r,t,now)
            labels[status]+=1
            if status!="EXACT":
                continue
            for k,idx in slots.items():
                signals=r.get("signals",[])
                x=signals[idx] if idx<len(signals) else None
                if type(x)==int and x in (-1,0,1):
                    samples[k].append((x,val))
                else:
                    missing[k]+=1
        out[asset]={"source_symbol":ASSETS[asset],"mode":MODE,
                    "enrolled_mark_count":len(rows),"label_counts":dict(labels),
                    "rules":{k:{**metrics(samples[k]),"missing_signal":missing[k]} for k in RULES},
                    "execution_status":"NOT_MEASURED_BY_THIS_LANE"}
    return out

class WeeklyCells(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.rows=[];self.row=None;self.cell=None
    def handle_starttag(self,tag,attrs):
        if tag=="tr":
            self.row=[]
        elif tag=="td" and self.row is not None:
            self.cell=[]
    def handle_data(self,data):
        if self.cell is not None:
            self.cell.append(data)
    def handle_endtag(self,tag):
        if tag=="td" and self.cell is not None:
            self.row.append("".join(self.cell).strip())
            self.cell=None
        elif tag=="tr" and self.row is not None:
            self.rows.append(self.row)
            self.row=None;self.cell=None

def eia_to_csv(raw, since=date(2024,1,1)):
    if not re.search(r"<title>\s*Europe Brent Spot Price FOB",raw,re.I):
        raise ValueError("official Brent series identity not found")
    parser=WeeklyCells();parser.feed(raw)
    output=io.StringIO()
    writer=csv.writer(output,lineterminator="\n")
    writer.writerow(["observation_date","DCOILBRENTEU"])
    last=None
    for row in parser.rows:
        if len(row)!=6:
            continue
        m=re.fullmatch(r"(\d{4})\s+([A-Za-z]{3})-\s*(\d{1,2})\s+to\s+([A-Za-z]{3})-\s*(\d{1,2})",row[0])
        if not m:
            continue
        a=datetime.strptime(f"{m[1]} {m[2]} {m[3]}","%Y %b %d").date()
        if a<since-timedelta(days=4):
            continue
        e=a+timedelta(days=4)
        if a.weekday()!=0 or e.strftime("%b").lower()!=m[4].lower() or e.day!=int(m[5]):
            raise ValueError("EIA week layout mismatch")
        if last is not None and a<=last:
            raise ValueError("EIA weeks are not unique and ordered")
        last=e
        for i,v in enumerate(row[1:]):
            d=a+timedelta(days=i)
            if d>=since:
                if v and not re.fullmatch(r"\d+(?:\.\d+)?",v):
                    raise ValueError("unexpected EIA price field")
                writer.writerow([d.isoformat(),v])
    if last is None:
        raise ValueError("no EIA observation weeks")
    return output.getvalue()

def brent(raw, asof):
    """Delayed spot history, not time-of-publication first-seen and not a contract."""
    reader=csv.DictReader(io.StringIO(raw))
    header=reader.fieldnames or []
    if header not in (["observation_date","DCOILBRENTEU"],["DATE","DCOILBRENTEU"]):
        raise ValueError("Brent series identity mismatch")
    rows=[]; previous=None; unavailable=0
    for r in reader:
        d=date.fromisoformat(r[header[0]])
        if previous is not None and previous>=d:
            raise ValueError("duplicate or unordered Brent dates")
        previous=d
        if d>=asof:
            continue
        v=r["DCOILBRENTEU"]
        if v in ("","."):
            unavailable+=1
            continue
        x=float(v)
        if x>0 and math.isfinite(x):
            rows.append((d,x))
        else:
            unavailable+=1
    # Close-to-close descriptive sign of trailing five observed values;
    # snapshots are delayed/revisable: no claim this was knowable at that close.
    pairs=[]
    for i in range(5,len(rows)-1):
        a,b,c=rows[i-5],rows[i],rows[i+1]
        if (b[0]-a[0]).days>10 or (c[0]-b[0]).days>4:
            continue
        side=(b[1]>a[1])-(b[1]<a[1])
        pairs.append((side,10000*(c[1]/b[1]-1)))
    return {"source_symbol":"DCOILBRENTEU","source":SOURCE,"mode":"DAILY_SPOT_HISTORICAL_DESCRIPTIVE",
            "source_last_date":rows[-1][0].isoformat() if rows else None,"available_days":len(rows),
            "missing_observations":unavailable,"price_series_sha256":hashlib.sha256(raw.encode()).hexdigest(),
            "rules":{"five_observation_momentum":metrics(pairs)},
            "execution_status":"ICE_CONTRACT_4H_NOT_MEASURED","point_in_time":False}

def read(p,cap=CAP):
    path=Path(p)
    if path.stat().st_size>cap:
        raise ValueError("bounded input too large")
    return path.read_text()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ledger",required=True)
    p.add_argument("--registry-source",required=True)
    p.add_argument("--state-sha",required=True)
    p.add_argument("--brent")
    p.add_argument("--output",required=True)
    p.add_argument("--now")
    a=p.parse_args()
    if not re.fullmatch(r"[a-f0-9]{40}",a.state_sha):
        p.error("exact state sha required")
    now=utc(a.now) if a.now else datetime.now(timezone.utc)
    ledger=read(a.ledger)
    assets=tier(json.loads(ledger),shape(read(a.registry_source,250_000)),now)
    try:
        assets["BRENT"]=brent(eia_to_csv(read(a.brent,1_000_000)),now.date()) if a.brent else {"mode":"SOURCE_UNAVAILABLE"}
    except (KeyError,ValueError,OSError) as exc:
        assets["BRENT"]={"mode":"SOURCE_UNVERIFIED","error_type":type(exc).__name__}
    assert set(assets)==set(PROFILE)
    result={"version":"SEVEN_MARKET_REFERENCE_BREADTH_V1","as_of":now.isoformat(),
            "research_only":True,"trade_authorized":False,"profitability_verified":False,
            "state_sha":a.state_sha,"state_ledger_sha256":hashlib.sha256(ledger.encode()).hexdigest(),
            "assets":assets}
    Path(a.output).write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")

if __name__=="__main__":main()
