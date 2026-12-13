"""Two uniform detuning pulses on the same 15 sites. Exact reduction and full graph check."""
from itertools import combinations
import numpy as np
from scipy.linalg import expm
import sympy as sp
from verify import S,F,edges,pairs,e,zero

sites=[zero]+F+S+[-v for v in S]
b=e[0]+sp.I*e[1]
A=sp.zeros(15,2)
for i,v in enumerate(sites[1:],1):
    A[i,int(i>6)]=v.dot(b)/(1 if i<=6 else 2)
H=sp.zeros(15)
D=sp.symbols("D", real=True)
h=sp.symbols("h", real=True)
# Shared centre bonds may be arbitrary within each family.
for j in range(1,15):
    H[0,j]=H[j,0]=1 if j<=6 else (2 if j<=10 else 3)
for i,j in combinations(range(1,15),2):
    if i<=6 and j<=6 and sites[i].dot(sites[j])==0:
        H[i,j]=H[j,i]=h
    elif i<=6<j and sites[i].dot(sites[j])==1:
        H[i,j]=H[j,i]=1
for i in range(1,7):
    H[i,i]=D

def cut(v,u):
    normal=e[2].cross(u)
    flux=0
    for i,j in combinations(range(15),2):
        a,b0=normal.dot(sites[i]),normal.dot(sites[j])
        if a*b0>=0 or H[i,j]==0:
            continue
        point=sites[i]+a/(a-b0)*(sites[j]-sites[i])
        if point.dot(u)>0:
            flux+=sp.sign(b0)*2*sp.im(sp.conjugate(v[j])*H[i,j]*v[i])
    return sp.expand(flux)

def run():
    assert sp.expand(A.H*A)==4*sp.eye(2)
    assert sp.simplify(H*A-A*sp.Matrix([[D,2],[2,0]]))==sp.zeros(15,2)
    X=sp.Matrix([[0,1],[1,0]])
    Z=sp.diag(1,-1)
    assert (X+Z)**2==(X-Z)**2==2*sp.eye(2)
    # Phases from the +/- traces cancel because the durations coincide.
    swap=-(X-Z)*(X+Z)/2
    assert swap==sp.Matrix([[0,1],[-1,0]])
    initial=A*sp.Matrix([1,1])
    final=A*sp.Matrix([1,-1])
    assert A*swap*sp.Matrix([1,1])==final
    bare=H.subs(D,0)
    for sign,state in [(1,initial),(-1,final)]:
        assert bare*state==2*sign*state
        for u in [sp.Matrix([2,1,0]),sp.Matrix([1,3,0]),sp.Matrix([-1,2,0])]:
            assert sp.simplify(cut(state,u)+2*sign+2*h)==0
        assert sp.expand((state.H*state)[0])==8
    print("Exact full winding flux: -2-2h to 2-2h (unnormalized), core contribution -2h")
    def mat(d):
        return np.array(H.subs({D:d,h:sp.Rational(1,2)}),float)
    start,end=[np.array(v,complex).ravel()/np.sqrt(8) for v in (initial,final)]
    tau=np.pi/(4*np.sqrt(2))
    def apply(v,d,frac=1.):
        return expm(-1j*mat(d)*tau*frac)@v
    centre=apply(start,4)
    after=apply(centre,-4)
    assert np.linalg.norm(after-end)<1e-13
    assert np.linalg.norm(abs(start)**2-abs(end)**2)<1e-13
    assert np.linalg.norm(centre[7:])<1e-13
    assert max(abs(apply(v,d,t)[0]) for v,d in ((start,4),(centre,-4)) for t in np.linspace(0,1,31))<1.e-12
    def current(z):
        return 2*np.imag(z[:,None]*mat(0).T*z.conj()[None,:])
    before,afterJ=current(start),current(after)
    for m in (before,afterJ):
        assert np.max(abs(m.sum(axis=1)))<1.e-13
    assert np.max(abs(before[1:7,1:7]-afterJ[1:7,1:7]))<1.e-13
    assert np.max(abs(before[7:,1:7]+afterJ[7:,1:7]))<1.e-13
    # Physical work at the three quench boundaries, in normalized graph units.
    work=sum(np.vdot(v,(mat(new)-mat(old))@v).real for v,old,new in
             ((start,0,4),(centre,4,-4),(after,-4,0)))
    assert abs(work+4)<1.e-12
    print("Full 15-site endpoint error",np.linalg.norm(after-end),"external work",work)
    print("Control: duration factor, target fidelity, minimum reversed signed read on old positive quartet")
    for frac in (0.,.8,.9,1.,1.1,1.2,2.):
        z=apply(apply(start,4,frac),-4,frac)
        J=current(z)
        margin=min(-sum(J[7+i,1+k] for k in edges[i,j]) for i,j in pairs
                   if sum(before[7+i,1+k] for k in edges[i,j])>1.e-8)
        print("%.2f %.9f %+.9f"%(frac,abs(np.vdot(end,z))**2,margin))
    # Same weak perturbation at both endpoints. These probes inject the
    # normalized equal sum on the two core vertices of each edge label.
    probes=np.zeros((15,12))
    for k,pair in enumerate(pairs):
        probes[1+np.array(edges[pair]),k]=1/np.sqrt(2)
    assert np.linalg.matrix_rank(probes)==6
    worst=0.
    for t in [.15,.75,2.]:
        U=expm(-1j*mat(0)*t)
        response=probes.T@U@probes
        assert np.ptp(abs(response.diagonal()))<1.e-13
        assert np.max(abs(response-response.T))<1.e-13
        for state in (start,end):
            for eta in (1.e-3,1.e-5):
                diff=U@(state[:,None]+eta*probes)-(U@state)[:,None]
                worst=max(worst,np.max(abs(probes.T@diff/eta-response)))
    assert worst<1.e-9
    print("Amplitude probe: maximum deviation from common response",worst)
    print("All pulse checks passed.")
if __name__=="__main__":
    run()
