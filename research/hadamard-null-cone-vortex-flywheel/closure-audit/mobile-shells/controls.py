"""Small unrestricted graph, self-energy identity, and a radial self-field control."""
import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh,spsolve
from scipy.linalg import eigh_tridiagonal
import sympy as sp
from diamond import Ball,canonical,TET

def full(n):
    p=np.indices((2*n+1,)*3).reshape(3,-1).T-n
    odd=p[:,0]%2
    p=p[(np.sum(p*p,axis=1)<=n*n)&((p%2==odd[:,None]).all(axis=1))&(p.sum(axis=1)%4==3*odd)]
    keys={tuple(v):i for i,v in enumerate(p)}
    edges=[(i,keys[tuple(v+d)]) for i,v in enumerate(p)
           for d in TET*(1-2*(v[0]%2)) if tuple(v+d) in keys]
    i,j=zip(*edges)
    M=coo_matrix((-np.ones(len(i)),(i,j)),shape=(len(p),)*2).tocsr()
    M.setdiag(4)
    return p,M,keys[(0,0,0)]

def check_graph():
    n,h=18,.45
    p,M,origin=full(n)
    g=np.zeros(len(p))
    g[origin]=np.pi
    g=spsolve(M,g)
    a=Ball(n)
    ga=a.green()
    assert len(p)==a.m.sum()
    assert max(abs(g-ga[a.lookup(canonical(p,False)[0])]))<1.e-11
    H=M/(4*h*h)-diags(g/h)
    # Dense enough Krylov space to retain all three symmetry partners.
    rng=np.random.default_rng(725)
    e,v=eigsh(H,k=8,which="SA",ncv=72,v0=rng.standard_normal(len(p)),tol=1.e-13)

    for polar in (False,True):
        b=Ball(n,polar)
        px,sign=canonical(p,polar)
        take=sign!=0
        idx=b.lookup(px[take])
        assert np.array_equal(np.bincount(idx),b.m)
        scale=sign[take]/np.sqrt(b.m[idx])
        phi=ga[a.lookup(canonical(b.p,False)[0])]
        vals,vecs,_=b.solve(h,phi,1 if polar else 2)
        # Check the complete intertwining identity on each sector.
        U=coo_matrix((scale,(np.flatnonzero(take),idx)),shape=(len(p),len(b.p))).tocsr()
        assert abs(M@U-U@b.M).max()<1.e-12
        assert abs(U.T@U-diags(np.ones(len(b.p)))).max()<1.e-12
        mat=U@vecs
        assert np.linalg.norm(H@mat-mat*vals)<1.e-9
        if not polar:
            s=mat
            es=vals
        else:
            eps=np.sort([es[0],es[1],*([vals[0]]*3)])
            assert max(abs(e[:5]-eps))<1.e-9
            assert abs(s[:,0]@(g*mat[:,0]))<1.e-12
            assert abs(s[:,0]@(p[:,0]*h*mat[:,0]))>.01
            assert abs(s[:,0]@(g*s[:,1]))>.001
            print("Full ball",len(p),"first five",e[:5],"maximum spectral discrepancy",max(abs(e[:5]-eps)))
    # No potential and reverse sign are positive forms with grounded boundary.
    for test in [M/(4*h*h),M/(4*h*h)+diags(g/h)]:
        assert eigsh(test,k=1,which='SA',v0=rng.normal(size=len(p)),return_eigenvectors=False)[0]>0

def energy_identity():
    p,M,o=full(3)
    G=sp.Matrix(M.toarray().astype(int)).inv()
    prob=sp.Matrix([sp.Rational(i+1,len(p)*(len(p)+1)//2) for i in range(len(p))])
    eye=sp.eye(len(p))
    q=eye[:,o]-prob
    ave=(q.T*G*q)[0]/2
    pair=sum(prob[i]*(G[o,o]+G[i,i]-2*G[o,i])/2 for i in range(len(p)))
    self_terms=(G[o,o]+sum(prob[i]*G[i,i] for i in range(len(p))))/2
    assert pair-self_terms==-(G*prob)[o]
    assert ave-G[o,o]/2==-(G*prob)[o]+(prob.T*G*prob)[0]/2
    assert pair-ave==sum(prob[i]*G[i,i] for i in range(len(p)))/2-(prob.T*G*prob)[0]/2>0
    print("Exact point-source versus mean-density energy check passed on",len(p),"sites")

def radial(h,R,mean):
    # Independent continuum control in reduced atomic units. Conventional radial
    # Laplacian and Gauss law. Only this control uses explicit inverse radius.
    r=np.arange(1,round(R/h))*h
    V=np.zeros_like(r)
    for it in range(250):
        w,u=eigh_tridiagonal(1/h**2-1/r+V,np.full(len(r)-1,-.5/h**2),
                             select="i",select_range=(0,0))
        prob=u[:,0]**2
        pot=prob.cumsum()/r+(prob/r)[::-1].cumsum()[::-1]-prob/r
        if not mean or abs(V-pot).max()<1.e-10:
            return w[0],r@prob,r,prob
        V=.75*V+.25*pot
    raise AssertionError("Self-consistency failed")

if __name__=="__main__":
    energy_identity()
    check_graph()
    for h,R in [(.04,60),(.02,60),(.01,90)]:
        for mean in [False,True]:
            e,r,_,_=radial(h,R,mean)
            print("Radial control",h,R,"mean field",mean,"eigenvalue",e,"mean radius",r)
            assert (2<r<4 and -.12<e<0) if mean else abs(r-1.5)<.001
