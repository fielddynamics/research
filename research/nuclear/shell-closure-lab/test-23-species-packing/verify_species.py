"""All minimum-cut masks, exact label ranges and exchangeable means."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, combinations
from pathlib import Path
import sys
import csv
import json
import numpy as np

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path[:0] = [str(LAB / "test-20-tetb-chamber"), str(LAB / "test-21-junction-strength")]
import verify_chamber as ch

from verify_weights import graphs, frontier
sys.path.insert(0,str(LAB/'test-22-boundary-response'))
from verify_response import rotation, incidence, WORDS, rank


def blocks(edges,cycle=(0,2,3,1)):
    # Each orbit row of M Q repeats three times, up to orientation.
    T=incidence(edges)@rotation(cycle)
    rows=Counter()
    for x in T:
        pair=tuple(sorted(sum(1<<int(i) for i in np.flatnonzero(x==s)) for s in (-1,1)))
        rows[pair]+=1
    assert len(rows)==4 and set(rows.values())=={3}
    assert sum(a+b for a,b in rows).bit_count()==24
    return tuple(sorted(rows))


def signature(w,parts):
    return tuple(sorted(tuple(sorted([(w&a).bit_count(),(w&b).bit_count()])) for a,b in parts))


@lru_cache(None)
def extremes(A,sig):
    # Min and max of 3R at each proton count by min/max convolution.
    lo=hi=[0]
    for a,b in sig:
        opts=[(i+j,(2*(i-j)-a+b)**2) for i in range(a+1) for j in range(b+1)]
        low=[1000]*(len(lo)+a+b)
        high=[-1]*len(low)
        for m,(x,y) in enumerate(zip(lo,hi)):
            for k,cost in opts:
                low[m+k]=min(low[m+k],x+cost)
                high[m+k]=max(high[m+k],y+cost)
        lo,hi=low,high
    free=A+1-len(lo)
    assert free>=0
    return ([min(lo[max(0,k-free):k+1]) for k in range(A+1)],
            [max(hi[max(0,k-free):k+1]) for k in range(A+1)])


def metrics(A,masks,parts):
    sigs=Counter(signature(w,parts) for w in masks)
    lower,upper=[],[]
    diag,blind=0,0
    for sig,count in sigs.items():
        lo,hi=extremes(A,sig)
        lower.append(lo)
        upper.append(hi)
        diag+=count*sum(a+b for a,b in sig)
        blind+=count*sum((a-b)**2 for a,b in sig)
    low=np.min(lower,axis=0)
    high=np.max(upper,axis=0)
    rows=[]
    for z in range(A+1):
        rho=F((2*z-A)**2-A,A*(A-1)) if A>1 else F(0)
        mean=((1-rho)*diag+rho*blind)/(3*len(masks))
        assert low[z]<=3*mean<=high[z]
        rows.append((F(int(low[z]),3),mean,F(int(high[z]),3),F(blind,3*len(masks))))
    assert rows==rows[::-1]
    return rows


def brute(A,masks,edges,expected):
    T=incidence(edges)@rotation()
    values=[[] for _ in range(A+1)]
    for w in masks:
        occupied=[i for i in range(64) if (w>>i)&1]
        for z in range(A+1):
            for subset in combinations(occupied,z):
                x=np.zeros(64,dtype=int)
                x[occupied]=-1
                x[list(subset)]=1
                v=T@x
                values[z].append(int(v@v))
    for row,x in zip(expected,values):
        assert row[:3]==(F(min(x),9),F(sum(x),9*len(x)),F(max(x),9))


def run():
    graph,variants=graphs()
    optimum=frontier(64,graph,set(),True)
    with (LAB/'test-20-tetb-chamber/packing.csv').open() as fp:
        recorded=list(csv.DictReader(fp))
    masks=[]
    for A in range(65):
        v,n,tied=optimum[A,0,0]
        assert n==len(set(tied))==int(recorded[A]['all_cut_ways'])
        assert all(w.bit_count()==A and ch.score(w,graph,False)==v for w in tied)
        masks.append(tied)
    records={(A,z):dict(A=A,Z=z,N=A-z,configurations=len(tied))
             for A,tied in enumerate(masks) for z in range(A+1)}
    summary=dict(configurations=sum(map(len,masks)))
    for tag,edges in variants.items():
        part=blocks(edges)
        for perm in permutations(range(4)):
            ix=[16*perm[i]+4*perm[j]+perm[k] for i,j,k in WORDS]
            def move(w):
                return sum(1<<ix[i] for i in range(64) if w>>i&1)
            cycle=[0]*4
            for j,k in enumerate([0,2,3,1]):
                cycle[perm[j]]=perm[k]
            assert tuple(sorted(tuple(sorted((move(a),move(b)))) for a,b in part))==blocks(edges,cycle)
            if tag=='interior':
                assert all(set(map(move,tied))==set(tied) for tied in masks)
        for A,tied in enumerate(masks):
            rows=metrics(A,tied,part)
            if A<=8:
                brute(A,tied,edges,rows)
            for z,row in enumerate(rows):
                records[A,z].update({tag+'_'+k:str(value)
                    for k,value in zip(['min','mean','max','blind'],row)})
        summary[tag+'_ambiguous']=sum(r[tag+'_min']!=r[tag+'_max'] for r in records.values())
    summary['different_means']=sum(r['interior_mean']!=r['rewired_mean'] for r in records.values())
    # A single proton label can generate each projected coordinate at fixed A=64.
    T=incidence(variants['interior'])@rotation()
    assert np.all(T@np.ones(64,dtype=int)==0)
    summary['one_proton_span']=rank(2*T)
    ch.table(HERE/'inventories.csv',list(records.values()))
    # Exact support on the complete triangular grid before experimental masking.
    sys.path.insert(0,str(LAB/'test-13-mixed-asymmetry'))
    from verify_asymmetry import STENCIL
    grid={(r['Z'],r['N']):r for r in records.values()}
    coeff=[]
    for A in range(65):
        c=dict(A=A)
        for tag in variants:
            b=F(records[A,0][tag+'_mean'])
            slope=(F(records[A,1][tag+'_mean'])-b)/(A-1) if A>1 else F(0)
            c[tag+'_offset']=str(b)
            c[tag+'_coefficient']=str(slope)
            for z in range(A+1):
                assert F(records[A,z][tag+'_mean'])==b+slope*z*(A-z)
        coeff.append(c)
    ch.table(HERE/'coefficients.csv',coeff)
    checks=[]
    for z,n in grid:
        keys=[(z+i,n+j) for i,j in STENCIL]
        if not all(k in grid for k in keys):
            continue
        def contrast(tag):
            return sum(F(grid[k][tag])*s for k,s in zip(keys,STENCIL.values()))
        assert contrast('interior_blind')==0
        for tag in variants:
            A=z+n
            d=lambda k: F(coeff[k][tag+'_coefficient'])
            assert contrast(tag+'_mean')==2*(z-n)*(2*d(A)-d(A-2)-d(A+2))
        checks.append(dict(Z=z,N=n,interior=str(contrast('interior_mean')),
                           rewired=str(contrast('rewired_mean'))))
    summary['grid']=dict(rows=len(checks),active=sum(x['interior']!='0' for x in checks),
                         distinguishing=sum(x['interior']!=x['rewired'] for x in checks))
    ch.table(HERE/'grid.csv',checks)
    (HERE/'results.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(summary)


if __name__=='__main__':
    run()
