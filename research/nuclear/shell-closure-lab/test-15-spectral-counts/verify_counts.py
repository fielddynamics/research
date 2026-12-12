"""Test 15. Exact spectral arithmetic and independent occupation checks."""
from pathlib import Path
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'test-11-three-faces'))
import verify_faces as f

import sympy as sp
from itertools import combinations

X=sp.Symbol('x')
COUNTS=(13,17,21)


def graded():
    # Integer arithmetic with a common denominator 3*64.
    I=np.eye(64,dtype=int)
    powers=4**np.arange(3)
    digits=(np.arange(64)[:,None]//powers)%4
    R=I[((digits%3+1)*(digits>0))@powers]
    Q=I+R+R@R
    E=[np.kron(np.eye(64//k,dtype=int),np.full((k,k),64//k)) for k in (64,16,4,1)]
    D=[Q@(v-u) for u,v in zip(E,E[1:])]
    for i,A in enumerate(D):
        assert np.array_equal(A,A.T) and np.trace(A)==192*4**i
        for j,B in enumerate(D):
            assert np.array_equal(A@B,(i==j)*192*A)
    rows=[]
    for s in (-1,0,1):
        A=D[0]+s*D[1]+D[2]
        trace=np.trace(A)//192
        rank=np.trace(A@A)//192**2
        assert trace==17+4*s and rank==17+4*abs(s)
        rows.append(dict(s=s,trace=trace,rank=rank,positive=(rank+trace)//2,negative=(rank-trace)//2))
    return rows


def rotation(h):
    # Simultaneous label cycle fixing vertex 3. Infer the origin action
    # from the actual four columns coupling to the tiles.
    p=[1,2,0,3]
    perm=[16*s+4*p[j]+p[i] for s in range(2) for j in range(4) for i in range(4)]
    U=np.eye(32,dtype=int)[perm]
    A=h[:32,32:].astype(int)
    assert np.array_equal(A.T@A,8*np.eye(A.shape[1]))
    V=(A.T@U@A)//8
    R=np.zeros_like(h,dtype=int)
    R[:32,:32],R[32:,32:]=U,V
    H=np.rint(10*h).astype(int)
    assert np.array_equal(R@R@R,np.eye(len(h))) and np.array_equal(R@H,H@R)
    assert np.array_equal(R.T@R,np.eye(len(h)))
    fixed=np.trace(np.eye(len(h),dtype=int)+R+R@R)//3
    return dict(invariant=fixed,each_rotating=(len(h)-fixed)//2)


def polynomial(h):
    scaled=np.rint(40*h).astype(int)
    np.testing.assert_allclose(40*h,scaled,atol=1e-10,rtol=0)
    return (sp.Matrix(scaled)/40).charpoly(X).as_poly(X,domain=sp.QQ)


def exact(h):
    P=polynomial(h)
    factors=P.factor_list()[1]
    E=P.sqf_part()
    F=E.exquo(sp.Poly(X,X,domain=sp.QQ)) if E.eval(0)==0 else E
    def common(Y,T):
        return Y.gcd(sp.Poly(T,X,domain=sp.QQ)).degree()
    def squared(k):
        # Product of shifted polynomials at x +/- sqrt(k), via a quotient ring.
        A,B=sp.Integer(0),sp.Integer(0)
        for c in E.all_coeffs():
            A,B=sp.expand(X*A+k*B+c),sp.expand(A+X*B)
        return common(E,A*A-k*B*B)
    detail={}
    for k in COUNTS:
        detail[str(k)]=dict(multiplicity=sum(q.degree() for q,m in factors if m==k),
             magnitude=sum(int(E.eval(sign*k)==0) for sign in (-1,1)),
             gap=common(E,E.shift(k).as_expr()),squared_gap=squared(k))
    ratios={}
    for n,d in [(k,1) for k in COUNTS]+[(b,a) for a,b in combinations(COUNTS,2)]:
        ratios[f'{n}/{d}']=sum(common(F,F.as_expr().subs(X,s*sp.Rational(n,d)*X)) for s in (-1,1))
    return dict(factors=str(sp.factor(P.as_expr())),multiplicities=sorted(set(m for _,m in factors)),
                counts=detail,ratios=ratios)


def transitions():
    keys,z,n,_,obs,pred=f.masses({})
    rows=[]
    for sign,axis in [('n',n),('p',z)]:
        ix,w=f.fill.tests(keys)[sign+'_even']
        sample=(z[ix]!=n[ix]).all(axis=1)
        resid=(obs[ix]-pred['previous'][ix])@w
        for k in COUNTS:
            selected=sample&(axis[ix[:,0]]==2*k)
            # Compare the central gap with its two nearest neighbors at fixed spectator.
            bykey={keys[i]:r for i,r in zip(ix[sample,0],resid[sample])}
            dz,dn=(0,2) if sign=='n' else (2,0)
            delta=[]
            for i in ix[selected,0]:
                Z,N=keys[i]
                a,b=(Z-dz,N-dn),(Z+dz,N+dn)
                if a in bykey and b in bykey:
                    delta.append(bykey[Z,N]-(bykey[a]+bykey[b])/2)
            rows.append(dict(species=sign,count=k,pair_endpoint=int(k in f.fill.P),
                         shell_width=int(k in np.diff(f.fill.P)),sites=sum(selected),
                         triplets=len(delta),above_neighbors=sum(x>0 for x in delta),
                         mean_excess_MeV=np.mean(delta) if delta else np.nan))
    return rows


def run():
    report=dict(graded=graded(),stages={})
    for stage,h in f.cells().items():
        if stage not in ('VII','IX'):
            continue
        views={'cell':exact(h)}
        for kind in ['opposite','same','tile','ring_opposite','ring_tile']:
            F=f.basis(h,kind)
            views[kind]=exact(F.T@h@F)
        report['stages'][stage]=dict(rotation=rotation(h),views=views)
        print(stage,rotation(h))
        for name,v in views.items():
            print(name,[k for k,x in v['counts'].items() if any(x.values())],
                  [k for k,x in v['ratios'].items() if x])
    f.write(HERE/'transitions.csv',transitions())
    f.record(HERE,report)


if __name__=='__main__':
    run()
