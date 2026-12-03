"""Exact implicit higher-order catalog and immutable prospective bit-mask evidence.

Every subset of >=3 frozen base slots, every equal-vote threshold and its
inverse, and every opposed anchor and its inverse is registered at once. The
full catalog is represented in O(n) metadata, not one billions-row table.
A rank computes an exact result from the frozen, compact observation ledger;
no historical winner screen, imputation, overlapping windows or promotion.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from math import comb,isfinite
from evidence_windows import utc,grade_endpoint

VERSION='T1_HIGHER_ORDER_V1'
STRESS=(2.,5.,10.)
HOUR_NS=3600*10**9
# Keep the existing new-rank throughput. Each size can recheck at most one
# previously materialized rank in a cycle after prospective labels change.



def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()


def count(n,k):
    return comb(n,k)*4*k if 3<=k<=n else 0


def subset(n,k,rank):
    """Colexicographic combinadic unranking; no combinations list required."""
    if not 0<=rank<comb(n,k):raise ValueError('subset rank out of range')
    result=[]
    for size in range(k,0,-1):
        lo,hi=size-1,n
        while lo+1<hi:
            mid=(lo+hi)//2
            if comb(mid,size)<=rank:lo=mid
            else:hi=mid
        result.append(lo);rank-=comb(lo,size);n=lo
    return tuple(reversed(result))


def plan(names,k,rank):
    if not 0<=rank<count(len(names),k):raise ValueError('higher-order rank out of range')
    sr,mode=divmod(rank,4*k);inds=subset(len(names),k,sr)
    family='threshold' if mode<2*k else 'opposed_anchor'
    index,reverse=divmod(mode%(2*k),2)
    return {'size':k,'rank':rank,'slots':[names[i] for i in inds],
            'mask':sum(1<<i for i in inds),'kind':family,'threshold':index+1 if family=='threshold' else None,
            'anchor':inds[index] if family=='opposed_anchor' else None,'reverse':bool(reverse)}


def registration(names,horizons,now,frozen=None):
    spec={'version':VERSION,'names':list(names),'horizons':list(horizons),'costs_bps':list(STRESS),
          'catalog_formula':'4*k*C(n,k), k=3..n; all equal vote thresholds and opposed anchors, both signs'}
    h=digest(spec)
    if frozen is not None:
        if frozen.get('catalog_sha256')!=h or frozen.get('catalog')!=spec or utc(frozen['registered_utc'])>utc(now):
            raise ValueError('higher-order catalog changed; register new version without erasing prior evidence')
        return frozen
    return {'catalog':spec,'catalog_sha256':h,'registered_utc':utc(now).isoformat()}


def initialize(names,horizons,now,state=None):
    if state is None:
        return {'registration':registration(names,horizons,now),'rows':[],
                'frontier':{str(k):0 for k in range(3,len(names)+1)},'sweeps':{str(k):0 for k in range(3,len(names)+1)},
                'last_hour':{},'materializations':0}
    registration(names,horizons,now,state['registration'])
    return state


def observe(state,row):
    if row['eligibility']!='FRESH':return False
    observed=utc(row['observed']);reg=state['registration']
    if observed<utc(reg['registered_utc']):raise ValueError('pre-registration observation')
    asset=row['asset'];hour=observed.value//HOUR_NS
    if asset in state['last_hour'] and hour<=state['last_hour'][asset]:return False
    if len(row['signals'])!=len(reg['catalog']['names']):raise ValueError('frozen signal layout mismatch')
    known=up=down=0
    for i,x in enumerate(row['signals']):
        if x in (-1,0,1):
            known|=1<<i
            if x==1:up|=1<<i
            elif x==-1:down|=1<<i
    state['rows'].append({'asset':asset,'observed':observed.isoformat(),'hour':int(hour),'known':known,'up':up,'down':down,'labels':{}})
    state['last_hour'][asset]=int(hour)
    return True


def settle(state,frames,now):
    now_hour=utc(now).value//HOUR_NS
    for row in state['rows']:
        for h in state['registration']['catalog']['horizons']:
            if str(h) in row['labels'] or now_hour<row['hour']+h+2:continue
            frame=frames.get(row['asset'])
            attrs=getattr(frame,'attrs',{})
            if attrs.get('is_synthetic') or attrs.get('status') in ('STALE','MISSING','PROXY'):frame=None
            v=grade_endpoint(frame,row['observed'],h,now,contiguous=h==4)
            if v['status']!='PENDING':row['labels'][str(h)]=v


def signal(row,spec):
    mask=spec['mask']
    if row['known']&mask!=mask:return None
    u=(row['up']&mask).bit_count();d=(row['down']&mask).bit_count()
    if spec['kind']=='threshold':
        q=spec['threshold'];v=1 if u>=q and d<q else -1 if d>=q and u<q else 0
    else:
        a=1<<spec['anchor'];k=spec['size']
        v=1 if row['up']&a and d==k-1 else -1 if row['down']&a and u==k-1 else 0
    return -v if spec['reverse'] else v


def evaluate(state,spec,asset,horizon,*,asset_rows=None):
    reg=state['registration'];k=int(horizon)
    if k not in reg['catalog']['horizons']:raise ValueError('unknown horizon')
    counts={'source_rows':0,'undefined_signal':0,'overlap':0,'scheduled':0,'pending':0,'missing_endpoint':0,'exact':0,'active':0,'neutral':0,'positive_stress10':0}
    sums={str(c):0.0 for c in STRESS};last=-1
    # Source rows are append-only and chronological for each asset. The
    # first *defined* candidate reserves a window independently of all others.
    for row in state['rows'] if asset_rows is None else asset_rows:
        if row['asset']!=asset:continue
        counts['source_rows']+=1
        v=signal(row,spec)
        if v is None:
            counts['undefined_signal']+=1;continue
        start=row['hour']+1
        if start<last:
            counts['overlap']+=1;continue
        last=start+k;counts['scheduled']+=1
        label=row['labels'].get(str(k))
        if label is None:
            counts['pending']+=1;continue
        if label['status']!='EXACT':
            counts['missing_endpoint']+=1;continue
        r=float(label['log_return'])*10000
        if not isfinite(r):raise ValueError('nonfinite endpoint')
        counts['exact']+=1;counts['active']+=int(v!=0);counts['neutral']+=int(v==0)
        for c in STRESS:sums[str(c)]+=v*r-abs(v)*c
        counts['positive_stress10']+=int(v*r-abs(v)*10>0)
    n=counts['exact']
    return {**counts,'net_bps_per_exact_window':{c:(s/n if n else None) for c,s in sums.items()},
            'status':'MEASURED_DESCRIPTIVE' if n else 'WAITING_EVIDENCE','research_only':True,'paper_approved':False,'live_allowed':False}


def _revisit_rank(state,key,total,terminal_labels):
    """Round-robin a frozen prefix so a growing frontier cannot prevent wrap."""
    r=state["revisit"].setdefault(key,{"next":0,"limit":0,"passes":0,"generation":0})
    seen=total if state["sweeps"][key] else min(state["frontier"][key],total)
    if r["next"]>=r["limit"]:
        if not seen or terminal_labels<=r["generation"]:
            return None
        r.update(next=0,limit=seen,generation=terminal_labels)
    rank=r["next"]
    r["next"]+=1
    if r["next"]==r["limit"]:
        r["passes"]+=1
    return rank


def summarize(state,assets):
    reg=state['registration'];names=reg['catalog']['names'];n=len(names);hs=reg['catalog']['horizons'];latest=[]
    grouped={a:[] for a in assets}
    terminal_labels=0
    for row in state['rows']:
        if row['asset'] in grouped:grouped[row['asset']].append(row)
        terminal_labels+=len(row['labels'])
    state.setdefault('revisit',{})
    state.setdefault('revisit_materializations',0)
    # A completed sweep stays idle until new terminal labels exist. An
    # in-progress sweep finishes even if this cycle acquires no other labels.
    revisited=[]
    def measure(k,rank):
        spec=plan(names,k,rank)
        cells={a:{str(h):evaluate(state,spec,a,h,asset_rows=grouped[a]) for h in hs} for a in assets}
        return {'spec':spec,'cells':cells}
    for key in state['frontier']:
        k=int(key);total=count(n,k);r=state['frontier'][key]
        prior=_revisit_rank(state,key,total,terminal_labels)
        if prior is not None:
            revisited.append(measure(k,prior))
            state['revisit_materializations']+=1
        if r>=total:
            # Completed full pass, never lose or overwrite the frozen source rows.
            state['sweeps'][key]+=1;r=0
        latest.append(measure(k,r));state['frontier'][key]=r+1;state['materializations']+=1
    return {'registration':reg,'catalog_size':str(sum(count(n,k) for k in range(3,n+1))),
            'catalog_by_size':{str(k):str(count(n,k)) for k in range(3,n+1)},
            'rank_frontier':dict(state['frontier']),'completed_passes':dict(state['sweeps']),
            'materializations':state['materializations'],'source_rows':len(state['rows']),
            'latest_materialized':latest,'latest_revisited':revisited,
            'revisit_materializations':state['revisit_materializations'],
            'revisit_progress':{k:dict(v) for k,v in state['revisit'].items()},
            'revisit_scope':'bounded re-measurements on newly matured labels; not unique tests or promotion',
            'scope':'complete implicit catalog; exact on-demand rank replay; materialized ranks distinct from catalog size',
            'paper_approved':False,'live_allowed':False}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--ledger',default='challenger_evidence.json');p.add_argument('--size',type=int,required=True);p.add_argument('--rank',type=int,required=True);p.add_argument('--asset',required=True);p.add_argument('--horizon',type=int,required=True);a=p.parse_args()
    from pathlib import Path
    state=json.loads(Path(a.ledger).read_text())['higher_order']
    sp=plan(state['registration']['catalog']['names'],a.size,a.rank)
    print(json.dumps({'spec':sp,'metrics':evaluate(state,sp,a.asset,a.horizon)},indent=2,allow_nan=False))

if __name__=='__main__':main()
