"""Proof 41. Exact polygon clipping and independent matrix checks. Requires SymPy."""
from itertools import permutations
import sympy as s

checks = 0


def check(label, result):
    global checks
    if not result:
        raise AssertionError(label)
    checks += 1
    print(f"PASS {checks:02d}  {label}")


R, M, I = s.Rational, s.Matrix, s.eye


def clip(poly, f):
    """Intersect an ordered polygon with the affine half-plane f >= 0."""
    out = []
    for x, y in zip(poly, poly[1:]+poly[:1]):
        a, b = f(x), f(y)
        if a >= 0:
            out.append(x)
        if a*b < 0:
            out.append(x + a/(a-b)*(y-x))
    return out


def double_area(poly):
    return abs(sum(x[0]*y[1]-x[1]*y[0] for x, y in zip(poly, poly[1:]+poly[:1])))


def cut(poly, tile, side):
    # t coordinates on A, negated on B.
    if tile:
        return clip(poly, lambda t: side*t[tile-1]-1)
    for k in range(3):
        poly = clip(poly, lambda t: 1-side*t[k])
    return poly


face = [M([4 if i == j else -2 for j in range(3)]) for i in range(3)]
h = face
for k in range(3):
    h = clip(h, lambda t: 2-t[k])
unit = R(double_area(face), 4)
check("tile double area", unit == 9)
check("hexagon", len(h) == 6 and double_area(h) == 24)
G = M([[2, 1], [1, 4]])/18
W = s.zeros(4)
for i, j in permutations(range(3), 2):
    k = 3-i-j
    wedge = clip(clip(h, lambda t: t[i]-t[k]), lambda t: t[k]-t[j])
    g = M(2, 2, lambda a, b: double_area(cut(cut(wedge, a*(i+1), 1), b*(j+1), -1))/unit)
    check(f"sector {i},{j}", g == G)
    W += I(4)[[0, i+1], :].T*g*I(4)[[0, j+1], :]
direct = M(4, 4, lambda a, b: double_area(cut(cut(h, a, 1), b, -1))/unit)
check("all sixteen directly clipped joint areas", W == direct)
check("raw overlap", 9*W == M([[6,1,1,1],[1,0,2,2],[1,2,0,2],[1,2,2,0]]))
check("raw spectrum", (9*W).eigenvals() == {7:1, 3:1, -2:2})
tips = s.diag(*[double_area(cut(face, i, 1))/unit - sum(direct.row(i)) for i in range(4)])
check("independent uncovered fractions", 9*tips == s.diag(0,4,4,4))
F = W + tips
check("closed bond", F == F.T and F*s.ones(4,1) == s.ones(4,1) and min(F) >= 0)
check("closed spectrum", (9*F).eigenvals() == {9:1, 5:1, 2:2})
d = M([3,-1,-1,-1])
check("radial eigenvector", 9*F*d == 5*d)
order = ['pq','rq','rp','qp','qr','pr']
A, B = [M(6, 3, lambda i, j: int(order[i][k] == 'pqr'[j])) for k in (0, 1)]
D = A-B
check("sample obstruction", A.row_join(s.zeros(6,1)).rank() == 3 and W.rank() == 4)
check("difference Gram", D.T*D == 6*I(3)-2*s.ones(3))
check("circulation transfer", 9*D*F[1:,1:] == 2*D)
SA, SB = A*A.T-I(6), B*B.T-I(6)
U = SB*SA
J = I(6)[[3,4,5,0,1,2], :]
check("reflections", SA**2 == SB**2 == I(6) and SA == SA.T and SB == SB.T)
check("clock", U == I(6)[[2,5,4,1,0,3], :] and U**3 == I(6))
z = s.Symbol('z')
check("characteristic polynomial", U.charpoly(z).as_expr() == ((z**3-1)**2).expand())
check("exchange", J*U*J == U.T and J*D == -D)
check("global detector", all(2*D.T*(U**n).T*J*U**n*D == D.T*D for n in (1, 2)))
p, q, r = s.symbols('p q r', real=True)
L = I(6)[[1,0], :]
local = [L*U**j*D*M([p,q,r]) for j in range(3)]
check("symbolic local amplitudes", local == [M([r-q,p-q]), M([p-r,r-p]), M([q-p,q-r])])


def read(a, b):
    den = a*a+b*b
    return s.cancel((21*a*a+13*b*b)/den) if den != 0 else None


check("midpoint off the null", read(*local[1]) == 17)
check("complementary endpoints", s.cancel(read(*local[0])+read(*local[2])) == 34)
ys = [U**j*D*M([0,1,1]) for j in range(4)]
forward, reverse, dark = [13,17,21,13], [21,17,13,21], [17,None,17,17]
for k, expected in enumerate([reverse,forward,dark,dark,forward,reverse]):
    check(f"ordered B edge ({k},{k^1})", [read(y[k], y[k^1]) for y in ys] == expected)
check("reverse encounter", [read(* (L*U.T**j*ys[0])) for j in range(4)] == [13,21,17,13])
check("integrated signed power", sum(y[1]**2-y[0]**2 for y in ys[:3]) == 0)
print(f"{checks} exact checks passed")
