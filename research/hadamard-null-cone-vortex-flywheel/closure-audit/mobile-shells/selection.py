"""Exact winding map and independent numerical first-order response on a full ball."""
import numpy as np
import sympy as sp
from scipy.sparse import diags
from scipy.sparse.linalg import eigsh,spsolve
from controls import full
from diamond import TET

def algebra():
    S=sp.Matrix(TET)
    w=(-1+sp.I*sp.sqrt(3))/2
    a=sp.Matrix([0,1,w,sp.conjugate(w)])
    outer=sp.Matrix(4,4,lambda i,j:0 if i==j else a[i]+3*a[j])
    assert sp.simplify(outer.T*sp.ones(4,1)-8*a)==sp.zeros(4,1)
    power=a.applyfunc(lambda x:sp.simplify(x*sp.conjugate(x)))/3
    assert S.T*power==-sp.ones(3,1)/3
    assert S.T*sp.ones(4,1)==sp.zeros(3,1)
    unit=sp.simplify(S.T*a/(2*sp.sqrt(3)))
    assert sp.simplify(unit.dot(unit))==0 and sp.simplify(unit.dot(sp.conjugate(unit)))==1
    axis=sp.simplify(-sp.I*sp.conjugate(unit).cross(unit))
    assert axis==sp.ones(3,1)/sp.sqrt(3)
    r=sp.symbols('r',positive=True)
    d=sp.integrate(r*sp.exp(-3*r/2),(r,0,sp.oo))/(3*sp.sqrt(2))
    print('Exact handedness axis',axis.T,'three-leg continuum slope',sp.simplify(d/sp.sqrt(3)),float(d/sp.sqrt(3)))

def full_response(n=18,h=.45):
    pts,M,o=full(n)
    index={tuple(v):j for j,v in enumerate(pts)}
    source=np.eye(1,len(pts),o).ravel()
    G=spsolve(M,source*np.pi/h)
    H=M/(4*h*h)-diags(G)
    e,v=eigsh(H,k=8,which="SA",ncv=72,tol=1.e-13,v0=np.random.default_rng(415).normal(size=len(pts)))
    s=v[:,0]*np.sign(v[o,0])
    assert np.ptp(e[2:5])<1.e-10
    # Align triplet by projecting coordinate times ground into it.
    P=v[:,2:5]
    basis=P@(P.T@(s[:,None]*pts))
    basis/=np.linalg.norm(basis,axis=0)
    assert np.linalg.norm(basis.T@basis-np.eye(3))<1.e-10
    drivers=np.zeros((len(pts),4))
    for i,d in enumerate(TET):
        drivers[index[tuple(d)],i]=1
    responses=spsolve(M,drivers*np.pi/h)
    amplitudes=basis.T@(s[:,None]*responses)
    coeff=amplitudes[0,0]
    assert abs(coeff)>1.e-5 and np.max(abs(amplitudes-coeff*TET.T))<1.e-10
    w=np.exp(2j*np.pi/3)
    a=np.array([0,1,w,w.conjugate()])/3
    intensity=amplitudes@abs(a)
    circ=amplitudes@a
    assert np.linalg.norm(amplitudes.mean(axis=1))<1.e-11
    assert np.linalg.norm(np.cross(intensity,TET[0]))<1.e-11
    assert abs(np.linalg.norm(circ)/np.linalg.norm(intensity)-2)<1.e-10
    assert abs(circ@circ)<1.e-12
    assert abs(v[:,1]@(s*(responses@a)))<1.e-11
    assert np.linalg.norm(-1j*np.cross(circ.conj(),circ)/(circ.conj()@circ)-TET[0]/np.sqrt(3))<1.e-10
    print("Full graph transition matrix per neighbour")
    print(amplitudes)
    print("All symmetry and phase checks passed")

if __name__=="__main__":
    algebra()
    full_response()
