"""Test 26. Exact orbit energies under two label ensembles. Run after Tests 1–25."""
import csv
import json
import sys
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import comb
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path[:0] = [str(LAB / folder) for folder in
                ('test-23-species-packing', 'test-25-chamber-transfer')]
import verify_species as sp
import verify_domain as dom

C = dom.fill.XI
TAGS = ['B_uniform','J_uniform','B_local','J_local']
WORDS = sp.WORDS
Q = [15 << (4*i) for i in range(16)]


def read(name):
    with (LAB/name).open() as fp:
        return list(csv.DictReader(fp))


def matchings(edges):
    def orbit(w):
        return sum(1 << int(w.translate(str.maketrans('123',s)),4)
                   for s in ('123','231','312'))
    # Swapping the two bits of every digit conjugates R to its inverse.
    words = [''.join(map(str,w)) for w in WORDS if len(set(w))==3]
    partner = {w:w.translate(str.maketrans('12','21')) for w in words}
    J = {tuple(sorted((orbit(w),orbit(partner[w])))) for w in words}
    B = set(sp.blocks(edges))
    a,b,c,d = map(orbit,('120','130','123','132'))
    def pairs(x,y,z,t):
        return {tuple(sorted(p)) for p in ((x,y),(z,t))}
    assert B-J==pairs(a,c,b,d) and J-B==pairs(a,b,c,d)
    assert len(J)==len(B)==4
    assert sum(sum(J,())).bit_count()==24
    return dict(B=sorted(B),J=sorted(J))


@lru_cache(None)
def local_group(counts):
    # For one quartet, classify occupied slots by +1, -1, 0 in an orbit difference.
    a,b,t = counts
    for_z = []
    for i,j,k in product(range(a+1),range(b+1),range(t+1)):
        z = i+j+k
        ways = comb(a,i)*comb(b,j)*comb(t,k)
        value = 2*(i-j)-a+b
        for_z.append((z,(2*z-a-b-t)**2,ways,value))
    return for_z


@lru_cache(None)
def balanced(groups):
    # State per proton count: min cost, multiplicity, first and second raw sums
    # of the signed charge in a single orbit difference.
    if not groups:
        return ((0,1,0,0),)
    old = balanced(groups[:-1])
    out = [(10**6,0,0,0)]*(len(old)+sum(groups[-1]))
    for z,c,n,v in local_group(groups[-1]):
        for k,(cost,m,s,ss) in enumerate(old):
            best,h,t,u = out[z+k]
            if cost+c > best:
                continue
            if cost+c < best:
                h=t=u=0
            out[z+k] = (cost+c,h+n*m,t+n*(s+v*m),u+n*(ss+2*v*s+v*v*m))
    return tuple(out)


def group_key(mask, pair):
    left,right = pair
    groups = []
    for q in Q:
        w = mask&q
        if w:
            groups.append(((w&left).bit_count(),(w&right).bit_count(),
                           (w&~(left|right)).bit_count()))
    return tuple(sorted(groups))


def brute(A,mask,parts):
    sites = [i for i in range(64) if mask>>i&1]
    high = [0]*(A+1)
    for z in range(A+1):
        counts = Counter()
        for subset in combinations(sites,z):
            protons = sum(1<<i for i in subset)
            def charge(side):
                return 2*(side&protons).bit_count()-(side&mask).bit_count()
            cost = sum(charge(q)**2 for q in Q)
            value = sum((charge(l)-charge(r))**2 for l,r in parts)
            counts[cost,value] += 1
            high[z] = max(high[z],value)
        minimum = min(counts)[0]
        selected = [(v,n) for (c,v),n in counts.items() if c==minimum]
        states = [balanced(group_key(mask,p))[z] for p in parts]
        n = sum(m for v,m in selected)
        assert all(x[:2]==(minimum,n) for x in states)
        assert sum(v*m for v,m in selected)==sum(x[3] for x in states)
    return high


def inventory():
    graph,variants = sp.graphs()
    parts = matchings(variants['interior'])
    frontier = sp.frontier(64,graph,set(),True)
    old,_ = dom.inputs()
    output = {}
    bounds = {}
    for A in range(65):
        masks = frontier[A,0,0][2]
        assert len(masks)==int(old[0,A]['configurations'])
        if A%4==0:
            # A full quartet with two different leading digits contains one buried pair.
            k=A//5
            for w in masks:
                assert sum((w&q)==q for q in Q)==A//4
                assert sum((w&q)==q for i,q in enumerate(Q) if i%5)==k
            special=sum((w&q)==q for w in masks for i,q in enumerate(Q)
                        if i%5 and (i<4 or i%4==0))
            assert 2*special==len(masks)*k
        scores = {}
        for rule,matching in parts.items():
            if A<=8:
                high = [brute(A,w,matching) for w in masks]
                if A in (4,8):
                    bounds[rule+str(A)] = max(h[A//2] for h in high)
            keys = Counter(group_key(w,p) for w in masks for p in matching)
            diag=blind=0
            local = [F(0)]*(A+1)
            for groups,multiplicity in keys.items():
                a = sum(g[0] for g in groups)
                b = sum(g[1] for g in groups)
                diag += (a+b)*multiplicity
                blind += (a-b)**2*multiplicity
                for z,(_,n,_,ss) in enumerate(balanced(groups)):
                    local[z] += F(ss*multiplicity,n)
            scores[rule+'_local'] = [x/(3*len(masks)) for x in local]
            scores[rule+'_uniform'] = []
            for z in range(A+1):
                rho = 1-F(4*z*(A-z),A*(A-1)) if A>1 else F(0)
                scores[rule+'_uniform'].append(((1-rho)*diag+rho*blind)/(3*len(masks)))
        assert all(x==x[::-1] for x in scores.values())
        for z in range(A+1):
            result = {t:scores[t][z] for t in TAGS}
            assert result['B_uniform']==F(old[z,A-z]['interior_mean'])
            output[z,A-z] = result
        if A%4==0:
            assert output[A//2,A//2]['B_local']==F(8*k,9)
            assert output[A//2,A//2]['J_local']==F(7*k,9)
    assert len(output)==2145
    sp.ch.table(HERE/'responses.csv',[dict(Z=z,N=n,**{k:str(v) for k,v in row.items()})
                                      for (z,n),row in output.items()])
    return output,{k:str(F(v,3)) for k,v in bounds.items()}


if __name__=='__main__' and '--inventory' in sys.argv:
    print(inventory()[1])
    sys.exit()


def score(inv, bounds):
    keys,Z,N,names,obs,models,_ = dom.fill.setup()
    assert len(keys)==2548
    masses, contrasts = [], []
    target = {}
    for parity,(i,j) in zip(dom.LABELS,product(range(2),repeat=2)):
        idx = np.flatnonzero((Z+N<=64)&(Z%2==i)&(N%2==j))
        z,n = Z[idx],N[idx]
        centers,D = dom.v.stencils(z,n)
        pred = dict(baseline=models['previous'][idx])
        for tag in TAGS:
            pred[tag] = pred['baseline']-C*np.array([float(inv[keys[q]][tag]) for q in idx])
        for h,q in enumerate(idx):
            masses.append(dict(parity=parity,Z=Z[q],N=N[q],name=names[q],observed=obs[q],
                               **{tag:x[h] for tag,x in pred.items()}))
        for row,(u,v) in zip(D,centers):
            data=dict(parity=parity,Z=u,N=v,observed=row@obs[idx],
                      **{tag:row@x for tag,x in pred.items()})
            contrasts.append(data)
            if (u,v) in [(26,36),(28,34)]:
                # Change in contrast per positive unit penalty.
                change = {tag:-sum(int(row[h])*inv[keys[idx[h]]][tag]
                                   for h in np.flatnonzero(row)) for tag in TAGS}
                for tag in TAGS:
                    assert abs(data[tag]-data['baseline']-float(change[tag])*C)<1e-9
                target[int(u)] = dict(required=float(data['observed']-data['baseline']),
                                      slopes={t:str(x) for t,x in change.items()})
    assert len(masses)==472 and len(contrasts)==216
    scores = []
    for name,rows in [('binding',masses),('contrast',contrasts)]:
        sp.ch.table(HERE/(name+'.csv'),rows)
        for parity in ['pooled',*dom.LABELS]:
            sel = [r for r in rows if parity=='pooled' or r['parity']==parity]
            for tag in ['baseline',*TAGS]:
                err=np.array([r[tag]-r['observed'] for r in sel])
                scores.append(dict(sample=name,parity=parity,model=tag,n=len(sel),
                                   MAE=abs(err).mean(),RMSE=np.sqrt(np.mean(err**2)),
                                   bias=err.mean()))
    sp.ch.table(HERE/'scores.csv',scores)
    thresholds=[]
    for old in read('test-24-alpha-thresholds/thresholds.csv'):
        m=int(old['m'])
        r=dict(m=m,name=old['isotope'],observed=float(old['observed']),baseline=float(old['base']))
        for tag in TAGS:
            slope=m*inv[2,2][tag]-inv[2*m,2*m][tag]
            r[tag+'_slope']=str(slope)
            r[tag]=r['baseline']+C*float(slope)
        assert abs(float(F(r['B_uniform_slope']))-float(old['interior']))<1e-9
        thresholds.append(r)
    sp.ch.table(HERE/'thresholds.csv',thresholds)
    be,carbon,oxygen=thresholds[:3]
    def ratios(t):
        return {k:F(t[k+'_slope'])/F(be[k+'_slope']) for k in TAGS}
    assert all(F(be[k+'_slope'])<0 for k in TAGS)
    report=dict(C_MeV=C, maxima=bounds, mass62=target)
    for name,point in [('carbon',carbon),('oxygen',oxygen)]:
        r=ratios(point)
        report[name]=dict(ratios={k:str(x) for k,x in r.items()},
                          ceiling=point['baseline']-be['baseline']*float(min(r.values())),
                          required_ratio=(point['baseline']-point['observed'])/
                                         (be['baseline']-be['observed']))
    assert all(F(x)<0 for row in target.values() for x in row['slopes'].values())
    assert min(ratios(oxygen).values())==F(14,5)
    high=max(F(bounds[t+'8']) for t in ('B','J'))
    report['any_assignment_Be_min']=be['baseline']-C*float(high)
    report['necessary_scale_for_Be']=be['baseline']/float(high)
    (HERE/'results.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    return scores,thresholds,report



def plot(scores, thresholds, report):
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.size':10,'pdf.fonttype':42,'font.family':'DejaVu Sans'})
    navy,green,red = '#17354c','#057061','#b34616'
    fig,axes=plt.subplots(1,2,figsize=(11,4.7),layout='constrained')
    ax=axes[0]
    x=np.linspace(-1.2,7,100)
    b,o=thresholds[0]['baseline'], thresholds[2]['baseline']
    ratios=[float(F(x)) for x in report['oxygen']['ratios'].values()]
    ax.fill_between(x,o+min(ratios)*(x-b),o+max(ratios)*(x-b),color=green,alpha=.23)
    ax.plot(x,o+min(ratios)*(x-b),color=green,label='Uniform contact')
    ax.plot(x,o+max(ratios)*(x-b),color=green,ls='--',label='Both local rules')
    ax.axvline(0,c=navy,lw=.8,alpha=.5)
    ax.scatter([thresholds[0]['observed']],[thresholds[2]['observed']],s=65,c=red,zorder=5)
    ax.text(.18,14.15,'AME2020',c=red,weight='bold')
    ax.scatter([0],[report['oxygen']['ceiling']],c=green)
    ax.text(.3,4,'5.899 MeV ceiling',color=green)
    ax.set(xlabel='Be-8 relative to two alphas (MeV)',ylabel='O-16 relative to four alphas (MeV)',
           xlim=(-1.2,b+.25),ylim=(0,26))
    ax.legend(frameon=False,loc='upper left')
    ax.set_title('A    Limits for any nonnegative mixture',loc='left',color=navy,weight='bold',fontsize=12)
    ax=axes[1]
    labels=['Baseline','Contact · uniform','Exchange · uniform','Contact · local','Exchange · local']
    direct=[r['MAE'] for r in scores if r['sample']=='binding' and r['parity']=='pooled']
    ax.barh(labels,direct,color=[navy,green,green,red,red],height=.52)
    for i,v in enumerate(direct):
        ax.text(v+.35,i,f'{v:.2f}',va='center',color=navy)
    ax.set(xlim=(0,22),xlabel='Total binding MAE over 472 nuclei (MeV)')
    ax.invert_yaxis()
    ax.set_title('B    Paper XI scale as a trial conversion',loc='left',color=navy,weight='bold',fontsize=12)
    for ax in axes:
        ax.spines[['top','right']].set_visible(False)
    for ext in ('png','pdf'):
        fig.savefig(HERE/('penalties.'+ext),dpi=165)
    plt.close(fig)


if __name__=='__main__':
    results=score(*inventory())
    if '--plot' in sys.argv:
        plot(*results)
