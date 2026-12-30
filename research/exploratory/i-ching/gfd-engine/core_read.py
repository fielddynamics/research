"""Exact octahedral geometry and six rational barycentric tests. See CORE_READ.md."""
from itertools import combinations, permutations
from math import prod
import sympy as sp
from reference.gfd64.model import T

LABELS = range(4)
CLOCKS = sorted(set(permutations((3, 3, 1, 1))))
x = sp.symbols('x')


def geometry():
    # Hadamard tetrahedral tips and the six core vertices.
    V = sp.Matrix(T.tolist())
    assert V * V.T == 4*sp.eye(4)-sp.ones(4)
    axes = sp.eye(3)
    for j in (1, 2, 3):
        k, l = set(LABELS)-{0, j}
        e = axes[j-1, :]
        assert V[0, :]+V[j, :] == 2*e
        assert V[k, :]+V[l, :] == -2*e
    clocks = {tuple(2+t*a for a in V.col(j)) for j in range(3) for t in (1,-1)}
    assert clocks == set(CLOCKS)
    # Midpoints of cube edges, in contrast to tetrahedron edges.
    tips = V.col_join(-V).tolist()
    centers = {tuple((a+b)//2 for a,b in zip(u,v)) for u,v in combinations(tips,2)
               if sum((a-b)**2 for a,b in zip(u,v)) == 4}
    assert len(centers) == 12
    plane = {a+sp.I*b for a,b,c in centers if not c}
    assert len(plane) == 4 and sp.expand(prod(x-z for z in plane)) == x**4+4
    assert all(sp.expand(z**8)==16 for z in plane)
    print('PASS 6 oriented axes, 12 adjacent octahedral centres, 4 coplanar poles')


def arrivals(clock):
    return tuple(sum(clock[:j]) for j in (1,2,3))


def far_solution(clock):
    points = [sp.expand((-1+sp.I)**d) for d in arrivals(clock)]
    matrix = sp.Matrix([[1,1,1], [sp.re(z) for z in points], [sp.im(z) for z in points]])
    assert matrix.det() != 0
    sinks = matrix.inv()*sp.Matrix([4,4,0])
    return tuple(sinks)


def polynomial(clock, sinks):
    return 4-sum(a*x**d for a,d in zip(sinks,arrivals(clock)))


def check():
    geometry()
    solutions=[]
    for clock in CLOCKS:
        sinks = far_solution(clock)
        p = polynomial(clock,sinks)
        assert p.subs(x,1)==0 and sp.rem(p,x*x+2*x+2,x)==0
        print(clock, 'sink weights', sinks)
        if min(sinks)>0:
            solutions.append((clock,sinks))
        else:
            assert sinks[1] < 0
    assert solutions == [((3,1,1,3),(2,1,1))]
    p = polynomial(*solutions[0])
    assert p == 4-2*x**3-x**4-x**5
    assert sp.expand(p.subs(x,1+sp.I))==16
    assert sp.rem(p,x*x+2,x)==0
    integrand = p/(1-x**8/16)
    ratio=(2-x*x)/(x*x-2*x+2)
    anti=sp.pi+4*sp.atan(x-1)+2*sp.log(ratio)
    assert sp.cancel(sp.diff(anti,x)-integrand)==0
    assert anti.subs(x,0)==0 and anti.subs(x,1)==sp.pi
    # S'(1)=0, so the curvature in theta=2 atan(x-1) is divided by four.
    assert sp.diff(integrand,x).subs(x,1)==-16
    assert sp.diff(integrand,x).subs(x,1)/4==-4
    print('PASS unique positive combination, base 16, BBP integral and curvatures')
    offsets = (3,3,4,5)
    time_empty = []
    for clock in CLOCKS:
        for h in (1,2,3):
            weights = tuple(1+int(i==h) for i in (1,2,3))
            delays = sorted(d for d,a in zip(arrivals(clock),weights) for _ in range(a))
            q = polynomial(clock,weights)
            assert -sp.diff(q,x).subs(x,1) == sum(delays)
            if clock[0]==3:
                assert all(d>=e for d,e in zip(delays,offsets))
                assert (sum(delays)==15) == (q==p)
                if not {(d+1)%8 for d in delays} & {0,7}:
                    time_empty.append((clock,h))
            assert (sp.rem(q,x*x+2,x)==0) == (q==p)
    assert time_empty==[((3,1,1,3),h) for h in (1,2,3)]
    # A negative initial axis allows equal endpoint curvature without BBP.
    alt = polynomial((1,3,1,3),(1,1,2))
    assert alt != p and sp.diff(alt,x).subs(x,1)==-15
    print('PASS 18 integer schedules, conditional arrival minimum and reversed-axis control')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    check()
