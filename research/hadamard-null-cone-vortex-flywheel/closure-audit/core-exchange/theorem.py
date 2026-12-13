"""Exact fixed-H transfer and conditional directional read on the prior vortex graph."""
from pathlib import Path
import sys
import sympy as sp
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'core-port-selection'))
from pulse import H,D,h,sites,cut
from verify import S,F,edges,pairs,e,read,cp,cm

def basis(b):
    L=sp.zeros(15,3)
    for k,v in enumerate(sites[1:],1):
        if k<=6:
            L[k,0]=v.dot(b)
        else:
            L[k,1]=v.dot(b)/2
            L[k,2]=L[k,1]*(1 if k<=10 else -1)
    return L

def matrix(gA,gB,ea,eb):
    m=H.copy()
    for i in range(7,15):
        m[i,i]=ea if i<=10 else eb
        for k in range(1,7):
            if H[i,k]:
                m[i,k]=m[k,i]=gA if i<=10 else gB
    return m

def reduction():
    b=sp.Matrix(sp.symbols("bx by bz"))
    L=basis(b)
    gA,gB,ea,eb=sp.symbols("gA gB ea eb",real=True)
    m=matrix(gA,gB,ea,eb)
    m[0,0]=sp.Symbol("eps_O")
    for j in range(1,15):
        m[0,j]=m[j,0]=sp.Symbol('t'+('F' if j<=6 else 'A' if j<=10 else 'B'))
    avg,diff=(ea+eb)/2,(ea-eb)/2
    K=sp.Matrix([[D,gA+gB,gA-gB],[gA+gB,avg,diff],[gA-gB,diff,avg]])
    assert sp.expand(m*L-L*K)==sp.zeros(15,3)
    G,eps,delta=sp.symbols("g eps Delta",real=True,nonzero=True)
    Ks=K.subs({gA:G,gB:G,ea:eps,eb:eps,D:eps+delta-4*G**2/delta})
    v=sp.Matrix([delta/(2*G),1,0])
    assert sp.simplify(Ks*v-(eps+delta)*v)==sp.zeros(3,1)
    assert Ks*e[2]==eps*e[2]
    # Exact complete transfer condition for unequal couplings at equal corner energies.
    # Decompose an A-only input into parallel and perpendicular corner directions.
    x=sp.Matrix([gA,gB])
    R=sp.eye(2)-2*x*x.T/x.dot(x)
    assert sp.simplify(R.T*R)==sp.eye(2)
    assert sp.simplify(R[1,0]**2-4*gA**2*gB**2/(gA**2+gB**2)**2)==0
    print('Exact 15 x 3 reduction, detuned eigenstates and unequal-coupling control passed')

def inversion():
    # Treat the three polarizations independently. The resulting nine columns
    # allow unrelated core, A and B envelopes, each with zero scalar component.
    W=sp.Matrix.hstack(*(basis(axis) for axis in e))
    assert W.T*W==2*sp.eye(9)
    inv=sp.Matrix(15,15,lambda i,j: int(sites[i]==-sites[j]))
    parity=sp.diag(*([-1,-1,1]*3))
    assert inv*W==W*parity
    g,eps=sp.symbols("g eps",real=True)
    m=matrix(g,g,eps,eps).subs(D,eps)
    X=sp.Matrix([[0,1,0],[1,0,0],[0,0,0]])
    K=sp.diag(X,X,X)
    assert sp.expand((m-eps*sp.eye(15))*W-2*g*W*K)==sp.zeros(15,9)
    assert K**3==K and sp.eye(9)-2*K**2==parity
    print("Exact inversion on nine independent site patterns, for all equal matched energies and couplings")

def contrasts():
    ct,st=sp.symbols("ct st",real=True)
    z=ct-sp.I*st
    assert sp.simplify(((1+z)/2).subs({ct:0,st:1})-cm)==0
    assert sp.simplify(((1-z)/2).subs({ct:0,st:1})-cp)==0
    def exact(value):
        return sp.expand(value).subs(st**2,1-ct**2).expand()
    def zero(M):
        return all(exact(v)==0 for v in M)
    def J(i,j):
        return exact(2*sp.im(sp.conjugate(psi[j])*H[j,i]*psi[i]))
    for axis in range(3):
        for sign in (1,-1):
            b=e[(axis+1)%3]+sign*sp.I*e[(axis+2)%3]
            L=basis(b)
            assert sp.expand(L.H*L)==4*sp.eye(3)
            psi=L*sp.Matrix([z,z,1])
            assert exact((psi.H*psi)[0])==12
            for sub,goal in [(psi[1:7,:],4),(psi[7:11,:],4*(1+ct)),(psi[11:,:],4*(1-ct))]:
                assert exact((sub.H*sub)[0]-goal)==0
            C=read(b)
            T,T0,T1,R=(sp.zeros(4,12) for _ in range(4))
            for k,(i,j) in enumerate(pairs):
                l,r=[v+1 for v in edges[i,j]]
                ja=J(7+i,l)+J(7+i,r)
                jb=J(11+j,l)+J(11+j,r)
                assert exact(ja+jb-ct*C[i,j])==0
                assert exact(J(l,r)+2*h*sign*F[l-1].cross(F[r-1]).dot(e[axis]))==0
                Q=(psi[7+i]+psi[11+i]+psi[7+j]+psi[11+j])/2
                V=psi[l]+psi[r]
                T[i,k]=exact(sp.conjugate(Q)*(Q+sp.I*V)/2)
                if C[i,j]==2: T0[i,k]=1
                if C[i,j]==-2: T1[i,k]=1
                R[i,k]=1/sp.sqrt(3)
            assert zero(T-((1+z)*T0+(1-z)*T1)/2)
            assert zero(T*T.H-sp.eye(4))
            assert zero(T*R.T-sp.eye(4)/sp.sqrt(3))
            U=T0+T1
            # Average the rank-four projector at opposite phases.
            other=U-T
            assert zero(T.H*T+other.H*other-T0.T*T0-T1.T*T1)
            assert T0*T1.T==sp.zeros(4) and T0.col_join(T1).rank()==8
            if axis==2 and sign==1:
                for ray in [sp.Matrix([2,1,0]),sp.Matrix([1,3,0]),sp.Matrix([-1,2,0])]:
                    assert exact(cut(psi,ray)+2+2*h)==0
    print('Six signed axes: exact population, current, two-mode transfer and 4 x 12 projector identities passed')
    print('Three +z cuts retain the same flux throughout. Eight instantaneous dark dimensions, four common.')

def uniqueness():
    # Gauge-invariant quadratic forms in just Q and V. T0 and T1 endpoints
    # have a common phase fixed so the nonzero coefficient is 1.
    a,b,c,d=sp.symbols("a b c d")
    equations=[4*d, a-sp.I*b+sp.I*c+d-1, a+sp.I*b-sp.I*c+d]
    assert sp.solve(equations,[a,b,d],dict=True)==[{a:sp.Rational(1,2),b:c+sp.I/2,d:0}]
    x,y=sp.symbols("x y",real=True)
    # Let x+iy=b+c. Matching the row norm at pi/2 and pi/4 suffices.
    def error(theta):
        r=sp.cos(theta)/2-(x+sp.I*y)*sp.sin(theta)
        return sp.expand_complex(2*r*sp.conjugate(r)-sp.Rational(1,2)).expand()
    assert set(sp.solve([error(sp.pi/2),error(sp.pi/4)],[x,y]))=={
        (0,sp.Rational(-1,2)),(0,sp.Rational(1,2))}
    print("Quadratic read fixed up to conjugation by endpoint selection and constant row norm")

if __name__=="__main__":
    reduction()
    inversion()
    contrasts()
    uniqueness()
