"""Exact parametric edge cuts on the 64-address graph."""
from fractions import Fraction
from itertools import permutations
from collections import defaultdict
from pathlib import Path
import sys
import csv
import json
import numpy as np

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path[:0] = [str(LAB / "test-20-tetb-chamber"), str(LAB / "test-21-junction-strength")]
import verify_chamber as ch


def graphs():
    _, graph, outer, _ = ch.geometry(3)
    inner = set(graph)-outer
    # Match the same 24 word endpoints, switching the last two distinct digits.
    control = {tuple(sorted([16*a+4*b+c,16*a+4*c+b]))
               for a,b,c in permutations(range(4),3)}
    assert len(control)==12 and control <= outer
    assert sorted(sum(inner,())) == sorted(sum(control,()))
    return set(graph), dict(interior=inner, rewired=control)


def frontier(n, edges, special, enumerate_all=False):
    """Join dyadic halves. Export only bits incident on unfinished edges.
    Exact line tables, or all tied unit-cost minimizers for Test 23.
    """
    def solve(start,size):
        stop=start+size
        if size==1:
            return {(i,i<<start,0):(0,1,(i<<start,) if enumerate_all else i<<start)
                    for i in (0,1)}
        mid=start+size//2
        left,right=solve(start,size//2),solve(mid,size//2)
        retain=0
        crossing=[]
        for a,b in edges:
            if start<=a<mid<=b<stop:
                crossing.append((a,b,(a,b) in special))
            if (start<=a<stop)!=(start<=b<stop):
                retain |= 1<<(a if start<=a<stop else b)
        output={}
        # Boundary bits alone determine the cost of joining these halves.
        def group(rows):
            groups=defaultdict(list)
            for (k,mask,h),(v,count,w) in rows.items():
                groups[mask].append((k,h,v,count,w))
            return groups
        A,B=group(left),group(right)
        for x,ls in A.items():
            for y,rs in B.items():
                mask=x|y
                exterior=interior=0
                for a,b,inside in crossing:
                    if ((mask>>a)^(mask>>b))&1:
                        if inside:
                            interior+=1
                        else:
                            exterior+=1
                boundary=mask&retain
                for i,u,s,c,w in ls:
                    for j,v,t,d,z in rs:
                        key=(i+j,boundary,u+v+interior)
                        cost=s+t+exterior
                        old=output.get(key)
                        if old is not None and cost>old[0]:
                            continue
                        word=tuple(a|b for a in w for b in z) if enumerate_all else w|z
                        count=c*d
                        if old is not None and cost==old[0]:
                            count+=old[1]
                            word=word+old[2] if enumerate_all else min(word,old[2])
                        output[key]=(cost,count,word)
        return output
    return solve(0,n)


def bounds(a,b,lines):
    # a + b*x <= c + d*x for every feasible line.
    low,high=Fraction(0),None
    for d,(c,_,_) in lines.items():
        if b==d:
            if a>c:
                return None
        elif b<d:
            low=max(low,Fraction(a-c,d-b))
        else:
            cap=Fraction(c-a,b-d)
            high=cap if high is None else min(high,cap)
    return None if high is not None and low>high else (low,high)


def show(x):
    return 'inf' if x is None else str(x)


def brute():
    edges=set(ch.geometry(2)[1])
    hot={(0,1),(6,9)}
    assert hot<=edges
    result={}
    for w in range(1<<16):
        key=(w.bit_count(),0,ch.score(w,hot,False))
        ch.retain(result,key,ch.score(w,edges-hot,False),w,1)
    assert {k:(v,c,w) for k,(v,w,c) in result.items()}==frontier(16,edges,hot)


def run():
    brute()
    graph,variants=graphs()
    with (LAB/'test-20-tetb-chamber/packing.csv').open() as stream:
        old=list(csv.DictReader(stream))
    envelopes,intervals,summary=[],[],{}
    for tag,special in variants.items():
        lines=[{} for _ in range(65)]
        for (k,mask,h),(v,count,w) in frontier(64,graph,special).items():
            assert mask==0 and w.bit_count()==k
            assert (v,h)==(ch.score(w,graph-special,False),ch.score(w,special,False))
            lines[k][h]=(v,count,w)
        bounds_list=[]
        for k,rows in enumerate(lines):
            assert {b:t[:2] for b,t in rows.items()}=={b:t[:2] for b,t in lines[64-k].items()}
            for weight,key in [(1,'all_cut'),(0,'outside_cut')]:
                best=min(v+weight*h for h,(v,_,_) in rows.items())
                ties=sum(n for h,(v,n,_) in rows.items() if v+weight*h==best)
                if weight or tag=='interior':
                    assert best==int(old[k][key]) and ties==int(old[k][key+'_ways'])
            prefix=(1<<k)-1
            a=ch.score(prefix,graph-special,False)
            b=ch.score(prefix,special,False)
            low,high=bounds(a,b,rows)
            bounds_list.append((low,high))
            intervals.append(dict(model=tag,k=k,exterior=a,special=b,low=show(low),high=show(high)))
            for h,(v,count,w) in sorted(rows.items()):
                span=bounds(v,h,rows)
                if span is not None:
                    envelopes.append(dict(model=tag,k=k,exterior=v,special=h,low=show(span[0]),
                          high=show(span[1]),ways=count,witness=format(w,'016x')))
        lo=max(x for x,y in bounds_list)
        hi=min(y for x,y in bounds_list if y is not None)
        summary[tag]=dict(low=show(lo), high=show(hi),
                     lower_active=[i for i,b in enumerate(bounds_list) if b[0]==lo],
                     upper_active=[i for i,b in enumerate(bounds_list) if b[1]==hi])
    ch.table(HERE/'envelope.csv',envelopes)
    ch.table(HERE/'prefix.csv',intervals)
    (HERE/'results.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(summary)
    if '--plot' in sys.argv:
        import matplotlib.pyplot as plt
        fig,axes=plt.subplots(2,1,figsize=(10,5),sharex=True,layout='constrained')
        for ax,(tag,title) in zip(axes,[('interior','Interior weights'),('rewired','Same endpoints, different links')]):
            data=[r for r in intervals if r['model']==tag]
            for r in data:
                top=3 if r['high']=='inf' else min(3,float(Fraction(r['high'])))
                ax.vlines(r['k'],float(Fraction(r['low'])),top,color='#16766e',lw=3)
                if r['high']==r['low']:
                    ax.scatter(r['k'],top,c='#cc5714',s=18,zorder=3)
            ax.axhline(1,c='#263d57',lw=.8,ls='--')
            ax.set(title=title,ylim=(-.08,3.1),ylabel='Weight λ',xlim=(-1,65))
        axes[1].set_xlabel('Occupied cells     •     Intervals clipped at 3, isolated optima in orange')
        fig.suptitle('Weights for which the first k addresses minimize the cut',size=15)
        for ext in ('png','pdf'):
            fig.savefig(HERE/('intervals.'+ext),dpi=160)


if __name__=='__main__':
    run()
