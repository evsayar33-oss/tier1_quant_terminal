"""Pre-registered descriptive 4h holdout for the sample-imbalance hypothesis.

Signals and labels use ONLY persisted observations. 4h blocks do not overlap.
No model fitting, hyperparameter search, automatic promotion or trade claim.
"""
from __future__ import annotations
import math
from datetime import datetime, timedelta
from typing import Any


def _float(x):
    try:
        a = float(x)
        return a if math.isfinite(a) else None
    except (TypeError, ValueError):
        return None


def evaluate(rows: list[dict[str, Any]], *,
             horizon_hours: int = 4, min_n: int = 100) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for asset in ("BTC", "ETH"):
        obs = []
        # One stable reference price per hour, independent of exchange sample.
        for r in rows:
            if r.get("asset") != asset or r.get("market") != "spot":
                continue
            p = _float(r.get("reference_price"))
            if p is None or p <= 0:
                continue
            try:
                t = datetime.fromisoformat(r["ts"])
            except (ValueError, TypeError, KeyError):
                continue
            if t.tzinfo is None:
                continue
            obs.append((t, p, r))
        obs.sort(key=lambda x: x[0])
        selected = []
        last_exit = None
        missing_target = flat_target = overlap_excluded = 0
        for t, p, r in obs:
            if r.get("status") != "OK_SAMPLE":
                continue
            im = _float(r.get("imbalance"))
            if im is None or im == 0:
                continue
            if last_exit is not None and t < last_exit:
                overlap_excluded += 1
                continue
            # Only future timestamps may provide the label. Require a
            # 4h..5h observation (never substitute a stale 24h bar).
            future = next(((ft, fp) for ft, fp, _ in obs
                           if t + timedelta(hours=horizon_hours) <= ft <=
                           t + timedelta(hours=horizon_hours + 1)), None)
            if future is None:
                # Preserve the scheduled window even when its outcome is missing.
                last_exit = t + timedelta(hours=horizon_hours + 1)
                missing_target += 1
                continue
            ft, fp = future
            # Measure non-overlap using the actual exit, not the nominal horizon.
            # Flat outcomes also consume a window; they cannot select later signals.
            last_exit = ft
            if fp == p:
                flat_target += 1
                continue
            ret = fp / p - 1
            selected.append({"signal_ts": t, "target_ts": ft,
                             "pred": 1 if im > 0 else -1,
                             "actual": 1 if ret > 0 else -1,
                             "return_4h": ret})
        n = len(selected)
        hit = sum(x["pred"] == x["actual"] for x in selected)
        baseline = sum(x["actual"] > 0 for x in selected)
        if n:
            p = hit / n
            # Wilson 95% interval. Not a proof of independent trials.
            z = 1.96
            den = 1 + z * z / n
            center = (p + z * z / (2 * n)) / den
            width = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
            ci = [round(center - width, 4), round(center + width, 4)]
        else:
            ci = None
        out[asset] = {"non_overlapping_n": n,
                      "diagnostic_version": "ACTUAL_EXIT_NONOVERLAP_V2",
                      "scheduled_windows": n + missing_target + flat_target,
                      "missing_target_windows": missing_target,
                      "flat_target_windows": flat_target,
                      "overlap_excluded": overlap_excluded,
                      "direction_hit": round(hit / n, 4) if n else None,
                      "always_long_hit": round(baseline / n, 4) if n else None,
                      "wilson_95_unadjusted": ci,
                      "readiness": "DESCRIPTIVE_ONLY" if n >= min_n else "INSUFFICIENT",
                      "qualifiers": "snapshot bias, asset-specific venue, no execution costs, unadjusted interval; no promotion"}
    return out


def as_markdown(data: dict[str, Any]) -> list[str]:
    lines = ["## 4-hour prospective diagnostic (NOT trading edge)", "",
             "Signals use sampled spot aggressor flow and actual non-overlapping 4–5h windows. Missing and flat outcomes are excluded from directional accuracy, but reserve their window.",
             "The interval is unadjusted and cannot establish causal alpha.",
             "",
             "| Asset | Non-overlap N | Missing | Flat | Overlap excluded | Hit | Always-long | Wilson 95% | Verdict |",
             "|---|---:|---:|---:|---:|---:|---:|---|---|"]
    for a, z in data.items():
        fmt = lambda v: "-" if v is None else f"{100*v:.1f}%"
        ci = z["wilson_95_unadjusted"]
        citxt = "-" if ci is None else f"{fmt(ci[0])} to {fmt(ci[1])}"
        lines.append(f"| {a} | {z['non_overlapping_n']} | {z['missing_target_windows']} | {z['flat_target_windows']} | {z['overlap_excluded']} | {fmt(z['direction_hit'])} | "
                     f"{fmt(z['always_long_hit'])} | {citxt} | {z['readiness']} |")
    return lines
