"""Exact finite boundary moments and numerical residues, dimensionless units."""
from itertools import product
from fractions import Fraction
import sympy as sp
from pathlib import Path
import sys
import csv
import json
import numpy as np

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path[:0] = [str(LAB / "test-20-tetb-chamber"), str(LAB / "test-21-junction-strength")]
import verify_chamber as ch

from verify_weights import graphs

WORDS=list(product(range(4),repeat=3))
I=np.eye(64,dtype=int)


def rotation(cycle=(0,2,3,1)):
    R=I[[16*cycle[a]+4*cycle[b]+cycle[c] for a,b,c in WORDS]]
    return I+R+R@R  # three times Q


def incidence(edges):
    return np.array([I[a]-I[b] for a,b in sorted(edges)])


def moments(L,F,M):
    # Work in integers before normalizing the four columns.
    X=F.astype(object)
    moments=[]
    reach=[]
    for j in range(128):
        Y=F.T@X
        assert np.array_equal(Y,(Y[0,0]-Y[0,1])*np.eye(4,dtype=object)+Y[0,1])
        moments.append((Y[0,0]+3*Y[0,1],Y[0,0]-Y[0,1]))
        if j<64:
            reach.append(M@X)
        X=L@X
    A=np.hstack(reach)
    return moments,A


def rank(x):
    return int(sp.polys.matrices.DomainMatrix.from_Matrix(sp.Matrix(x.tolist())).rank())


def spectra(name,model,L,F):
    values,V=np.linalg.eigh(L)
    norm=(F[:,0]@F[:,0])
    X=V.T@F/np.sqrt(norm)
    rows=[]
    for ids in np.split(np.arange(64),np.where(np.diff(values)>1e-8)[0]+1):
        gram=X[ids].T@X[ids]
        common=gram.sum()/4
        contrast=(np.trace(gram)-common)/3
        np.testing.assert_allclose(gram,contrast*np.eye(4)+(common-contrast)/4,atol=1e-10)
        rows.append(dict(read=name,model=model,pole=round(float(values[ids].mean()),9)+0.,
                         multiplicity=len(ids),common=round(float(common),9)+0.,
                         contrast=round(float(contrast),9)+0.))
    np.testing.assert_allclose(sum(r['common']+3*r['contrast'] for r in rows),4,atol=1e-7)
    return rows


def run():
    graph,variant=graphs()
    inside=variant['interior']
    M=incidence(inside)
    MQ=M@rotation()
    assert rank(M)==12 and rank(MQ)==4
    reads=dict(face=np.array([[int(i not in word) for i in range(4)] for word in WORDS]),
               tip=I[:,::21])
    models={'exterior':graph-inside,'full':graph,'rewired_deletion':graph-variant['rewired']}
    matrices={name:T.T@T for name,links in models.items() for T in [incidence(links)]}
    assert np.array_equal(matrices['full']-matrices['exterior'],M.T@M)
    rows=[]
    result={}
    combined=[]
    for name,F in reads.items():
        X=F.copy()
        depth=0
        while not (M@X).any():
            X=matrices["exterior"]@X
            depth+=1
            assert depth<7
        assert np.array_equal((M@X).T@(M@X),8*np.eye(4,dtype=int)-2)
        combined.append(MQ@X)
        gram=F.T@F
        denom=int(gram[0,0])
        traces={}
        ranks={}
        for key,L in matrices.items():
            rows.extend(spectra(name,key,L,F))
            traces[key],A=moments(L,F,MQ)
            ranks[key]=rank(A)
        first={}
        for tag in ('exterior','rewired_deletion'):
            first[tag]={}
            for j,channel in enumerate(('common','contrast')):
                diff=[x[j]-y[j] for x,y in zip(traces['full'],traces[tag])]
                k=next((i for i,v in enumerate(diff) if v),None)
                first[tag][channel]=dict(order=k,change=str(Fraction(diff[k],denom)) if k is not None else '0')
        assert first['exterior']['contrast']['order']==2*depth+1
        result[name]=dict(first_access=depth,gram=gram.tolist(),normalization_squared=denom,
                          projected_ranks=ranks,first=first)
    assert rank(np.hstack(combined))==1
    assert all(item['projected_ranks']['full']==1 for item in result.values())
    result['joint_full_rank']=1
    ch.table(HERE/'poles.csv',rows)
    (HERE/'results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result)
    if '--plot' in sys.argv:
        import matplotlib.pyplot as plt
        fig,axes=plt.subplots(2,1,figsize=(10,5.5),layout='constrained',sharex=True)
        for ax,read in zip(axes,['face','tip']):
            for model,color,shift in [('exterior','#d96b15',-.012),('full','#037568',.012)]:
                group=[r for r in rows if r['read']==read and r['model']==model and r['contrast']>0]
                ax.vlines([r['pole']+shift for r in group],0,[r['contrast'] for r in group],
                          color=color,lw=2,label=model)
            ax.set(ylabel='Contrast residue',title='Face averages' if read=='face' else 'Four extreme cells')
            ax.legend(frameon=False)
        axes[-1].set_xlabel('Graph eigenvalue   /   stems offset by 0.012 to separate overlaps')
        for ext in ('png','pdf'):
            fig.savefig(HERE/('poles.'+ext),dpi=170)


if __name__=='__main__':
    run()
