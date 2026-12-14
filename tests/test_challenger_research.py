from datetime import timezone
import json
import math
import numpy as np
import pandas as pd
import challenger_research as c
from quant_processor import RobustQuantProcessor as Q
from stateful_memory_store import StatefulMemoryStore
from stateful_adaptive_model import AdaptiveScoreModel
from evidence_windows import window


def frame(n=160, seed=5):
    idx=pd.date_range("2026-09-01",periods=n,freq="h",tz="UTC")
    x=100*np.exp(np.random.default_rng(seed).normal(0,.005,n).cumsum())
    return pd.DataFrame({"Open":x,"High":x*1.002,"Low":x*.998,"Close":x,"Volume":np.arange(n)+100},index=idx)


def test_exact_utc_alignment_no_future():
    idx=pd.date_range("2026-09-01",periods=5,freq="h",tz="UTC")
    a=pd.Series([1,2,3,4,5],index=idx)
    b=pd.Series([10,11],index=idx[[1,3]].tz_convert("America/New_York"))
    x=Q._safe_align_series(a,b)
    assert list(x.index)==list(idx[[1,3]]) and list(x.s1)==[2,4]
    assert math.isnan(Q.compute_ratio_z(a.to_frame("Close"),b.to_frame("Close")))


def test_prior_mad_does_not_amplify_constant_history():
    assert Q.compute_robust_mad_zscore(pd.Series([1]*6))==0
    assert math.isnan(Q.compute_robust_mad_zscore(pd.Series([1]*6+[2])))


def test_missing_clock_momentum_is_not_neutral():
    a=frame()
    assert math.isfinite(Q.compute_intraday_direction_momentum(a))
    assert math.isnan(Q.compute_intraday_direction_momentum(a.drop(a.index[-5])))


def test_signed_short_and_unsupported_threshold(tmp_path):
    s=StatefulMemoryStore(tmp_path/"memory.json")
    for _ in range(80): s.record_score_outcome("BTC",5,-1.25,-.01)
    stats=s.score_calibration_snapshot("BTC",5,"short",1)
    assert stats["return_mean"]>0 and stats["hit_rate"]==1
    m=AdaptiveScoreModel(s)
    assert m._adaptive_candidate_threshold("BTC",5,"short",.8)[1]["adaptive"]>0
    for _ in range(120): s.record_score_outcome("ETH",5,1.25,-.01)
    assert m._adaptive_candidate_threshold("ETH",5,"long",.8)==(.8,{"adaptive":0.,"effective_n":0.,"wilson_lower":0.,"return_mean":0.})


def test_legacy_memory_preserved_not_reused(tmp_path):
    p=tmp_path/"memory.json"
    p.write_text(json.dumps({"version":"1.1.0","score_memory":{"original":123},"factor_memory":{"a":2},"pending_observations":[{"price":9}]}))
    s=StatefulMemoryStore(p)
    assert not s.memory["score_memory"] and s.memory["legacy_evidence"]["score_memory"]=={"original":123}
    assert not s.memory["pending_observations"] and s.memory["legacy_evidence"]["pending_observations"]==[{"price":9}]


def test_pending_capacity_never_erases_unresolved_evidence(tmp_path):
    from unittest.mock import patch
    s = StatefulMemoryStore(tmp_path / "memory.json")
    t = pd.Timestamp("2026-11-29T10:00:00Z")
    with patch("stateful_memory_store.MAX_PENDING_OBSERVATIONS", 2):
        for i in range(3):
            s.add_pending_observation({"asset":"BTC", "observed_at":(t+pd.Timedelta(hours=i)).isoformat()})
        assert s.pending_count() == 3
        assert s.memory["meta"]["pending_over_soft_limit"]
        assert s.memory["pending_observations"][0]["observed_at"] == t.isoformat()
        result = s.settle_pending({}, now=(t+pd.Timedelta(hours=120)).to_pydatetime())
        assert result["remaining"] == 0
        assert s.memory["meta"]["excluded_window_reasons"]["MISSING_EXACT_WINDOW"] > 0
        assert not s.memory["meta"]["pending_over_soft_limit"]


def test_nonoverlap_and_exact_settlement(tmp_path):
    x=frame()
    s=StatefulMemoryStore(tmp_path/"memory.json")
    t=x.index[40]
    for j in range(5):
        s.add_pending_observation({"asset":"BTC","observed_at":(t+pd.Timedelta(hours=j)).isoformat(),
                                    "price":123,"model_score_adaptive":1,"direction":"LONG","factors":{}})
    now=t+pd.Timedelta(hours=12)
    outcome=s.settle_pending({"BTC":x},now=now.to_pydatetime())
    assert outcome["settled"]==2
    assert s.score_calibration_snapshot("BTC","REJIMSIZ_GECIS","long",.5)["n"]==2
    s2=StatefulMemoryStore(tmp_path/"m2.json")
    s2.add_pending_observation({"asset":"BTC","observed_at":t.isoformat(),"price":100,"model_score_adaptive":1})
    out=s2.settle_pending({"BTC":x.drop(t+pd.Timedelta(hours=5))},now=(t+pd.Timedelta(hours=110)).to_pydatetime())
    assert out["settled"]==0 and out["ignored"]==1


def test_features_prefix_invariant():
    x=frame(); y=frame(seed=6)
    full=c.feature_table("BTC",{"BTC":x,"ETH":y},{"DX-Y.NYB":y,"RSP":x,"SPY":y})
    prefix=c.feature_table("BTC",{"BTC":x.iloc[:100],"ETH":y.iloc[:100]},{"DX-Y.NYB":y.iloc[:100],"RSP":x.iloc[:100],"SPY":y.iloc[:100]})
    pd.testing.assert_frame_equal(full.iloc[:100],prefix)
    assert c.LEGACY_RULE_COUNT==23 and len(c.RULES)==29
    assert full.volume_break.notna().any()
    missing=c.feature_table("BTC",{"BTC":x.assign(Volume=0)}, {})
    assert missing.volume_break.isna().all() and missing.residual_trend.isna().all()


def test_challenger_no_backfill_or_duplicate(tmp_path):
    x=frame()
    now=x.index[-1]+pd.Timedelta(hours=1,minutes=2)
    paths={"ledger":str(tmp_path/"L.json"),"report":str(tmp_path/"R.json")}
    for i in range(2):
        r=c.run_cycle({"BTC":{"score":.8}},{"BTC":x},{"BTC":{}},{},now=now,**paths)
    assert r["rows"]==6 and r["no_live_promotion"]
    rows=json.loads((tmp_path/"L.json").read_text())["rows"]
    btc=next(r for r in rows if r["asset"]=="BTC")
    assert btc["signals"][list(c.RULES).index("score_z065")]==1 and not btc["labels"]
    assert len([r for r in rows if r["eligibility"]=="FRESH"])==1

def test_challenger_append_only_registry_migration(tmp_path):
    x=frame()
    now=x.index[-1]+pd.Timedelta(hours=1,minutes=2)
    ledger=tmp_path/"legacy.json"
    original=c.make_row("BTC",now-pd.Timedelta(hours=1),"FRESH",{"mom4_z05":1})
    original["signals"]=original["signals"][:c.LEGACY_RULE_COUNT]
    original["slots"]=[]
    ledger.write_text(json.dumps({"registry":c.LEGACY_REGISTRY,"logic_version":c.LOGIC_VERSION,
                                  "reservations":{},"rows":[original]}))
    c.run_cycle({"BTC":{"score":.8}},{"BTC":x},{"BTC":{}},{},now=now,ledger=str(ledger),report=str(tmp_path/"R.json"))
    data=json.loads(ledger.read_text())
    assert data["registry"]==c.REGISTRY
    assert data["rows"][0]==original
    assert all(len(r["signals"])==len(c.RULES) for r in data["rows"][1:])
    assert c.summary(data["rows"],now,"PROSPECTIVE")["no_live_promotion"]


def test_synthesis_catalog_registration_and_missing_semantics():
    import challenger_synthesis as s
    names=tuple(c.RULES)
    reg=s.registration(names,pd.Timestamp("2026-11-29T12:00:00Z"))
    assert len(s.catalog(names))==len(names)*(len(names)-1)//2*4
    a=np.array([1.,1.,1.,0.,np.nan]);b=np.array([1.,-1.,0.,-1.,1.])
    np.testing.assert_equal(s.signals(a,b,"agreement"),[1,0,0,0,np.nan])
    np.testing.assert_equal(s.signals(a,b,"either_no_conflict"),[1,0,1,-1,np.nan])
    np.testing.assert_equal(s.signals(a,b,"opposed_confirmation"),[0,1,0,0,np.nan])
    rows=[{"observed":"2026-11-29T11:00:00Z","signals":[1]*len(names),"labels":{"4":{"log_return":.01}}},
          {"observed":"2026-11-29T12:00:00Z","signals":[1]*len(names),"labels":{"4":{"log_return":.01}},
           "synthesis_catalog_sha256":reg["catalog_sha256"]}]
    r=s.evaluate_windows(rows,names,reg,4)
    assert r["registered_exact_windows"]==1
    assert r["rules_with_valid"]==len(s.catalog(names))
    assert r["rules_at_least_100_active"]==0
    assert not r["paper_approved"]
    assert len(r["details_sha256"])==64


def test_base_cost_synthesis_uses_new_matches_without_changing_legacy_stress():
    import challenger_synthesis as s
    names=("a","b")
    t=pd.Timestamp("2026-12-13T00:00:00Z")
    old=s.registration(names,t-pd.Timedelta(hours=24))
    reg=s.base_cost_registration(names,t)
    rows=[]
    # Opposed-confirmation follows a when b disagrees; neither component
    # wins overall because both also act on a losing agreement window.
    for i in range(240):
        rows.append({"observed":(t+pd.Timedelta(hours=4*i)).isoformat(),
                     "signals":[1,-1] if i%2==0 else [1,1],
                     "labels":{"4":{"status":"EXACT","log_return":.0008 if i%2==0 else -.0004}},
                     "synthesis_catalog_sha256":old["catalog_sha256"],
                     "synthesis_base_cost_sha256":reg["catalog_sha256"]})
    lead=[{**rows[0],"observed":(t-pd.Timedelta(hours=4)).isoformat()}]
    untagged=[{k:v for k,v in rows[0].items() if k!="synthesis_base_cost_sha256"}]
    full=lead+untagged+rows
    baseline=s.evaluate_base_cost_windows(full,names,reg,4)
    assert baseline["base_1x"]["registered_exact_windows"]==240
    assert baseline["stress_2x"]["registered_exact_windows"]==240
    assert baseline["base_1x"]["rules_positive_both_components_base"]==1
    assert baseline["stress_2x"]["rules_positive_both_components_stress"]==0
    assert baseline["status"]=="BASE_COST_POSITIVE_RESEARCH_SCREEN"
    assert not baseline["paper_approved"] and not baseline["live_allowed"]
    assert s.evaluate_windows(full,names,old,4)["registered_exact_windows"]==242
    assert s.base_cost_registration(names,t+pd.Timedelta(hours=1),reg)==reg
    with np.testing.assert_raises(ValueError):
        s.base_cost_registration(names,t,{**reg,"base_cost_bps":1})


def test_challenger_cycle_registers_new_base_cost_lane_without_backfill(tmp_path):
    import challenger_synthesis as s
    x=frame()
    now=x.index[-1]+pd.Timedelta(hours=1,minutes=2)
    ledger=tmp_path/"legacy.json"
    old=s.registration(tuple(c.RULES),now-pd.Timedelta(days=1))
    original=c.make_row("BTC",now-pd.Timedelta(hours=5),"FRESH",{"mom4_z05":1})
    original["slots"]=[4]
    original["labels"]={"4":{"status":"EXACT","log_return":.01}}
    original["synthesis_catalog_sha256"]=old["catalog_sha256"]
    ledger.write_text(json.dumps({"registry":c.REGISTRY,"logic_version":c.LOGIC_VERSION,
                                 "reservations":{},"rows":[original],"synthesis_registration":old}))
    report=tmp_path/"R.json"
    c.run_cycle({"BTC":{"score":.8}},{"BTC":x},{"BTC":{}},{},now=now,ledger=str(ledger),report=str(report))
    evidence=json.loads(ledger.read_text())
    out=json.loads(report.read_text())
    assert evidence["synthesis_registration"]==old
    assert evidence["rows"][0]==original
    assert all(r["synthesis_base_cost_sha256"]==out["synthesis_base_cost_registration"]["catalog_sha256"]
               for r in evidence["rows"][1:])
    h=out["assets"]["BTC"]["horizons"]["4"]
    assert h["synthesis"]["registered_exact_windows"]==1
    assert h["synthesis_base_cost"]["base_1x"]["registered_exact_windows"]==0
    assert h["synthesis_base_cost"]["status"]=="WAITING_EVIDENCE"


def test_qualified_pair_shadow_starts_after_registration_and_counts_once():
    import challenger_synthesis as s
    from evidence_windows import window
    names=("a","b")
    t=pd.Timestamp("2026-12-13T00:00:00Z")
    reg=s.base_cost_registration(names,t-pd.Timedelta(days=365))
    qualified=[]
    def example(observed, first, second, raw, pending=False):
        start,end=window(observed,4)
        label={"status":"PENDING"} if pending else {
            "status":"EXACT","start":start.isoformat(),"end":end.isoformat(),
            "graded_at":(end+pd.Timedelta(hours=1)).isoformat(),"log_return":raw}
        return {"observed":observed.isoformat(),"signals":[first,second],"labels":{"4":label},
                "synthesis_base_cost_sha256":reg["catalog_sha256"]}
    src=[example(t+pd.Timedelta(hours=4*i),1,-1 if i%2==0 else 1,.0008 if i%2==0 else -.0004)
         for i in range(-240,0)]
    comparison=s.evaluate_base_cost_windows(src,names,reg,4,qualifying=qualified)
    assert comparison["stress_2x"]["rules_positive_both_components_stress"]==0
    assert qualified==[("a","b","opposed_confirmation")]
    receipt=comparison["base_1x"]["details_sha256"]
    state={}
    result=s.advance_shadow(state,s.shadow_budget(state),"BTC",4,src,names,reg,qualified,receipt,t)
    assert result["status_counts"]=={"REGISTERED":1} and result["latest"][0]["active"]==0
    assert result["latest"][0]["qualifying_details_sha256"]==receipt
    mature=[example(t+pd.Timedelta(hours=4*i),1,-1 if i%2 else 1,.0008 if i%2 else -.0004)
            for i in range(1,201)]
    result=s.advance_shadow(state,s.shadow_budget(state),"BTC",4,src+mature[:80],names,reg,qualified,receipt,t+pd.Timedelta(days=15))
    assert result["status_counts"]=={"OBSERVING":1}
    assert result["latest"][0]["active"]==40
    result2=s.advance_shadow(state,s.shadow_budget(state),"BTC",4,src+mature[:80],names,reg,qualified,receipt,t+pd.Timedelta(days=15))
    assert result2==result
    result=s.advance_shadow(state,s.shadow_budget(state),"BTC",4,src+mature,names,reg,qualified,receipt,t+pd.Timedelta(days=40))
    assert result["status_counts"]=={"SHADOW_1X_POSITIVE":1}
    current=result["latest"][0]
    assert [b[1] for b in current["blocks"]]==[34,33,33]
    assert sum(b[5] for b in current["blocks"])<0
    assert not result["trade_authorized"] and not result["live_allowed"]


def test_shadow_budget_retains_unregistered_qualifiers_without_retroactive_start():
    import challenger_synthesis as s
    t=pd.Timestamp("2026-12-13T00:00:00Z")
    names=("a","b")
    reg=s.base_cost_registration(names,t)
    qualified=[("a","b","agreement"),("a","b","opposed_confirmation")]
    state={}
    out=s.advance_shadow(state,{"remaining":1},"BTC",4,[],names,reg,qualified,"hash",t)
    assert out["candidate_count"]==1 and out["waiting"]==1
    later=t+pd.Timedelta(hours=1)
    out=s.advance_shadow(state,{"remaining":1},"BTC",4,[],names,reg,[],"later",later)
    assert out["candidate_count"]==2 and out["waiting"]==0
    assert out["latest"][0]["registered_utc"]==later.isoformat()
    assert out["latest"][0]["qualified_utc"]==t.isoformat()
    assert all(not x["first_exact_observed_utc"] for x in out["latest"])


def test_selective_activity_counts_flat_not_missing():
    now=pd.Timestamp("2026-12-01T12:00:00Z")
    rows=[]
    for i,signal in enumerate((1,0,None)):
        row=c.make_row("BTC",now+pd.Timedelta(hours=4*i),"FRESH",{"mom4_z05":signal})
        row["slots"]=[4];row["labels"]={"4":{"status":"EXACT","log_return":.01}}
        rows.append(row)
    m=c.summary(rows,now,"PROSPECTIVE")["assets"]["BTC"]["horizons"]["4"]["rules"]["mom4_z05"]
    assert m["active_window_fraction"]==.5
    assert m["net_bps_per_available_window"]["5"]==47.5
    assert m["missing"]==1


def test_recovery_keeps_original_negative_cohort_and_checks_endpoint():
    x=frame(100);t=x.index[10];r=c.make_row("BTC",t,"FRESH",{next(iter(c.RULES)):-1})
    r["slots"]=[4,24,72];c.settle([r],{"BTC":x},x.index[-1])
    saved=c.recovery_replay([r],{"BTC":x})
    assert saved["matched"]==3
    assert any(k.endswith("/24/all") for k in saved["book"])
    assert c.recovery_replay([],{"BTC":x},saved)==saved
    broken=x.copy();start,end=window(t,24);broken.loc[end,"Open"]*=1.1
    check=c.recovery_replay([r],{"BTC":broken})
    assert check["missing_or_revised"]>=1
    assert r["slots"]==[4,24,72]

def test_positive_pair_evolution_admits_original_first():
    import pandas as pd
    import challenger_synthesis as s
    now=pd.Timestamp("2026-12-13T12:00:00Z")
    names=("a","b")
    base=s.base_cost_registration(names,now)
    state={};budget={"remaining":2}
    result=s.advance_shadow(state,budget,"BTC",4,[],names,base,
                           [("a","b","agreement")],"a"*64,now,evolve=True)
    group=state["BTC/4"]
    assert "a/b/agreement" in group["tests"]
    assert "research_lineage" not in group["tests"]["a/b/agreement"]
    assert len(group["tests"])==2 and len(group["waiting"])==2
    child=next(v for k,v in group["tests"].items() if k!="a/b/agreement")
    assert child["research_lineage"]["parent"]=="a/b/agreement"
    assert child["active"]==0 and child["cursor_utc"]==now.isoformat()


def test_known_proxy_cannot_settle_exact_research_windows():
    from evidence_windows import grade_endpoint, barrier_path, window
    x=frame();t=x.index[40];start,end=window(t,4)
    now=end+pd.Timedelta(hours=100)
    assert grade_endpoint(x,t,4,now,contiguous=True)["status"]=="EXACT"
    for attrs in ({"is_synthetic":True},{"is_real":False},{"status":"PROXY"},{"source_type":"PROXY"}):
        bad=x.copy();bad.attrs.update(attrs)
        assert grade_endpoint(bad,t,4,now,contiguous=True)["status"]=="MISSING_EXACT_WINDOW"
        assert barrier_path(bad,t,4,now,1,1.)["status"]=="MISSING_CONTIGUOUS_PATH"
