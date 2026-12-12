"""Test 27. Fixed pair interactions, correlated labels and a rearrangement control."""
import json
import sys
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from pathlib import Path

import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'test-26-orbit-energies'))
import verify_energies as t


def check_states():
    graph,variants=t.sp.graphs()
    states=t.sp.frontier(64,graph,set(),True)
    parts=t.matchings(variants['interior'])
    # A canonical corner consists of 00*, 01*, 02*, 03*. Embed it all 24 ways.
    subsets=np.array([[1,*s] for s in product((0,1),repeat=3)],int)
    sizes=subsets.sum(axis=1)
    signs=np.array([(-1)**(4-int(m)) for m in sizes])
    # The third difference annihilates every quadratic on these subset indicators.
    assert not ((subsets.T*signs)@subsets).any()
    local=sorted(set(permutations([1,1,-1,-1])))
    labels=np.array(list(product(local,repeat=4)),int).reshape(-1,16)
    assert labels.shape==(1296,16)
    amp=(labels[:,None,:]*subsets.repeat(4,axis=1)).reshape(-1,16)
    masks={m:Counter() for m in range(1,5)}
    values={rule:np.zeros((len(labels),8),dtype=int) for rule in parts}
    for perm in permutations(range(4)):
        ix=[16*perm[i]+4*perm[j]+perm[k] for i,j,k in t.WORDS[:16]]
        for u,m in zip(subsets,sizes):
            w=sum(1<<i for i,bit in zip(ix,u.repeat(4)) if bit)
            masks[m][w]+=1
        for rule,matching in parts.items():
            D=np.array([[((a>>i)&1)-((b>>i)&1) for i in ix] for a,b in matching])
            raw=((amp@D.T)**2).sum(axis=1).reshape(len(labels),8)
            assert not (raw@signs).any()
            values[rule]+=raw
    for m,count in masks.items():
        assert set(count)==set(states[4*m,0,0][2]) and len(set(count.values()))==1
    # Condition on the first m quartets, averaging over permutations only.
    hist=[]
    ranges={}
    restricted=[]
    for rule,W in values.items():
        ranges[rule]=[]
        for m in range(1,5):
            sample=W[:,np.flatnonzero(sizes==m)[-1]]
            histo=Counter(map(int,sample))
            for x,n in sorted(histo.items()):
                hist.append(dict(rule=rule,m=m,response=str(F(x,72)),
                                 patterns=n//(6**(4-m))))
                assert n%(6**(4-m))==0
            ranges[rule].append((F(min(histo),72),F(max(histo),72)))
            expected=F((8 if rule=='B' else 7)*(m-1),9)
            assert F(int(sample.sum()),72*len(labels))==expected
        # Average over all subsets of size m and all 24 embeddings, retaining correlations.
        h=Counter(tuple(map(int,row)) for row in np.array(
            [W[:,sizes==m].sum(axis=1)*(3//sum(sizes==m)) for m in range(1,5)]).T)
        for q,n in sorted(h.items()):
            assert q[3]-3*q[2]+3*q[1]-q[0]==0
            restricted.append(dict(rule=rule,patterns=n,
                                   **{f'm{i+1}':str(F(x,216)) for i,x in enumerate(q)}))
    t.sp.ch.table(HERE/'orientation-ranges.csv',hist)
    t.sp.ch.table(HERE/'restricted.csv',restricted)
    return ranges


def masses(ranges):
    keys,z,n,names,obs,models,_=t.dom.fill.setup()
    ix=[keys.index((2*m,2*m)) for m in range(1,17)]
    base=models['previous'][ix]
    def fetch(file,col):
        d={(int(r['Z']),int(r['N'])):F(r[col])/1000 for r in t.read('data/'+file+'.csv')}
        return [d[keys[i]] for i in ix]
    excess=fetch('ame2020_mass_excess','mass_excess_keV')
    sigma=fetch('ame2020-sigma','sigma_keV')
    coeff=(-1,3,-3,1)
    windows=[]
    for i in range(13):
        experiment=-sum(c*x for c,x in zip(coeff,excess[i:i+4]))
        observed=float(experiment)
        assert abs(observed-np.dot(coeff,obs[ix[i:i+4]]))<1e-10
        baseline=float(np.dot(coeff,base[i:i+4]))
        marginal=[c*x for c,x in zip(coeff,sigma[i:i+4])]
        windows.append(dict(start=names[ix[i]],end=names[ix[i+3]],ame=observed,
                      baseline=baseline,required=observed-baseline,
                      sigma_ind=float(sum(s*s for s in marginal))**.5,
                      sigma_upper=float(sum(map(abs,marginal)))))
    t.sp.ch.table(HERE/'windows.csv',windows)
    first=windows[0]
    delta=first['required']
    # Relative binding against isolated alphas cancels any linear mass offset.
    exp=np.array([float((i+1)*excess[0]-e) for i,e in enumerate(excess[:4])])
    ref=base[:4]-np.arange(1,5)*base[0]
    assert abs(np.dot(coeff,exp-ref)-delta)<1e-10
    expected=ref[3]+3*(exp[2]-ref[2])-3*(exp[1]-ref[1])
    assert abs(exp[3]-expected-delta)<1e-10
    # Reorganized labels, free mixtures of orientation families at each m.
    # Infer a scale from Be alone solely to demonstrate non-identifiability.
    gamma=float(ref[1]-exp[1])/float(ranges['B'][1][1])
    rearranged=[]
    for m in (2,3,4):
        lo,hi=map(float,ranges['B'][m-1])
        need=float((ref[m-1]-exp[m-1])/gamma)
        w=(need-lo)/(hi-lo)
        assert -1e-10<=w<=1+1e-10
        rearranged.append(dict(m=m,required=need,minimum=lo,maximum=hi,
                                high_fraction=w))
    report=dict(first=first,measured_oxygen=float(exp[3]),
                conditional_oxygen=expected,threshold_error_floor=abs(delta)/7,
                total_error_floor=abs(delta)/8,checks_per_rule=1296*24,
                fitted_scale_for_counterexample=gamma,
                rearranged_counterexample=rearranged)
    (HERE/'results.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    return exp,ref,windows


def plot(exp,ref,windows):
    import matplotlib.pyplot as plt
    navy,teal,red='#17354c','#036c65','#ba4818'
    plt.rcParams.update({'pdf.fonttype':42,'font.family':'DejaVu Sans','font.size':10})
    fig,(ax,bx)=plt.subplots(1,2,figsize=(11,4.9),layout='constrained')
    y=exp-ref
    extension=3*(y[2]-y[1])
    x=np.linspace(0,3,90)
    ax.plot(x,y[1]*x+(y[2]-2*y[1])*x*(x-1)/2,color=teal,lw=2)
    ax.plot([3,3],[extension,y[3]],ls=':',color=red,lw=2)
    ax.scatter([3],[extension],s=68,c=teal,zorder=4)
    ax.scatter(range(4),y,s=68,c=navy,zorder=4)
    ax.text(2.96,extension+.54,f'{extension:.3f} implied',ha='right',color=teal,weight='bold')
    ax.text(2.93,(extension+y[3])/2,f'{extension-y[3]:.3f} MeV',ha='right',color=red,weight='bold')
    ax.text(2.99,y[3]-.85,f'{y[3]:.3f} required',ha='right',color=navy,weight='bold')
    ax.set(xticks=range(4),xticklabels=['He-4','Be-8','C-12','O-16'],ylim=(-11.4,1.1),
           xlim=(-.18,3.25),ylabel='Correction to relative binding (MeV)')
    ax.set_title('A    Hold the quartet states fixed',loc='left',color=navy,weight='bold',fontsize=12)
    ax.set_xlabel('Curve through He, Be and C · dots from AME2020 minus Test 02',fontsize=9)
    bx.axhline(0,c=navy,lw=.85)
    bx.bar(range(13),[w['required'] for w in windows],color=[red]+[teal]*12,width=.69)
    bx.set(xticks=range(13),xticklabels=[w['end'] for w in windows],ylim=(-8,8),
           ylabel='Third difference of the correction (MeV)')
    bx.tick_params(axis='x',rotation=62)
    bx.set_title('B    Sliding four-mass comparison',loc='left',color=navy,weight='bold',fontsize=12)
    bx.set_xlabel('Last nucleus in each window · only the first tests a single corner',fontsize=9)
    for panel in (ax,bx):
        panel.spines[['right','top']].set_visible(False)
    for ext in ('png','pdf'):
        fig.savefig(HERE/('curvature.'+ext),dpi=165)
    plt.close(fig)


if __name__=='__main__':
    data=masses(check_states())
    if '--plot' in sys.argv:
        plot(*data)
