"""Small, frozen 4h directional tournament; never authorizes or places orders."""
from __future__ import annotations

import hashlib
import json
import math
from datetime import timedelta

from evidence_windows import utc, window

V1_POLICY = {
    "version": "T1_HIT_NET_SHADOW_V1", "hours": 4,
    "variants": {
        "trend_confirm": ["trend_confirm"],
        "peer_residual": ["residual_trend"],
        "robust_momentum": ["robust_mom4"],
        "momentum_peer_agree": ["mom4_z05", "residual_trend"],
        "price_peer_quorum": ["mom4_z05", "residual_trend", "donchian20"],
        "sampled_flow_confirm": ["mom4_z05", "flow_pressure"],
    },
    "parent_filters": ["trend_confirm", "momentum_peer_agree", "price_peer_quorum", "sampled_flow_confirm"],
    "control": "mom4_z05", "cost_1x_bps": 5, "cost_2x_bps": 10,
    "screen_cap": 160, "screen_min_exact": 40, "screen_min_active": 20,
    "forward_exact_target": 100, "forward_min_active": 30, "days": 120, "max_trials_per_asset": 3,
}
V1_POLICY_SHA = hashlib.sha256(json.dumps(V1_POLICY, sort_keys=True).encode()).hexdigest()
POLICY = {**V1_POLICY, "version": "T1_HIT_NET_SHADOW_V2",
          "parent_filters": [k for k in V1_POLICY["parent_filters"] if k != "price_peer_quorum"]}
POLICY_SHA = hashlib.sha256(json.dumps(POLICY, sort_keys=True).encode()).hexdigest()
POLICIES = {V1_POLICY_SHA: V1_POLICY, POLICY_SHA: POLICY}


def _signal(row, indexes, key):
    i = indexes.get(key, len(row["signals"]))
    value = row["signals"][i] if i < len(row["signals"]) else None
    return value if value in (-1, 0, 1) and not isinstance(value, bool) else None


def _vote(row, indices, names):
    values = [_signal(row, indices, key) for key in names]
    if None in values:
        return None
    if len(values) == 1:
        return values[0]
    return next((side for side in (-1, 1) if values.count(side) >= 2
                 and -side not in values), 0)


def _records(rows, asset, before):
    eligible = sorted((r for r in rows if r["asset"] == asset and r["eligibility"] == "FRESH"
                       and 4 in r.get("slots", []) and utc(r["observed"]) < before),
                      key=lambda r: utc(r["observed"]))
    last = None
    for r in eligible:
        start, end = window(r["observed"], 4)
        if last is not None and start < last:
            continue
        last = end
        yield r


def _label(row, cutoff):
    label = row["labels"].get("4", {})
    if label.get("status") != "EXACT":
        return None
    start, end = window(row["observed"], 4)
    if (utc(label["start"]) != start or utc(label["end"]) != end
            or not end <= utc(label["graded_at"]) <= cutoff):
        return None
    raw = math.expm1(float(label["log_return"])) * 10000
    return raw if math.isfinite(raw) else None


def _mark(row, names, indices, now, control=POLICY["control"]):
    s = _vote(row, indices, names)
    b = _signal(row, indices, control)
    raw = _label(row, now)
    if s is None or b is None or raw is None:
        return None
    return [s, b, raw]


def metrics(samples):
    if not samples:
        return {"exact": 0, "active": 0, "hit": None}
    n = len(samples)
    active = [(s, b, r) for s, b, r in samples if s]
    net = lambda cost: sum(s*r-cost*bool(s) for s, _, r in samples)/n
    parent = lambda cost: sum(b*r-cost*bool(b) for _, b, r in samples)/n
    long = lambda cost: sum(r-cost for _, _, r in samples)/n
    k = len(active)
    paired = [(s,b,r) for s,b,r in active if b]
    parent_calls = [(b,r) for _,b,r in samples if b]
    return {
        "exact": n, "active": k, "active_fraction": k/n,
        "hit": sum(s*r > 0 for s,b,r in active)/k if k else None,
        "paired_direction_calls": len(paired),
        "added_calls_on_parent_flat": k - len(paired),
        "suppressed_parent_calls": len(parent_calls) - len(paired),
        "parent_active_on_common_opportunities":len(parent_calls),
        "parent_hit_on_common_opportunities": (sum(b*r > 0 for b,r in parent_calls)/len(parent_calls)
                                               if parent_calls else None),
        "candidate_hit_same_parent_calls": sum(s*r > 0 for s,b,r in paired)/len(paired) if paired else None,
        "parent_hit_same_calls": sum(b*r > 0 for s,b,r in paired)/len(paired) if paired else None,
        "long_hit_same_active": sum(r > 0 for s,b,r in active)/k if k else None,
        "net_1x_bps_per_opportunity": net(5), "net_2x_bps_per_opportunity": net(10),
        "parent_1x_bps_per_opportunity": parent(5), "long_1x_bps_per_opportunity": long(5),
        "cash_bps_per_opportunity": 0,
    }


def _passes(samples, minimum, active, *, parent_filter=False):
    m = metrics(samples)
    if m["exact"] < minimum or m["active"] < active:
        return False
    if m["paired_direction_calls"] < active//2:
        return False
    # A concurrence filter cannot improve the parent's direction on the same
    # calls: it inherits it. Its precision is tested at its separate coverage,
    # against the parent's active precision over the common opportunity set.
    aim=(m["hit"] > m["parent_hit_on_common_opportunities"] if parent_filter else
         m["candidate_hit_same_parent_calls"] > m["parent_hit_same_calls"])
    if not (m["hit"] > m["long_hit_same_active"] and aim
            and m["net_1x_bps_per_opportunity"] > max(0, m["parent_1x_bps_per_opportunity"],
                                                      m["long_1x_bps_per_opportunity"])):
        return False
    cut = len(samples)//2
    for half in (samples[:cut], samples[cut:]):
        p = metrics(half)
        if p["active"] < active//3 or p["net_1x_bps_per_opportunity"] <= 0:
            return False
    return True


def run(rows, assets, rules, now, saved):
    import copy
    now = utc(now)
    state = copy.deepcopy(saved or {"policy_sha256": POLICY_SHA, "candidates": {}})
    if state["policy_sha256"] == V1_POLICY_SHA:
        state["legacy_policy_sha256"] = V1_POLICY_SHA
        state["policy_sha256"] = POLICY_SHA
    if state["policy_sha256"] != POLICY_SHA:
        raise ValueError("Frozen directional research policy changed")
    report = {"policy_sha256": POLICY_SHA, "research_only": True, "orders": False,
              "cost_basis": "MODEL_ROUND_TRIP_BPS_NOT_EXECUTION", "assets": {}}
    completed = state.setdefault("completed", {})
    indices = {k:i for i,k in enumerate(rules)}
    for asset in assets:
        eligible = list(_records(rows, asset, now))
        c = state["candidates"].get(asset)
        prior = completed.setdefault(asset, [])
        if c and c.get("terminal_at") and now > utc(c["terminal_at"]):
            prior.append(state["candidates"].pop(asset))
            c = None
        screen = {}
        if c is None:
            chosen = []
            cutoff = utc(prior[-1]["terminal_at"]) if prior else None
            recent = [r for r in eligible if cutoff is None or utc(r["observed"]) > cutoff]
            recent = recent[-POLICY["screen_cap"]:]
            used = {c["variant"] for c in prior}
            for key, names in POLICY["variants"].items():
                if key in used or len(prior) >= POLICY["max_trials_per_asset"]:
                    continue
                if key == "sampled_flow_confirm" and asset not in ("BTC", "ETH"):
                    continue
                xs = [x for r in recent if (x := _mark(r,names,indices,now)) is not None]
                m = screen[key] = metrics(xs)
                if _passes(xs, POLICY["screen_min_exact"], POLICY["screen_min_active"],
                           parent_filter=key in POLICY["parent_filters"]):
                    edge = m["net_1x_bps_per_opportunity"] - max(0, m["parent_1x_bps_per_opportunity"],
                                                                m["long_1x_bps_per_opportunity"])
                    chosen.append((edge,key,m))
            if chosen:
                _,key,m = max(chosen)
                c = state["candidates"][asset] = {"variant":key, "policy_sha256":POLICY_SHA, "frozen_at":now.isoformat(),
                    "deadline":(now+timedelta(days=POLICY["days"])).isoformat(),
                    "screen":m, "marks":[], "cursor":now.isoformat(), "missing":0,
                    "status":"REGISTERED_NO_FORWARD_EVIDENCE"}
        if c is not None and c["status"] in ("REGISTERED_NO_FORWARD_EVIDENCE", "OBSERVING"):
            frozen = POLICIES[c.get("policy_sha256", V1_POLICY_SHA)]
            for r in eligible:
                t = utc(r["observed"])
                if t <= utc(c["cursor"]):
                    continue
                if window(t,frozen["hours"])[1] > utc(c["deadline"]):
                    break
                if r["labels"].get("4",{}).get("status","PENDING") == "PENDING":
                    break
                x = _mark(r,frozen["variants"][c["variant"]],indices,now,frozen["control"])
                c["cursor"] = t.isoformat()
                if x is None:
                    c["missing"] += 1
                else:
                    c["marks"].append([t.isoformat(), *x])
                    c["status"] = "OBSERVING"
                if len(c["marks"]) >= frozen["forward_exact_target"]:
                    c["status"] = ("INDEPENDENT_REPLICATION_NEEDED"
                        if _passes([m[1:] for m in c["marks"]], frozen["forward_exact_target"],
                                   frozen["forward_min_active"], parent_filter=c["variant"] in frozen["parent_filters"]) else "NO_DEMONSTRATED_ADVANTAGE")
                    c["terminal_at"] = now.isoformat()
                    break
            if (c["status"] in ("REGISTERED_NO_FORWARD_EVIDENCE", "OBSERVING")
                    and now > utc(c["deadline"])+timedelta(hours=96)):
                c["status"] = "INSUFFICIENT_EXACT_FORWARD_EVIDENCE"
                c["terminal_at"] = now.isoformat()
        if c is None:
            report["assets"][asset] = {"status":("TRIAL_LIMIT_REACHED" if len(prior)>=POLICY["max_trials_per_asset"]
                else "NO_QUALIFYING_CANDIDATE"), "screen":screen}
        else:
            report["assets"][asset] = {k:v for k,v in c.items() if k != "marks"}
            report["assets"][asset]["policy_sha256"] = c.get("policy_sha256", V1_POLICY_SHA)
            report["assets"][asset]["forward"] = metrics([m[1:] for m in c["marks"]])
        report["assets"][asset]["completed"] = [
            {"variant":p["variant"], "policy_sha256":p.get("policy_sha256", V1_POLICY_SHA),
             "frozen_at":p["frozen_at"],
             "terminal_at":p["terminal_at"], "status":p["status"],
             "forward":metrics([m[1:] for m in p["marks"]])} for p in prior]
    return state, report
