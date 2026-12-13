"""Deterministic prospective synthesis of the immutable Tier-1 base slots.

No new price history, no retrospective registration, no trade execution. The
complete pair catalog is assessed from existing first-seen base signals. Only
bounded summaries are published hourly; details are reproducible from the
source ledger and catalog digest, not a second massive signal ledger.
"""
from __future__ import annotations
import hashlib
import itertools
import json
from bisect import bisect_right
from collections import Counter
from evidence_windows import utc, window
import numpy as np
import pandas as pd

VERSION="T1_PAIR_SYNTHESIS_V1"
MODES=("agreement","either_no_conflict","opposed_confirmation","reverse_agreement")
STRESS_BPS=10.0
BASE_COST_VERSION="T1_PAIR_BASE_COST_PROSPECTIVE_V1"
BASE_COST_BPS=5.0
BASE_COST_BASIS="MODELED_FIXED_ROUND_TRIP_EXISTING_5BPS_SENSITIVITY_NOT_OBSERVED_FILLS"
MIN_ACTIVE=100
SHADOW_VERSION="T1_PAIR_BASE_COST_SHADOW_V1"
SHADOW_ACTIVE_LIMIT=192
SHADOW_ADMISSIONS_PER_CYCLE=24
SHADOW_MAX_DAYS=365
SHADOW_COHORT_ACTIVE=(34,33,33)


def catalog(names):
    return tuple((a,b,m) for a,b in itertools.combinations(names,2) for m in MODES)


def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(",",":"),allow_nan=False).encode()).hexdigest()


def registration(names,now,frozen=None):
    rules=catalog(names)
    expected=digest([VERSION,rules,STRESS_BPS])
    if frozen is None:
        return {"version":VERSION,"registered_utc":pd.Timestamp(now).isoformat(),"catalog_sha256":expected}
    if frozen.get("version")!=VERSION or frozen.get("catalog_sha256")!=expected:
        raise ValueError("Synthesis catalog changed; explicit new version required")
    t=pd.Timestamp(frozen["registered_utc"])
    if t.tzinfo is None:raise ValueError("Synthesis clock must be timezone aware")
    if t>pd.Timestamp(now):raise ValueError("Synthesis registration in future")
    return frozen


def base_cost_registration(names,now,frozen=None):
    """Freeze a new 1×/2× hypothesis before any eligible price outcome."""
    now=pd.Timestamp(now)
    if now.tzinfo is None:raise ValueError("Base-cost clock must be timezone aware")
    policy={"version":BASE_COST_VERSION,"base_cost_bps":BASE_COST_BPS,
            "stress_cost_bps":2*BASE_COST_BPS,"cost_basis":BASE_COST_BASIS}
    policy["catalog_sha256"]=digest([policy,catalog(names),MIN_ACTIVE])
    if frozen is None:
        return {**policy,"registered_utc":now.isoformat()}
    if any(frozen.get(k)!=v for k,v in policy.items()):
        raise ValueError("Base-cost policy changed; explicit new version required")
    t=pd.Timestamp(frozen["registered_utc"])
    if t.tzinfo is None or t>now:raise ValueError("Invalid base-cost registration clock")
    return frozen


def signals(a,b,mode):
    valid=np.isfinite(a)&np.isfinite(b)
    if mode=="agreement":v=np.where(a==b,a,0.)
    elif mode=="reverse_agreement":v=np.where(a==b,-a,0.)
    elif mode=="opposed_confirmation":v=np.where(a==-b,a,0.)
    elif mode=="either_no_conflict":v=np.where(a==0,b,np.where((b==0)|(a==b),a,0.))
    else:raise ValueError("Invalid synthesis mode")
    return np.where(valid,v,np.nan)


def evaluate_windows(known,names,registered,horizon):
    return _evaluate(known,names,registered,horizon,STRESS_BPS,"stress","synthesis_catalog_sha256")


def evaluate_base_cost_windows(known,names,registered,horizon,*,qualifying=None):
    """Report 1× and 2× on precisely the same new preregistered cohort."""
    key="synthesis_base_cost_sha256"
    base=_evaluate(known,names,registered,horizon,registered["base_cost_bps"],"base",key,qualifying=qualifying)
    stress=_evaluate(known,names,registered,horizon,registered["stress_cost_bps"],"stress",key)
    qualified=base["rules_at_least_100_active"]
    return {"status":("BASE_COST_POSITIVE_RESEARCH_SCREEN" if base["rules_positive_both_components_base"]
                      else "NO_BASE_COST_POSITIVE_SCREEN" if qualified else "WAITING_EVIDENCE"),
            "registered_utc":registered["registered_utc"],"cost_basis":registered["cost_basis"],
            "base_cost_bps":registered["base_cost_bps"],"stress_cost_bps":registered["stress_cost_bps"],
            "unit":"BPS_PER_ACTIVE_ROUND_TRIP","base_1x":base,"stress_2x":stress,
            "independent_confirmation":False,"paper_approved":False,"live_allowed":False}


def _evaluate(known,names,registered,horizon,cost,scenario,registry_key,*,qualifying=None):
    metric=f"mean_{scenario}_bps_per_matched_window"
    positives=f"rules_positive_both_components_{scenario}"
    registry=catalog(names)
    rows=[r for r in known if r.get(registry_key)==registered["catalog_sha256"]
          and pd.Timestamp(r["observed"])>=pd.Timestamp(registered["registered_utc"])]
    n=len(rows)
    x=np.full((n,len(names)),np.nan)
    ret=np.empty(n)
    for i,r in enumerate(rows):
        vals=r["signals"]
        x[i,:min(len(vals),len(names))]=[float(v) if v in (-1,0,1) else np.nan for v in vals[:len(names)]]
        ret[i]=float(r["labels"][str(horizon)]["log_return"])*10000
    if not np.isfinite(ret).all():raise ValueError("Nonfinite registered exact endpoint")
    keyed={v:i for i,v in enumerate(names)}
    if not n:
        return {"registered_pairs":len(registry),"registered_exact_windows":0,"rules_with_valid":0,
                "rules_with_active":0,"rules_at_least_100_active":0,positives:0,
                "details_sha256":digest([]),"best_descriptive":[],"paper_approved":False,"live_allowed":False}
    receipts=[]
    for a,b,mode in registry:
        va,vb=x[:,keyed[a]],x[:,keyed[b]]
        v=signals(va,vb,mode)
        valid=np.isfinite(v);active=valid&(v!=0)
        valid_n=int(valid.sum());active_n=int(active.sum())
        mean=delta_a=delta_b=None
        thirds=[None]*3
        if valid_n:
            p=v[valid]*ret[valid]-np.abs(v[valid])*cost
            ca=va[valid]*ret[valid]-np.abs(va[valid])*cost
            cb=vb[valid]*ret[valid]-np.abs(vb[valid])*cost
            mean=float(p.mean());delta_a=float((p-ca).mean());delta_b=float((p-cb).mean())
            thirds=[float(z.mean()) if len(z) else None for z in np.array_split(p,3)]
        receipts.append({"a":a,"b":b,"mode":mode,"valid":valid_n,"active":active_n,
                         metric:mean,"excess_a":delta_a,"excess_b":delta_b,
                         "thirds_bps":thirds})
    qualified=[r for r in receipts if r["active"]>=MIN_ACTIVE]
    positive=[r for r in qualified if r[metric]>0 and
              r["excess_a"]>0 and r["excess_b"]>0 and all(v is not None and v>0 for v in r["thirds_bps"])]
    if qualifying is not None:
        qualifying.extend((r["a"],r["b"],r["mode"]) for r in positive)
    top=sorted(qualified,key=lambda r:(-min(r["excess_a"],r["excess_b"]),r["a"],r["b"],r["mode"]))[:10]
    return {"registered_pairs":len(registry),"registered_exact_windows":n,
            "rules_with_valid":sum(r["valid"]>0 for r in receipts),
            "rules_with_active":sum(r["active"]>0 for r in receipts),
            "rules_at_least_100_active":len(qualified),positives:len(positive),
            "details_sha256":digest(receipts),"best_descriptive":top,"paper_approved":False,"live_allowed":False}


def shadow_budget(state):
    active=sum(r["status"] in ("REGISTERED","OBSERVING")
               for group in state.values() for r in group["tests"].values())
    return {"remaining":min(SHADOW_ADMISSIONS_PER_CYCLE,max(0,SHADOW_ACTIVE_LIMIT-active))}


def _variant(policy_sha,asset,horizon,spec,registered):
    return digest([SHADOW_VERSION,policy_sha,asset,horizon,spec,registered,
                   SHADOW_COHORT_ACTIVE,SHADOW_MAX_DAYS])


def _advance_shadow(candidate,spec,rows,times,names,base,horizon,now):
    if candidate["status"] not in ("REGISTERED","OBSERVING"):
        return
    reg=utc(candidate["registered_utc"])
    deadline=reg+pd.Timedelta(days=SHADOW_MAX_DAYS)
    positions={v:i for i,v in enumerate(names)}
    ia,ib=positions[spec[0]],positions[spec[1]]
    ix=bisect_right(times,utc(candidate["cursor_utc"]))
    blocked=False
    for pos in range(ix,len(rows)):
        row=rows[pos]
        t=times[pos]
        if t>=deadline:
            break
        if row.get("synthesis_base_cost_sha256")!=base["catalog_sha256"]:
            continue
        label=row["labels"].get(str(horizon),{})
        status=label.get("status","PENDING")
        if status=="PENDING":
            blocked=True
            break
        candidate["cursor_utc"]=t.isoformat()
        if status!="EXACT":
            candidate["missing"]+=1
            continue
        start,end=window(t,horizon)
        if (utc(label["start"])!=start or utc(label["end"])!=end
                or not end+pd.Timedelta(hours=1)<=utc(label["graded_at"])<=now):
            raise ValueError("Invalid first-seen exact shadow endpoint")
        a,b=row["signals"][ia],row["signals"][ib]
        if a not in (-1,0,1) or b not in (-1,0,1):
            candidate["undefined"]+=1
            continue
        v=float(signals(np.asarray([a]),np.asarray([b]),spec[2])[0])
        gross=float(label["log_return"])*10000
        if not np.isfinite(gross):
            raise ValueError("Nonfinite exact shadow return")
        net=v*gross-abs(v)*base["base_cost_bps"]
        net_stress=v*gross-abs(v)*base["stress_cost_bps"]
        ea=net-a*gross+abs(a)*base["base_cost_bps"]
        eb=net-b*gross+abs(b)*base["base_cost_bps"]
        # Three consecutive blocks locked at 34/33/33 active signals; matched
        # neutral rows count in net metrics but do not complete a block.
        index=0 if candidate["active"]<34 else (1 if candidate["active"]<67 else 2)
        block=candidate["blocks"][index]
        for j,value in enumerate((1,int(v!=0),net,ea,eb,net_stress)):
            block[j]+=value
        candidate["active"]+=int(v!=0)
        candidate["first_exact_observed_utc"]=candidate["first_exact_observed_utc"] or t.isoformat()
        candidate["evidence_sha256"]=digest([candidate["evidence_sha256"],t.isoformat(),a,b,v,label])
        candidate["status"]="OBSERVING"
        if candidate["active"]==sum(SHADOW_COHORT_ACTIVE):
            totals=[sum(b[i] for b in candidate["blocks"]) for i in range(6)]
            passed=all(b[2]>0 for b in candidate["blocks"]) and totals[3]>0 and totals[4]>0
            candidate["status"]="SHADOW_1X_POSITIVE" if passed else "SHADOW_1X_NOT_CONFIRMED"
            break
    if candidate["status"] in ("REGISTERED","OBSERVING") and not blocked and now>deadline+pd.Timedelta(hours=horizon+98):
        candidate["status"]="SHADOW_INSUFFICIENT_EVIDENCE"


def advance_shadow(state,budget,asset,horizon,rows,names,base,qualifying,screen_hash,now,*,evolve=False):
    """Preregister screen-positive pairs and observe only future exact windows."""
    now=utc(now)
    group=state.setdefault(asset+"/"+str(horizon),{"waiting":{},"tests":{}})
    waiting,tests=group["waiting"],group["tests"]
    for spec in qualifying:
        key="/".join(spec)
        if key not in waiting and key not in tests:
            waiting[key]=[now.isoformat(),screen_hash]
    origins=group.setdefault("evolution_origins",{})
    # The positive base-cost screen is development evidence for a new
    # prospective shadow, never the existing shadow's later result.
    # Sibling modes already belong to the immutable pair catalogue.
    if evolve:
        for a,b,mode in qualifying:
            parent="/".join((a,b,mode))
            for sibling in MODES:
                if sibling==mode:continue
                key="/".join((a,b,sibling))
                if key not in waiting and key not in tests:
                    waiting[key]=[now.isoformat(),screen_hash]
                    origins[key]={"parent":parent,"mutation":"sibling_mode","selection":"positive_development_screen"}
    # Independently qualified candidates keep priority. Spare admissions
    # advance evolutionary siblings without displacing existing exploration.
    for key in sorted(waiting,key=lambda k:(k in origins,waiting[k][0],k))[:budget["remaining"]]:
        qualified_utc,screen=waiting.pop(key)
        registered=now.isoformat()
        tests[key]={"variant_sha256":_variant(base["catalog_sha256"],asset,horizon,key,registered),
                    "registered_utc":registered,"qualified_utc":qualified_utc,
                    "qualifying_details_sha256":screen,"cursor_utc":registered,
                    "status":"REGISTERED","active":0,"missing":0,"undefined":0,
                    "first_exact_observed_utc":None,"evidence_sha256":digest([]),
                    "blocks":[[0,0,0.,0.,0.,0.] for _ in SHADOW_COHORT_ACTIVE]}
        if key in origins:tests[key]["research_lineage"]=origins.pop(key)
        budget["remaining"]-=1
    times=[utc(r["observed"]) for r in rows]
    for key,candidate in tests.items():
        expected=_variant(base["catalog_sha256"],asset,horizon,key,candidate["registered_utc"])
        if candidate["variant_sha256"]!=expected:
            raise ValueError("Frozen pair shadow policy or identity changed")
        _advance_shadow(candidate,key.split("/"),rows,times,names,base,horizon,now)
    status=Counter(c["status"] for c in tests.values())
    recent=sorted(tests,key=lambda k:(tests[k]["registered_utc"],k),reverse=True)[:10]
    return {"version":SHADOW_VERSION,"status_counts":dict(status),"waiting":len(waiting),
            "candidate_count":len(tests),"evolution_waiting":len(origins),"active_target":sum(SHADOW_COHORT_ACTIVE),
            "maximum_calendar_days":SHADOW_MAX_DAYS,
            "latest":[{"rule":k,**tests[k]} for k in recent],
            "paper_approved":False,"live_allowed":False,"trade_authorized":False}
