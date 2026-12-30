"""Independent exact audit of the two BBP pole constraints. No numerical fit."""
from itertools import combinations, permutations
from math import comb
import sympy as sp


x, s = sp.symbols("x s", real=True)
j = sp.I
rt = sp.sqrt(2)
near_quarter = j*rt*s
far_diagonal = (-1+j)*s


def polynomial():
    # Each of the conjugate pairs and the closure point must be a root.
    p = sp.expand((1-x)*(x*x+2*s*s)*(x*x+2*s*x+2*s*s))
    for t in (near_quarter, far_diagonal):
        assert sp.expand(t**8 - 16*s**8) == 0
        assert sp.expand(p.subs(x,t)) == sp.expand(p.subs(x,sp.conjugate(t))) == 0
    assert p.subs(x,1) == 0
    coeffs = [sp.factor(p.coeff(x,i)) for i in range(6)]
    claimed = [4*s**4,4*s**3*(1-s),4*s**2*(1-s),2*s*(1-2*s),1-2*s,-1]
    assert all(sp.expand(a-b)==0 for a,b in zip(coeffs,claimed))
    # Positive base L > 1 requires s > 1/sqrt(2).
    assert [sp.solveset(c,s,domain=sp.Interval.open(1/rt,sp.oo)) for c in coeffs] == [
        sp.EmptySet, sp.FiniteSet(1), sp.FiniteSet(1), sp.EmptySet, sp.EmptySet, sp.EmptySet]
    assert p.subs(s,1) == 4-2*x**3-x**4-x**5
    assert p.subs(s,2) == 64-32*x-16*x**2-12*x**3-3*x**4-x**5
    # A positive one-orbit bound for the six-slot counterexample.
    assert sp.integrate(p.subs(s,2)/16,(x,0,1))*sp.Rational(4096,4095) < 3
    print("PASS TIME silence and two cancelled pairs force a one-parameter polynomial")
    print("PASS a single additional missing child forces L=16. Six-slot control L=4096")


def supports():
    # Every allowed p is the degree-five kernel times q0 + q1*x + q2*x**2.
    p = sp.expand((1-x)*(x*x+2*s*s)*(x*x+2*s*x+2*s*s))
    A = sp.Matrix([[p.coeff(x,i-k) for k in range(3)] for i in range(8)])
    cubic = 4*s**3-4*s**2+2*s-1
    q = sp.Matrix([s*(1-2*s),(s-1)*(1-2*s),s-1])
    assert cubic.subs(s,sp.Rational(3,4)) < 0 < cubic.subs(s,1)
    assert sp.discriminant(sp.diff(cubic,s),s) < 0
    exceptional, kernels = [], set()
    for zeros in combinations(range(8),3):
        B = A[zeros,:]
        det = B.det()
        assert det != 0
        # Overcount the admissible interval slightly to use rational endpoints.
        for h,_ in sp.factor_list(det,s)[1]:
            if h == cubic:
                exceptional.append(zeros)
                minor = B[[0,2],[0,1]].det()
                assert sp.gcd(minor,cubic,s) == 1
            elif h != s-1:
                assert sp.count_roots(h,sp.Rational(7,10),sp.oo)==0
        Z = B.subs(s,1).nullspace()
        assert len(Z)<=1
        if Z:
            kernels.add(tuple(Z[0]))
    assert exceptional==[(1,4,6)]
    assert [sp.rem(t,cubic,s) for t in A*q] == [
        -s**2,0,-sp.Rational(1,2),s**2-s+sp.Rational(1,2),0,2*s-1,0,1-s]
    assert kernels == {(1,0,0),(0,1,0),(0,0,1),(-1,1,0),(-2,1,0),(0,-1,1),(0,-2,1)}
    for v in kernels:
        w = A.subs(s,1)*sp.Matrix(v)
        counts = sorted([sum(1 for z in w if z>0),sum(1 for z in w if z<0)])
        assert counts == ([1,3] if v.count(0)==2 else [2,3])
    print("PASS 56 minors, all signed supports through five taps, both admissible bases")


def cone():
    V = sp.Matrix([[fn(k*m*sp.pi/4) for m in range(8)]
                   for k in (2,3) for fn in (sp.cos,sp.sin)])
    y = sp.Matrix(sp.symbols('y1:8'))
    # Equality of two homogeneous linear systems on (source, y1,...,y7).
    m=sp.Symbol("m")
    eqs = [y[3]-m-y[1]-y[5],
           y[2]-rt*m-y[0]-(y[1]+y[5])/rt,
           y[4]-rt*m-y[6]-(y[1]+y[5])/rt,
           y[0]-y[6]+(y[5]-y[1])/rt]
    M = sp.Matrix(eqs).jacobian([m,*y])
    target = V * sp.diag(1,*([-1]*7))
    assert M.rank() == target.rank() == M.col_join(target).rank() == 4
    # The unique minimal positive angular support, with no clock-order assumption.
    minimal=[]
    for r in range(1,4):
        for taps in combinations(range(1,8),r):
            sub=V[:,taps]
            assert sub.rank()==r
            solutions=sp.linsolve((sub,V[:,0]))
            if solutions and all(z.is_positive for z in next(iter(solutions))):
                minimal.append((taps,next(iter(solutions))))
    assert minimal == [((3,4,5),(rt,1,rt))]
    print('PASS complete angular cone and minimal support',minimal)


def audit_clock():
    # Real signed barycentric equations at the far lattice point alone.
    answers={}
    for d in sorted(set(permutations([1,1,3,3]))):
        delays=[sum(d[:k]) for k in [1,2,3]]
        z=[sp.expand((-1+j)**k) for k in delays]
        A=sp.Matrix([[1,1,1],[q.as_real_imag()[0] for q in z],
                              [q.as_real_imag()[1] for q in z]])
        assert A.det()!=0
        a=A.inv()*sp.Matrix([4,4,0])
        if min(a)>0:
            answers[d]=tuple(a)
        # Independent quarter-turn test with integral sinks and free base.
        for weights in set(permutations([2,1,1])):
            trial=4-sum(w*near_quarter**k for w,k in zip(weights,delays))
            re,im=sp.expand(trial).as_real_imag()
            roots=sp.solveset(sp.gcd(re,im,s),s,domain=sp.Interval.open(1/rt,sp.oo))
            ok=d==(3,1,1,3) and weights==(2,1,1)
            assert roots==(sp.FiniteSet(1) if ok else sp.EmptySet)
    assert answers=={(3,1,1,3):(2,1,1)}
    print('PASS independent six-clock far-neighbor and 18 integer quarter-turn tests')


def paths():
    # Pascal support via the reflected odd-entry count, checked with geometry.
    eye=sp.eye(3)
    v={4:eye[:,0],2:eye[:,1],1:eye[:,2]}
    v.update({7-a:b for a,b in list(v.items())})
    signs={}
    for a in range(8):
        for b in range(8):
            hit=sum(comb(i,k)%2 for i in (a,7-a) for k in (b,7-b))
            signs[a,b]=-sum(v[a].cross(v[b])) if a in v and b in v else 0
            triplet=[2*((a>>i)&1)+((b>>i)&1) for i in (2,1,0)]
            flag=triplet+[triplet[0]^triplet[1]^triplet[2]]
            parity=(-1)**sum(i>j for i,j in combinations(flag,2)) if hit==1 else 0
            assert signs[a,b]==parity
    assert sum(v!=0 for v in signs.values())==24
    balanced={}
    for path in combinations(range(1,7),4):
        z=[signs[a,b] for a,b in zip(path,path[1:])]
        if z[0] and len(set(z))==1 and sum(a.bit_count()==1 for a in path)==2:
            p=sum(f*(x**(a-1)-x**(b-1)) for a,b,f in zip(path,path[1:],[4,2,1]))
            balanced[path]=z[0]
            assert (p==4-2*x**3-x**4-x**5)==(path==(1,4,5,6))
    assert balanced=={(1,2,3,6):1,(1,4,5,6):-1}
    print('PASS 24 signed edges and two directed monotone balanced chains',balanced)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    polynomial()
    supports()
    cone()
    audit_clock()
    paths()
