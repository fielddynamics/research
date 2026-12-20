"""Standalone exact SymPy audit. Run with Python 3 and assertions enabled."""
import sympy as s
from itertools import combinations, permutations
from pathlib import Path
from sympy import Matrix, eye, zeros, Rational as Q
if not __debug__:
    raise RuntimeError("Enable Python assertions")

def boundary():
    def projector(edges):
        P=zeros(6)
        for i,j in edges:
            u=eye(6)[:,i]+eye(6)[:,j]
            P+=u*u.T/2
        assert P*P==P==P.T
        return P
    A=2*projector([(0,5),(1,2),(3,4)])-eye(6)
    B=2*projector([(0,1),(2,3),(4,5)])-eye(6)
    U=B*A
    t=s.Symbol("t")
    assert A**2==B**2==U**3==eye(6)
    assert U.charpoly(t).as_expr()==s.expand((t**3-1)**2)
    print("Hexagon spectrum", U.eigenvals())
    p,q,r=s.symbols("p q r",real=True)
    y=Matrix([p-q,r-q,r-p,q-p,q-r,p-r])
    expected=[[13,17,21,13],[21,13,17,21],[17,None,17,17],
              [13,21,17,13],[21,17,13,21],[17,17,None,17]]
    for k in range(6):
        pairs=[((U**n*y)[(k+1)%6],(U**n*y)[k]) for n in range(4)]
        # Opposite entries at the balanced step and exchanged squares
        # at the other two steps. Ratios require nonzero denominators.
        mid=1 if k%2==0 else 2
        other=3-mid
        a,b=pairs[mid]
        assert s.expand(a+b)==0
        assert s.cancel(a*a/(a*a+b*b))==Q(1,2)
        assert all(s.expand(pairs[0][i]**2-pairs[other][1-i]**2)==0 for i in (0,1))
        seq=[]
        for u,w in pairs:
            u,w=Matrix([u,w]).subs({p:0,q:1,r:1})
            den=u*u+w*w
            seq.append(13+8*u*u/den if den else None)
        assert seq==expected[k]
        if None not in seq:
            assert sum(seq[:3])==51
        print("k",k,seq,"P0+P2",None if seq[2] is None else seq[0]+seq[2],
              "balanced step",mid,"unless",a,"= 0")
    J=eye(6)[:,[3,4,5,0,1,2]]
    for n,target in enumerate([13,19,19,13]):
        z=U**n*y
        assert s.expand(4*z.dot(J*z)+(17-target)*z.dot(z))==0
    print("Global opposite-vertex response 13 19 19 13")

def bond():
    G=Matrix([[2,1],[1,4]])/18
    W=zeros(4)
    for i,j in permutations([1,2,3],2):
        W+=eye(4)[[0,i],:].T*G*eye(4)[[0,j],:]
    assert 9*W==Matrix([[6,1,1,1],[1,0,2,2],[1,2,0,2],[1,2,2,0]])
    F=W+s.diag(0,4,4,4)/9
    assert 9*F==Matrix([[6,1,1,1],[1,4,2,2],[1,2,4,2],[1,2,2,4]])
    gc=s.log(Q(9,5))/4
    gl=s.log(Q(3645,16))/12
    assert gc.is_positive and gl.is_positive
    mix=zeros(4)
    gen=zeros(4)
    for i,j in combinations(range(4),2):
        swap=eye(4)
        swap.row_swap(i,j)
        mix+=swap*Q(1 if i==0 else 2,9)
        gen+=(gc if i==0 else gl)*(swap-eye(4))
    assert mix==F
    d=Matrix([3,-1,-1,-1])
    P=s.ones(4)/4
    D=d*d.T/12
    L=eye(4)-P-D
    # Exact exponential by the complete orthogonal spectral resolution.
    exp_gen=zeros(4)
    for R,rate,gain in [(P,0,1),(D,4*gc,Q(5,9)),(L,gc+3*gl,Q(2,9))]:
        assert R*R==R==R.T and (gen*R+rate*R).applyfunc(s.expand)==zeros(4)
        assert s.simplify(s.exp(-rate)-gain)==0
        exp_gen+=gain*R
    assert exp_gen==F
    print("Sector assembly, swap mixture and exp(Q) exact. Rates",gc.evalf(12),gl.evalf(12))
    return F

def floquet(F):
    from itertools import product
    I=eye(4)
    J=s.ones(4)/4
    def mul(a,b):
        return 0 if a*b==0 else 1+(a+b-2)%3
    def L(x):
        a,b,c=x
        return mul(2,c),a^c,b^c
    X=list(product(range(4),repeat=3))
    v=(1,0,0)
    V=[]
    for _ in range(21):
        V.append(v)
        v=L(v)
    def wave(x,v):
        a,b,c=[mul(p,q) for p,q in zip(x,v)]
        return 3 if a^b^c==0 else -1
    U=s.Matrix([[wave(x,v) for v in V] for x in X])
    assert U.T*U==192*s.eye(21)
    def restrict(M):
        A=U.T*M*U/192
        assert M*U==U*A
        return A
    kron=s.kronecker_product
    Id=s.eye(21)
    Ds=[restrict(kron(*([I]*j+[I-J]+[J]*(2-j)))) for j in range(3)]
    M=restrict(kron(F,F,F))
    S=Id-2*Ds[1]
    C=Id[:,list(range(1,21))+[0]]
    T=C*S*M
    v=s.Matrix([1 if i in (7,14) else -1 if i in (9,15,18) else 0 for i in range(21)])
    B=s.Matrix.hstack(*[C**j*v for j in range(21)])
    assert C**21==Id and (C*S)**21==Id
    assert [i for i in range(21) if Ds[1][i,i]]==[1,4,14,16]
    assert B.det()==-2**19
    inv=B.inv()
    assert inv*B==B*inv==Id and inv*C==C*inv
    assert inv.T*B.T==Id
    u=inv[0,:]
    den=s.ilcm(*[a.q for a in u])
    assert den==8
    assert list(u*den)==[-1,0,0,1,0,-1,1,1,0,-2,-1,0,1,-1,1,-2,0,-1,-2,-1,-1]
    print("det(B)",B.det(),"dual numerator",list(u*den),"denominator",den)
    t=s.Symbol('t')
    step=T.charpoly(t).as_poly()
    cycle=(T**21).charpoly(t).as_poly()
    assert step.is_sqf and cycle.is_sqf
    z=s.Symbol('z')
    assert cycle.as_expr()==s.resultant(step.as_expr().subs(t,z),t-z**21,z)
    path=Path(__file__).with_name("polynomials.txt")
    path.write_text("det(tI-T)\n"+str(step.as_expr())+"\ndet(tI-T^21)\n"+str(cycle.as_expr())+"\n")
    roots=sorted(s.nroots(step,n=36,maxsteps=300),key=abs,reverse=True)
    print("Both characteristic polynomials square-free, resultant verified")
    print("Leading pair",roots[:2],"modulus",abs(roots[0]).evalf(12))
    print("21-step spectral radius estimate",(abs(roots[0])**21).evalf(12))
    print("One-step polynomial",step.as_expr())

if __name__=="__main__":
    boundary()
    floquet(bond())
    print("All checks passed")
