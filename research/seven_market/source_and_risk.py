"""Evidence classification and a USD-only simulated portfolio risk check; no I/O."""
from decimal import Decimal, InvalidOperation, ROUND_FLOOR
from datetime import timedelta
from urllib.parse import urlparse
import math
import re
import hashlib
from statistics import median

from seven_market import PROFILE, digest, utc

GROUP = {"BTC": "CRYPTO", "ETH": "CRYPTO", "NQ": "US_EQUITY", "SPX": "US_EQUITY",
         "BRENT": "ENERGY", "XAU": "METALS", "XAG": "METALS"}
OFFICIAL = {"EIA_OIL": {"www.eia.gov", "eia.gov"},
            "CPI": {"www.bls.gov", "bls.gov"}, "NFP": {"www.bls.gov", "bls.gov"},
            "FOMC": {"www.federalreserve.gov", "federalreserve.gov"},
            "OPEC": {"www.opec.org", "opec.org"}}

def finite(x):
    return type(x) in (float,int) and math.isfinite(x)

def origin(url, allowed):
    u=urlparse(url)
    return u.scheme=="https" and u.hostname in allowed and not u.username and not u.password

def macro(receipt, decision_at, expectation=None):
    """Classify release evidence; signed surprise is never a direction for an asset."""
    out={"trade_authorized":False,"asset_direction":None}
    def ret(status,**more): return dict(out,status=status,**more)
    try:
        cut=utc(decision_at)
        if not origin(receipt["url"],OFFICIAL[receipt["kind"]]) or not receipt["receipt_id"]:
            return ret("SOURCE_NOT_ELIGIBLE")
        seen=utc(receipt["first_seen"])
        if seen>cut:
            return ret("NOT_FIRST_SEEN_AT_DECISION")
        if receipt["kind_of_time"]=="DATE_ONLY":
            return ret("DATE_ONLY_FIRST_SEEN_CONTEXT")
        if receipt["kind_of_time"]=="SCHEDULED":
            return ret("SCHEDULE_ONLY_RISK_CONTEXT")
        if receipt["kind_of_time"]!="PUBLISHED":
            return ret("UNVERIFIED_TIME")
        published=utc(receipt["published_at"])
        if published>seen or published>cut:
            return ret("NOT_AVAILABLE_AT_DECISION")
        value=receipt["actual"]
        if not finite(value) or not receipt["metric"] or not receipt["period"] or not receipt["unit"]:
            return ret("ACTUAL_UNVERIFIED")
        if not expectation:
            return ret("ACTUAL_ONLY_NO_PRE_RELEASE_CONSENSUS",actual=value)
        guard = (expectation["receipt_id"] and origin(expectation["url"],{expectation["verified_host"]})
                 and expectation["provenance_verified"] is True
                 and utc(expectation["published_at"])<=utc(expectation["first_seen"])<published
                 and all(expectation[k]==receipt[k] for k in ("kind","metric","period","unit"))
                 and finite(expectation["value"]))
        if not guard:
            return ret("ACTUAL_ONLY_CONSENSUS_UNVERIFIED",actual=value)
        return ret("PIT_SURPRISE_RESEARCH_ONLY",actual=value,surprise=value-expectation["value"])
    except (KeyError,AttributeError,TypeError,ValueError,OverflowError):
        return ret("INVALID_RECEIPT")

def inspect_spot_bars(response, asset, width_hours, start, end, collected_at):
    """Alpaca US OHLC availability only. A candle isn't an order or actual fill."""
    try:
        if asset not in ("BTC","ETH") or width_hours not in (4,24):
            raise ValueError()
        if response["request"]["feed"]!="us":
            raise ValueError()
        symbol=asset+"/USD"; dt=timedelta(hours=width_hours)
        a,b,seen=map(utc,(start,end,collected_at))
        if not a<b<=seen or a.minute or a.second or a.microsecond or a.hour%width_hours:
            raise ValueError()
        if (b-a)%dt or (b-a)/dt>366:
            raise ValueError()
        target={a+dt*i for i in range((b-a)//dt)}; found={}; duplicate=set()
        for row in response["bars"][symbol]:
            t=utc(row["timestamp"])
            if t not in target:
                continue
            if row["symbol"]!=symbol or not all(finite(row[k]) and row[k]>0 for k in ("open","high","low","close")):
                continue
            if not row["low"]<=min(row["open"],row["close"])<=max(row["open"],row["close"])<=row["high"]:
                continue
            if t in found: duplicate.add(t)
            found[t]=row
        return {"status":"REFERENCE_ONLY","asset":asset,"provider":"ALPACA_US",
                "closed_expected":len(target),"closed_valid":len(found)-len(duplicate),
                "midpoint_possible":True,"execution_verified":False,"trade_authorized":False,
                "received_first_seen_at":seen.isoformat(),
                "bars_digest":digest([found[t] for t in sorted(found) if t not in duplicate])}
    except (KeyError,TypeError,ValueError,OverflowError):
        return {"status":"SOURCE_UNVERIFIED","execution_verified":False,"trade_authorized":False}

def sampled_spread(quotes, asset, begin, end):
    """Descriptive quote spread only; not a typical spread estimate or slippage."""
    try:
        a,b=utc(begin),utc(end)
        if a>=b or b-a>timedelta(minutes=5) or asset not in ("BTC","ETH"):
            raise ValueError()
        result=[]
        for r in quotes["quotes"][asset+"/USD"]:
            t=utc(r["timestamp"])
            bid,ask=r["bid_price"],r["ask_price"]
            if a<=t<b and r["symbol"]==asset+"/USD" and finite(bid) and finite(ask) and 0<bid<=ask:
                result.append(20000*(ask-bid)/(ask+bid))
        return {"n":len(result),"median_bps":median(result) if result else None,"use":"DESCRIPTIVE_ONLY"}
    except (KeyError,ValueError,TypeError,OverflowError):
        return {"n":0,"median_bps":None,"use":"UNVERIFIED"}

def D(v):
    if isinstance(v,bool):
        raise ValueError()
    v=Decimal(str(v))
    if not v.is_finite() or v<0:
        raise ValueError()
    return v

def risk_limit(frozen, profile_terms, book, policy):
    """Size a synthetic USD risk proposal; unsigned/non-fresh inputs fail closed."""
    def out(reason, **more): return dict(status=reason,trade_authorized=False,**more)
    try:
        asset=frozen["asset"]
        if frozen["status"]!="FROZEN_RESEARCH_CARD" or frozen.get("card_sha256")!=digest({k:v for k,v in frozen.items() if k!="card_sha256"}):
            return out("NO_VERIFIED_CARD")
        if (frozen["currency"]!="USD" or book["currency"]!="USD" or profile_terms["currency"]!="USD"
                or profile_terms["product"] != PROFILE[asset][0]
                or profile_terms["listed_contract"]!=frozen["listed_contract"]):
            return out("PRODUCT_OR_CURRENCY_MISMATCH")
        at=utc(frozen["signal_at"])
        if (not profile_terms["receipt"] or not book["receipt"] or not policy["receipt"] or
                not utc(profile_terms["known_at"])<=at<=utc(profile_terms["valid_through"]) or
                not utc(book["as_of"])<=at<=utc(book["valid_through"]) or
                not utc(policy["known_at"])<=at<=utc(policy["valid_through"])):
            return out("RISK_INPUT_STALE_OR_UNVERIFIED")
        start,stop=D(frozen["entry_bound"]),D(frozen["stop"])
        qty_step, min_qty, mult, margin, gap_per_unit = map(D,(profile_terms[k] for k in
            ("quantity_step","min_quantity","multiplier","margin_usd_per_unit","gap_buffer_usd_per_unit")))
        if PROFILE[asset][1]=="SPOT":
            margin=max(margin,start*mult)
        elif qty_step!=qty_step.to_integral_value() or min_qty!=min_qty.to_integral_value():
            return out("CONTRACT_QUANTITY_MUST_BE_INTEGER")
        if min(qty_step, min_qty, mult, margin, start)<=0 or (start-stop)*frozen["direction"]<=0:
            return out("INVALID_RISK_TERMS")
        used_total=D(book["open_risk_usd"])
        used_daily=D(book["daily_loss_usd"])
        limits=[D(policy["per_trade_usd"]), D(policy["total_open_usd"])-used_total,
                D(policy["daily_loss_usd"])-used_daily-used_total,
                D(policy["group_open_usd"][GROUP[asset]])-D(book["group_open_usd"][GROUP[asset]])]
        group_open=D(book["group_open_usd"][GROUP[asset]])
        if group_open>used_total:
            return out("BOOK_RISK_INCONSISTENT")
        room=min(limits)
        if room<=0:
            return out("RISK_LIMIT_REACHED")
        # Size using entry bound plus a separate adverse gap reserve (not a loss guarantee).
        risk_per_unit=abs(start-stop)*mult + gap_per_unit + start*mult*D(frozen["cost_1x_bps"])/10000
        # For a short, the minimum acceptable entry bounds stop distance, but not maximum
        # notional. Require an explicit higher notional cap before sizing short exposure.
        if frozen["direction"]==-1:
            upper=D(profile_terms["short_max_entry"])
            if upper<start:
                return out("SHORT_NOTIONAL_UNVERIFIED")
            risk_per_unit+=(upper-start)*mult*D(frozen["cost_1x_bps"])/10000
        n=(min(room/risk_per_unit,D(book["free_collateral_usd"])/margin)/qty_step).to_integral_value(rounding=ROUND_FLOOR)*qty_step
        if n<min_qty:
            return out("BELOW_MINIMUM_QUANTITY")
        return out("SIMULATED_RISK_SIZE",group=GROUP[asset],quantity=str(n),
                   model_risk_usd=str(n*risk_per_unit),model_collateral_usd=str(n*margin))
    except (KeyError,TypeError,ValueError,InvalidOperation,OverflowError,ZeroDivisionError):
        return out("RISK_INPUT_UNVERIFIED")


def eia_inventory_text(payload, url, first_seen, published_at=None, schedule_receipt=None):
    """Parse dated WPSR text, preserving exact-time proof separately from the value."""
    try:
        if not origin(url,OFFICIAL["EIA_OIL"]) or len(payload)>100_000:
            return None
        week=re.search(r"For the week ending ([A-Za-z]+ \d{1,2}, \d{4})",payload)
        value=re.search(r"Commercial crude oil inventories \(excluding the Strategic Petroleum Reserve\) "
                        r"(increased|decreased) ([\d,.]+) million barrels to ([\d,.]+) million barrels",
                        payload,re.I)
        if not week or not value:
            return None
        from datetime import datetime
        period=datetime.strptime(week[1],"%B %d, %Y").date().isoformat()
        change=float(value[2].replace(",",""))*(-1 if value[1].lower()=="decreased" else 1)
        level=float(value[3].replace(",",""))
        if not finite(change) or not finite(level) or level<=0:
            return None
        timed=bool(published_at and schedule_receipt)
        if timed and (utc(published_at)>utc(first_seen) or not origin(schedule_receipt,OFFICIAL["EIA_OIL"])):
            return None
        if not re.fullmatch(r"/petroleum/supply/weekly/archive/\d{4}/\d{4}_\d{2}_\d{2}/download/summary\.txt",urlparse(url).path):
            return None
        return dict(receipt_id=hashlib.sha256(payload.encode()).hexdigest(),kind="EIA_OIL",
                    url=url,first_seen=first_seen,published_at=published_at if timed else None,
                    schedule_receipt=schedule_receipt if timed else None,
                    kind_of_time="PUBLISHED" if timed else "DATE_ONLY",
                    metric="commercial_crude_change",period=period,unit="millions_bbl",
                    actual=change,level=level,trade_authorized=False)
    except (AttributeError,TypeError,ValueError,OverflowError):
        return None
