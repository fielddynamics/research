"""Run with python3 verify.py. All computations are exact."""
from itertools import product

import sympy as s

checks = []


def check(name, ok):
    if not ok:
        raise AssertionError('FAIL ' + name)
    checks.append(name)
    print('PASS', name)


T = s.Matrix([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]]) / 2
J = s.ones(4)/4
I = s.eye(4)
P = I-J
K = s.kronecker_product
U = K(I, s.ones(16,1)/4)
L = T.T*U.T
D1 = K(P,J,J)
D2 = K(I,P,J)
D3 = K(I,I,P)
S = I[:, [0,2,3,1]]
G = K(S,S,S)
Q = (s.eye(64)+G+G**2)/3
V = Q-s.ones(64)/64
N = s.ones(3)/3
check('column products', T.T*T == s.eye(3))
check('face projector', T*T.T == P)
check('lift', U.T*U == I)
check('reconstruction', L*L.T == s.eye(3))
check('depth one', L.T*L == D1)
check('kernel dimension', 64-L.to_DM().rank() == 61)
check('face contrasts', T*L == P*U.T)
check('energy split', L.T*L+(s.eye(64)-D1)**2 == s.eye(64))
check('turn order', G**3 == s.eye(64))
check('average projector', Q == Q.T == Q**2)
check('centred rank', V.to_DM().rank() == 21)
check('grades', [(V*d).to_DM().rank() for d in (D1,D2,D3)] == [1,4,16])
check('face equivariance', U.T*G == S*U.T)
check('axis projection', L*Q == N*L)
check('read rank', (L*V).to_DM().rank() == 1)
check('magnitude invariant', G.T*D1*G == D1)
check('loss', D1-Q*D1*Q == L.T*(s.eye(3)-N)*L)
r = L.T*s.Matrix([1,-1,0])
check('invisible drive', Q*r == s.zeros(64,1))
check('lost square', (L*r).dot(L*r) == 2)
x = s.symbols('x', nonnegative=True)
b = x/(1+x)
check('balance', s.cancel(b-(1-b)*x) == 0)
check('trace', s.cancel((V*(s.eye(64)-2*(1-b)*D2)).trace()-(13+21*x)/(1+x)) == 0)


def zero(expr):
    return s.simplify(expr) == 0


# Proof 42. Generate address data directly without the authors' projectors.

vertices = [s.Matrix(v) for v in [(1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1)]]
addresses = list(product(range(4), repeat=3))
def lift(u):
    return {i: vertices[i[0]].dot(u)/8 for i in addresses}

def read(R):
    return sum((vertices[i[0]]*R[i]/8 for i in addresses), s.zeros(3,1))

def turn(i, fix):
    cycle = [k for k in range(4) if k != fix]
    return tuple(k if k == fix else cycle[(cycle.index(k)+1)%3] for k in i)

def average(R, fix):
    out = {}
    for i in addresses:
        j = turn(i, fix)
        out[i] = (R[i]+R[j]+R[turn(j, fix)])/3
    return out

X,Y,Z = s.symbols('X Y Z', real=True)
u = s.Matrix([X,Y,Z])
check("normalized lift", read(lift(u)) == u)
v = s.Matrix([1,-1,0])
R = {i: 1+t for i,t in lift(v).items()}
check("positive invisible perturbation", min(R.values()) > 0 and sum(R.values()) == 64
      and set(average(R,0).values()) == {1} and read(R).dot(read(R)) == 2)
views = [read(average(lift(u), i)) for i in range(4)]
check("all four turn axes", all(w == t*t.dot(u)/3 for w,t in zip(views,vertices)))
check("four-view reconstruction", sum(views,s.zeros(3,1))*3/4 == u)
check("four-view energy", zero(3*sum(w.dot(w) for w in views)/4-u.dot(u)))
w = read(lift(s.Matrix([-Y,X,0])))
check("curl obstruction", s.diff(w[1],X)-s.diff(w[0],Y) == 2)


theta, radius = s.symbols('theta radius', real=True)
circle = s.Matrix([radius*s.cos(theta),radius*s.sin(theta),0])
tangent = circle.diff(theta)
field = w.subs(dict(zip([X,Y,Z],circle)))
check("nonzero period for positive radius", zero(s.integrate(field.dot(tangent),(theta,0,2*s.pi))-2*s.pi*radius**2))
# A positive control. Lift the gradient of a known potential.
phi = X*Y**2 + Z**3
grad = s.Matrix([phi.diff(z) for z in (X,Y,Z)])
check("compatible potential", read(lift(grad)) == grad)
print(len(checks), 'checks passed')
