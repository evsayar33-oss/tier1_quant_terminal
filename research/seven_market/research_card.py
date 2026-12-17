"""Read one JSON scenario from a file, emit a frozen research decision and paired replays."""
import argparse
import json
from pathlib import Path
from seven_market import card, replay
from source_and_risk import macro, risk_limit

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file",type=Path)
    a=p.parse_args()
    if a.file.stat().st_size>8_000_000: p.error("input exceeds 8 MB")
    d=json.loads(a.file.read_text())
    c=card(d["asset"],d["packet"],d.get("direction",1))
    out={"research_only":True,"trade_authorized":False,"card":c}
    if "execution" in d:
        out["paired"]={f"{lane}_{v}":replay(c,d["execution"],v,lane)
                     for lane in ("price","event") for v in ("fixed","trail")}
    if "scenario_risk" in d:
        risk=d["scenario_risk"]
        out["scenario_risk"]=risk_limit(c,risk.get("profile_terms",{}),risk.get("book",{}),risk.get("policy",{}))
    if "release" in d:
        out["event_evidence"]=macro(d["release"],c.get("signal_at"),d.get("expectation"))
    print(json.dumps(out,indent=2,allow_nan=False))

if __name__=="__main__": main()
