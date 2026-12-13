"""Exact identities in Q(g) and rational checks against all Stage VII bonds."""
import sympy as sp
from echo import sv

g, w = sp.symbols("g w")
chi = sp.Rational(59, 308)


def exact(M):
    return sp.Matrix(M).applyfunc(lambda x: sp.Rational(str(float(x))))


A, C, G = map(exact, (sv.A, sv.C, sv.G))
H0, V = map(exact, (sv.H0, sv.V))
F = (A+g*C-w*sp.eye(3)).det().expand()


def spaces():
    pairs = [(i, j) for i in range(4) for j in range(4) if i != j]
    constraints = sp.Matrix([[int(pair[s] == i) for pair in pairs]
                             for s in range(2) for i in range(4)])
    Z = sp.Matrix.hstack(*constraints.nullspace())
    U = sp.zeros(33, 9)
    W = {e:sp.zeros(33, 5) for e in [1, -1]}
    for m, (i, j) in enumerate(pairs):
        for e in W:
            W[e][sv.outer[0, i, j], :] = Z[m, :]
            W[e][sv.outer[1, j, i], :] = -e*Z[m, :]
        for side in range(2):
            for r in range(3):
                t = sv.outer[side, i, j]
                U[t, 3*r] = int(sv.S[i, r])
                U[t, 3*r+1] = int(sv.S[j, r])
                U[sv.inner[side, i], 3*r+2] = int(sv.S[i, r])
    return U, W


def resonance(n, m):
    return sp.factor(F.subs(w, 1+g*sp.Rational(m, 2*n)))


def certificate(n, m):
    """Evaluate branch derivatives by implicit differentiation before substitution."""
    root = [r for r in sp.solve(resonance(n,m),g) if 0 < r < 2]
    assert len(root) == 1
    r = root[0]
    slope = -F.diff(g)/F.diff(w)
    curve = -(F.diff(g,2)+2*F.diff(g,w)*slope+F.diff(w,2)*slope**2)/F.diff(w)
    val = {g:r, w:1+r*sp.Rational(m,2*n)}
    def ev(x):
        return sp.radsimp(sp.simplify(x.subs(val)))
    h = ev(slope)/2
    u = sp.radsimp(chi*r/(2-r))
    N = sp.radsimp(u/h)
    critical = sp.radsimp(2/(N*ev(curve)*(2*chi/(chi+u)**2)))
    # Sylvester test on the two leading principal minors of G(omega I-A-gC).
    matrix = G*(w*sp.eye(3)-A-g*C)
    minors = [ev(matrix[:i,:i].det()) for i in (1,2)]
    assert all(t > 0 for t in minors) and ev(matrix.det()) == 0
    return dict(gain=r, h=h, norm=N, critical=critical,
                delta=sp.radsimp(N*r*(sp.Rational(m, 2*n)-2*h)))


if __name__ == '__main__':
    for n, m in [(1,0),(2,1),(3,2),(4,1)]:
        c = certificate(n,m)
        print(n,m,resonance(n,m))
        print({k:float(v) for k,v in c.items()})
