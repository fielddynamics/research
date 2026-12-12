"""Exact finite certificate for normalized free energies of neutral quartets."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'test-26-orbit-energies'))
import verify_energies as t

if not __debug__:
    raise RuntimeError("Use Python without -O")


def distributions():
    graph,edges=t.sp.graphs()
    matches=t.matchings(edges['interior'])
    local=sorted(set(permutations([1,1,-1,-1])))
    modes={'pooled':{},'averaged':{}}
    reference=t.read('test-27-quartet-curvature/orientation-ranges.csv')
    records=[]
    for m in (2,3,4):
        labels=np.array(list(product(local,repeat=m)),int).reshape(-1,4*m)
        energies=[]
        for perm in permutations(range(4)):
            ix=[16*perm[i]+4*perm[j]+perm[k] for i,j,k in t.WORDS[:4*m]]
            pair=[]
            for rule in ('B','J'):
                D=np.array([[((a>>i)&1)-((b>>i)&1) for i in ix] for a,b in matches[rule]])
                pair.append(((labels@D.T)**2).sum(axis=1))
            energies.append(np.stack(pair,axis=1))
        all_values=np.stack(energies)
        assert (all_values.sum(axis=0)%24==0).all()
        for mode,samples in [('pooled',all_values.reshape(-1,2)),
                             ('averaged',all_values.sum(axis=0)//24)]:
            counts=Counter(map(tuple,samples.tolist()))
            poly={e:F(k,len(samples)) for e,k in counts.items()}
            assert sum(poly.values())==1
            for j,rule in enumerate(('B','J')):
                assert sum(F(e[j],3)*p for e,p in poly.items())==F((8-j)*(m-1),9)
                if mode=='averaged':
                    hist={int(3*F(r['response'])):int(r['patterns']) for r in reference
                          if r['rule']==rule and int(r['m'])==m}
                    assert Counter(samples[:,j].tolist())==hist
            modes[mode][m]=poly
            for (i,j),prob in sorted(poly.items()):
                records.append(dict(mode=mode,m=m,three_B=i,three_J=j,probability=str(prob)))
    t.sp.ch.table(HERE/'states.csv',records)
    return modes


def multiply(A,B):
    out=Counter()
    for (i,j),p in A.items():
        for (k,l),q in B.items():
            out[i+k,j+l]+=p*q
    return out


def evaluate(P,x,y):
    return sum(c*x**i*y**j for (i,j),c in P.items())


def certificate(M,a,b):
    # P = Z_2^a Z_4^b - Z_3^(a+b). Clear rational coefficients and
    # substitute x=1/(1+u), y=1/(1+v), clearing both denominators.
    L={(0,0):1}
    R=L
    for m in [2]*a+[4]*b:
        L=multiply(L,M[m])
        R=multiply(R,M[3])
    P={e:L[e]-R[e] for e in sorted(set(L)|set(R)) if L[e]!=R[e]}
    denom=math.lcm(*(c.denominator for c in P.values()))
    dx=max(i for i,j in P)
    dy=max(j for i,j in P)
    A=np.zeros((dx+1,dy+1),dtype=object)
    for (i,j),c in P.items():
        A[i,j]=int(c*denom)
    def transform(n):
        return np.array([[math.comb(n-i,k) for i in range(n+1)]
                         for k in range(n+1)],dtype=object)
    U,V=transform(dx),transform(dy)
    H=U@A@V.T  # Python arbitrary-precision integers
    assert H[0,0]==0
    # Independent check of the full transform using binomial inversion.
    def inverse(n):
        return np.array([[(-1)**(k-n+i)*math.comb(k,n-i) if k>=n-i else 0
                          for k in range(n+1)] for i in range(n+1)],dtype=object)
    assert np.array_equal(inverse(dx)@H@inverse(dy).T,A)
    for u,v in [(1,0),(0,1),(1,2),(3,1)]:
        direct=evaluate(P,F(1,1+u),F(1,1+v))*denom*(1+u)**dx*(1+v)**dy
        assert direct==sum(c*u**i*v**j for (i,j),c in np.ndenumerate(H))
    return H,denom


def comparison():
    rows=t.read('test-24-alpha-thresholds/thresholds.csv')[:3]
    baseline=np.array([float(r['base']) for r in rows])
    def get(file,key):
        raw={(int(r['Z']),int(r['N'])):F(r[key])/1000 for r in t.read('data/'+file+'.csv')}
        return [raw[2*m,2*m] for m in range(1,5)]
    mass=get('ame2020_mass_excess','mass_excess_keV')
    sigma=get('ame2020-sigma','sigma_keV')
    exp=[m*mass[0]-mass[m-1] for m in (2,3,4)]
    np.testing.assert_allclose(list(map(float,exp)),[float(r['observed']) for r in rows],
                               rtol=0,atol=1e-9)
    return baseline,exp,sigma


def run():
    baseline,exp,sigma=comparison()
    summary={}
    tables=[]
    # Exploratory search. Report also failed positivity tests. A negative
    # transformed coefficient alone does not disprove the inequality.
    for mode,M in distributions().items():
        summary[mode]={}
        for a,b in [(1,1),(2,1),(3,1),(1,2),(3,2),(4,3)]:
            H,denom=certificate(M,a,b)
            key=f'{a},{b}'
            count=int((H<0).sum())
            coeff=(a,-a-b,b)
            # Difference between required reductions and admissible half-space.
            deficit=float(np.dot(coeff,baseline)-float(sum(c*x for c,x in zip(coeff,exp))))
            w=[sum(c*m for c,m in zip(coeff,(2,3,4))),*[-c for c in coeff]]
            upper=float(sum(abs(k)*s for k,s in zip(w,sigma)))
            summary[mode][key]=dict(degrees=[s-1 for s in H.shape],denominator=denom,
                    negative=count,positive=int((H>0).sum()),zero=int((H==0).sum()),
                    violation_MeV=deficit,sigma_max=upper,
                    threshold_error_floor=max(0,deficit)/(2*(a+b)) if not count else None)
            if (a,b)==(3,2):
                assert not count and deficit>upper
                # List every integer, including zero. Decimal strings preserve precision.
                for (i,j),c in np.ndenumerate(H):
                    tables.append(dict(mode=mode,u_power=i,v_power=j,coefficient=str(c)))
    reductions=baseline-np.array(list(map(float,exp)))
    summary['required_MeV']=reductions.tolist()
    summary['conditional_oxygen_lower']=float(baseline[2]-(5*reductions[1]-3*reductions[0])/2)
    t.sp.ch.table(HERE/'certificate.csv',tables)
    (HERE/'results.json').write_text(json.dumps(summary,indent=2)+'\n')
    for mode in ['averaged','pooled']:
        print(mode,summary[mode]['3,2'])
    print('Oxygen lower bound',summary['conditional_oxygen_lower'])


if __name__=='__main__':
    run()
