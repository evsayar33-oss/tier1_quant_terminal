"""Read-only long/short research scenarios. No broker code or order authorization."""
from __future__ import annotations

import hashlib
import json
import math
from datetime import datetime, timedelta, timezone
from statistics import mean

# Explicit research proposals; product selection and feed authorization are not implied.
PROFILE = {
    "BTC": ("BTC-USD", "SPOT", "24/7", "USD", ("CPI", "NFP", "FOMC", "EXCHANGE", "REGULATOR")),
    "ETH": ("ETH-USD", "SPOT", "24/7", "USD", ("CPI", "NFP", "FOMC", "EXCHANGE", "REGULATOR")),
    "NQ": ("MNQ", "CME", "CME_EQUITY", "USD", ("CPI", "NFP", "FOMC", "EARNINGS")),
    "SPX": ("MES", "CME", "CME_EQUITY", "USD", ("CPI", "NFP", "FOMC", "EARNINGS")),
    "BRENT": ("B", "ICE_EU", "ICE_BRENT", "USD", ("EIA_OIL", "OPEC", "SUPPLY", "GEOPOLITICS")),
    "XAU": ("MGC", "COMEX", "CME_METALS", "USD", ("CPI", "NFP", "FOMC", "DOLLAR_RATES")),
    "XAG": ("SIL", "COMEX", "CME_METALS", "USD", ("CPI", "NFP", "FOMC", "DOLLAR_RATES", "INDUSTRIAL")),
}
POLICY = {"version": "SEVEN_MARKET_RESEARCH_V1", "breakout": 20, "trend_days": 50,
          "atr": 14, "entry_atr": .25, "stop_atr": .25, "lookback_stop": 5,
          "target_r": 2, "hold_bars": 12, "event_before_minutes": 60,
          "event_after_hours": 4, "profiles": PROFILE}
POLICY_ID = hashlib.sha256(json.dumps(POLICY, sort_keys=True).encode()).hexdigest()

FUTURES_POLICY_ID = hashlib.sha256(json.dumps(
    {**POLICY, "version": "SEVEN_MARKET_FUTURES_V2",
     "contract_horizon": "13_FULL_PREVERIFIED_4H_SLOTS_BEFORE_GUARD"},
    sort_keys=True).encode()).hexdigest()


def utc(v):
    d = datetime.fromisoformat(v)
    if d.tzinfo is None or d.utcoffset() is None:
        raise ValueError("timezone required")
    return d.astimezone(timezone.utc)


def number(n):
    return type(n) in (float, int) and math.isfinite(n)


def valid_bar(r):
    return (all(number(r[k]) and r[k] > 0 for k in ("open", "high", "low", "close"))
            and r["low"] <= min(r["open"], r["close"])
            <= max(r["open"], r["close"]) <= r["high"])


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, allow_nan=False).encode()).hexdigest()


def card(asset, packet, direction=1):
    """Freeze a card using only predecision evidence. Caller supplies a trusted calendar."""
    product, venue, calendar, currency, topics = PROFILE[asset]
    out = dict(asset=asset, product=product, currency=currency, calendar=calendar,
               venue_class=venue, version=POLICY_ID if venue == "SPOT" else FUTURES_POLICY_ID, trade_authorized=False,
               signal_at=packet.get("decision_at"), direction=direction)
    def stop(reason):
        return {**out, "status": reason}
    if type(direction) != int or direction not in (1, -1) or (venue == "SPOT" and direction < 0):
        return stop("DIRECTION_NOT_SUPPORTED")
    try:
        now = utc(packet["decision_at"])
        source = packet["price_source"]
        if (not source["receipt"] or not source["venue"] or source["venue_class"] != venue
                or source["product"] != product or source["currency"] != currency
                or (venue != "SPOT" and not source.get("listed_contract"))):
            return stop("PRODUCT_UNVERIFIED")
        if source.get("series_kind") != ("SPOT" if venue == "SPOT" else "LISTED_CONTRACT"):
            return stop("PRODUCT_UNVERIFIED")
        cert = packet["calendar_receipt"]
        if not cert["receipt"] or cert["calendar"] != calendar or utc(cert["known_at"]) > now:
            return stop("CALENDAR_UNVERIFIED")
        next_open = utc(cert["next_open"])
        if next_open <= now or (packet.get("contract_guard_at") and next_open >= utc(packet["contract_guard_at"])):
            return stop("INVALID_ENTRY_CLOCK")
        if venue != "SPOT" and not packet.get("contract_guard_at"):
            return stop("CONTRACT_EXPIRY_UNVERIFIED")
        horizon = None
        if venue != "SPOT":
            try:
                raw = cert["forward_slots"]
                if not isinstance(raw, (list, tuple)) or len(raw) != POLICY["hold_bars"] + 1:
                    return stop("CONTRACT_HORIZON_UNVERIFIED")
                horizon = [(utc(a), utc(b)) for a, b in raw]
                if (horizon[0][0] != next_open
                        or any(b - a != timedelta(hours=4) for a, b in horizon)
                        or any(x[1] > y[0] for x, y in zip(horizon, horizon[1:]))):
                    return stop("CONTRACT_HORIZON_UNVERIFIED")
            except (KeyError, ValueError, TypeError):
                return stop("CONTRACT_HORIZON_UNVERIFIED")
            if horizon[-1][1] > utc(packet["contract_guard_at"]):
                return stop("CONTRACT_HORIZON_CROSSES_GUARD")
        bars = packet["bars"][-21:]
        ds = packet["daily"][-50:]
        if len(bars) != 21 or len(ds) != 50:
            return stop("INSUFFICIENT_HISTORY")
        def exact(rows, schedule, kind):
            intervals = [(utc(r["start"]), utc(r["end"])) for r in rows]
            expected = [(utc(x[0]), utc(x[1])) for x in schedule]
            return (intervals == expected and all(a < b <= now for a, b in intervals)
                    and (kind != "intraday" or all(b-a == timedelta(hours=4) for a,b in intervals))
                    and all(x[1] <= y[0] for x, y in zip(intervals, intervals[1:]))
                    and all(valid_bar(r) and r["series_id"] == source["receipt"]
                            and utc(r["end"]) <= utc(r["known_at"]) <= now for r in rows)
                    and (kind != "intraday" or intervals[-1][1] == utc(cert["last_close"])))
        if not exact(bars, cert["intraday"], "intraday") or not exact(ds, cert["daily"], "daily"):
            return stop("PRICE_WINDOWS_UNVERIFIED")
        cost = packet["cost"]
        parts = [cost[k] for k in ("fee_bps", "spread_bps", "slippage_bps")]
        cost_guard = (cost["receipt"] and cost["venue"] == source["venue"] and cost["product"] == product
                      and utc(cost["known_at"]) <= now <= utc(cost["valid_through"])
                      and all(number(x) and x >= 0 for x in parts) and 0 < sum(parts) < 1000)
        if not cost_guard:
            return stop("COST_UNVERIFIED")
        sigma = mean(max(b["high"]-b["low"], abs(b["high"]-a["close"]), abs(a["close"]-b["low"]))
                     for a,b in list(zip(bars, bars[1:]))[-14:])
        close = bars[-1]["close"]
        avg = mean(x["close"] for x in ds)
        edge = (max(b["high"] for b in bars[:-1]) if direction == 1
                else min(b["low"] for b in bars[:-1]))
        if direction*(close-edge) <= 0 or direction*(ds[-1]["close"]-avg) <= 0:
            return stop("NO_PRICE_SETUP")
        level = (min(b["low"] for b in bars[-5:]) if direction == 1
                 else max(b["high"] for b in bars[-5:]))
        invalidation = level-direction*.25*sigma
        limit = close+direction*.25*sigma
        if sigma <= 0 or invalidation <= 0 or limit <= 0 or direction*(limit-invalidation) <= 0:
            return stop("INVALID_RISK")
        # Paired no-news control plus source-complete risk-filter lane.
        news = packet.get("event_calendar") or {}
        blocked, refs = "EVENT_COVERAGE_UNVERIFIED", []
        if (news.get("receipt") and set(topics) <= set(news["covered_topics"])
                and utc(news["known_at"]) <= now
                and utc(news["valid_from"]) <= now - timedelta(hours=4)
                and utc(news["valid_through"]) >= next_open + timedelta(hours=1)):
            blocked = "CLEAR"
            for event in news["events"]:
                t = utc(event["at"])
                if (event["kind"] not in topics or utc(event["known_at"]) > now
                        or not event["source_url"].startswith("https://")):
                    continue
                if t-timedelta(hours=1) <= next_open < t+timedelta(hours=4):
                    refs.append(event["source_url"])
            if refs:
                blocked = "EVENT_BLACKOUT"
        frozen = {**out, "status": "FROZEN_RESEARCH_CARD", "entry_expected": next_open.isoformat(),
                "entry_bound":limit, "stop":invalidation, "target_r":2, "hold_bars":12,
                "cost_1x_bps":sum(parts), "cost_2x_bps":2*sum(parts),
                "event_filter":blocked, "event_refs":refs, "price_receipt":source["receipt"],
                "listed_contract":source.get("listed_contract"), "calendar_receipt":cert["receipt"],
                "cost_receipt":cost["receipt"], "event_receipt":news.get("receipt"),
                "contract_guard_at":packet.get("contract_guard_at")}
        if horizon is not None:
            frozen["forward_slots"] = [[a.isoformat(), b.isoformat()] for a, b in horizon]
        return {**frozen, "card_sha256": digest(frozen)}
    except (KeyError, ValueError, TypeError, OverflowError):
        return stop("INPUT_UNVERIFIED")


def replay(card_, execution, variant="fixed", lane="price"):
    """Settle a frozen card; chronology from a separately verified execution calendar."""
    def result(status, **extra):
        return dict(status=status, trade_authorized=False, **extra)
    if variant not in ("fixed","trail") or lane not in ("price","event"):
        return result("UNKNOWN_VARIANT")
    if card_["status"] != "FROZEN_RESEARCH_CARD":
        return result("NO_FROZEN_CARD")
    if card_.get("venue_class") != "SPOT" and card_["version"] == POLICY_ID:
        return result("LEGACY_CONTRACT_HORIZON_UNVERIFIED")
    expected_version = POLICY_ID if card_.get("venue_class") == "SPOT" else FUTURES_POLICY_ID
    if card_["version"] != expected_version:
        return result("NO_FROZEN_CARD")
    if lane == "event" and card_["event_filter"] != "CLEAR":
        return result(card_["event_filter"])
    try:
        if card_.get("card_sha256") != digest({k:v for k,v in card_.items() if k != "card_sha256"}):
            return result("CARD_CHANGED")
        bars=execution["bars"]
        if (not execution["receipt"] or execution["calendar"] != card_["calendar"]
                or execution["price_receipt"] != card_["price_receipt"]
                or execution.get("listed_contract") != card_["listed_contract"]):
            return result("EXECUTION_SERIES_UNVERIFIED")
        if not bars:
            return result("AWAITING_ENTRY")
        s=card_["direction"]
        at=utc(card_["entry_expected"])
        now=utc(execution["as_of"])
        expected=[(utc(a),utc(b)) for a,b in execution["slots"]]
        actual=[(utc(b["start"]),utc(b["end"])) for b in bars]
        if expected_version == FUTURES_POLICY_ID:
            frozen_slots = [(utc(a), utc(b)) for a,b in card_["forward_slots"]]
            n = min(len(expected), len(frozen_slots))
            if expected[:n] != frozen_slots[:n]:
                return result("FROZEN_CONTRACT_CALENDAR_MISMATCH")
        if (not expected or expected[0][0] != at or actual != expected[:len(bars)]
                or any(b-a != timedelta(hours=4) for a,b in expected)
                or any(a[1] > b[0] for a,b in zip(expected,expected[1:]))):
            return result("MISSING_OR_MISALIGNED_BARS")
        for b,(a,e) in zip(bars,actual):
            if (not valid_bar(b) or b["series_id"] != card_["price_receipt"]
                    or not e <= utc(b["known_at"]) <= now):
                return result("EXECUTION_PRICE_UNVERIFIED")
        entry=bars[0]["open"]
        if s*(entry-card_["entry_bound"]) > 0:
            return result("ENTRY_BOUND_EXCEEDED")
        stop=card_["stop"]
        risk=s*(entry-stop)
        if risk<=0:
            return result("OPEN_BEYOND_STOP")
        target=entry+s*card_["target_r"]*risk
        guard=utc(card_["contract_guard_at"]) if card_["contract_guard_at"] else None
        def close(label,fill,i,ambig=False):
            gross=10000*s*(fill-entry)/entry
            return result(label, entry=entry, exit=fill, exit_bar=i+1,
                          exit_window_start=bars[i]["start"], exit_window_end=bars[i]["end"],
                          ambiguous_intrabar=ambig, initial_risk=risk,
                          net_1x_bps=gross-card_["cost_1x_bps"],
                          net_2x_bps=gross-card_["cost_2x_bps"])
        for i,b in enumerate(bars[:card_["hold_bars"]+1]):
            a,e=actual[i]
            if guard and (a >= guard or (e > guard and i < card_["hold_bars"])):
                return result("CONTRACT_GUARD_REQUIRES_EARLIER_EXIT")
            op, hi, lo=b["open"],b["high"],b["low"]
            if i>=card_["hold_bars"]:
                return close("TIME_EXIT",op,i)
            adverse=lo if s==1 else hi
            favorable=hi if s==1 else lo
            if s*(op-stop)<=0:
                return close("STOP_GAP",op,i)
            # Do not claim positive slippage on favorable target gaps.
            if variant=="fixed" and s*(op-target)>=0:
                return close("TARGET",target,i)
            hit_stop=s*(adverse-stop)<=0
            hit_target=variant=="fixed" and s*(favorable-target)>=0
            if hit_stop:
                return close("STOP",stop,i,hit_target)
            if hit_target:
                return close("TARGET",target,i)
            if variant=="trail" and i>=2:
                window=bars[i-2:i+1]
                ref=min(b["low"] for b in window) if s==1 else max(b["high"] for b in window)
                stop=max(stop,ref) if s==1 else min(stop,ref)
        return result("OBSERVING")
    except (KeyError, ValueError, TypeError, OverflowError):
        return result("EXECUTION_INPUT_UNVERIFIED")
