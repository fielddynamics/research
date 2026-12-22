"""Check Proof 49, Theorem II with exact SymPy arithmetic. Run with python verify_affine_eye.py."""
from itertools import product

import sympy as sp


def check_sections():
    """Build the outer tiles from the tip and two signed unit vectors."""
    for signs in product((-1, 1), repeat=3):
        s = sp.Matrix(signs)
        axes = [signs[k] * sp.eye(3).col(k) for k in range(3)]
        centres = [(s + axes[k] + axes[(k+1) % 3]) / 3 for k in range(3)]
        a, b, c = centres
        assert all(s.dot(r) == sp.Rational(5, 3) for r in centres)
        assert (a + b + c) / 3 == 5*s/9
        assert (b-a).cross(c-a) == sp.prod(signs)*s/9
    print("PASS centroid plane, area, orientation and equal-current eye at all eight tips")


def check_affine():
    # General oriented triangle after translating vertex 1 and rotating edge 12
    # onto +x. The rows of M are the gradients of the two quadratures.
    l, h = sp.symbols("l h", positive=True)
    b, x, y, u, t = sp.symbols("b x y u t", real=True)
    M = sp.Matrix(2, 2, sp.symbols("m:4", real=True))
    offset = sp.Matrix(sp.symbols("a:2", real=True))
    vertices = [sp.Matrix(p) for p in [(0, 0), (l, 0), (b, h)]]
    values = [M*p + offset for p in vertices]

    def det(a, b):
        return a[0]*b[1] - a[1]*b[0]

    def amplitude(v):
        return v[0] + sp.I*v[1]

    currents = []
    for j, k in [(0, 1), (1, 2), (2, 0)]:
        v, w = values[j], values[k]
        J = 2*sp.im(sp.conjugate(amplitude(w)) * (-t) * amplitude(v))
        currents.append(J)
        assert sp.expand(J - 2*t*det(v, w)) == 0
        path = M*((1-u)*vertices[j] + u*vertices[k]) + offset
        assert sp.expand(2*t*det(path, path.diff(u)) - J) == 0
    S = sum(currents)
    assert sp.expand(S - 2*t*l*h*M.det()) == 0
    # Clear S in the eye and rotation identities. The strict signs imply S != 0.
    weighted = sum((currents[(k+1) % 3]*v for k, v in enumerate(vertices)), sp.zeros(2, 1))
    assert (M*weighted + S*offset).expand() == sp.zeros(2, 1)
    point = sp.Matrix([x, y])
    field = M*point + offset
    j = sp.Matrix([det(field, field.diff(q)) for q in (x, y)])
    quarter_turn = sp.Matrix([[0, -1], [1, 0]])
    assert (2*t*l*h*j - quarter_turn*(S*point - weighted)).expand() == sp.zeros(2, 1)
    print("PASS hopping sign, three line integrals, determinant, eye and planar current")


def check_signs():
    # Cycle reversal fixes the eye. A nonzero sum alone can put it outside.
    for currents, inside in [((2, 3, 4), True), ((-2, -3, -4), True),
                             ((1, 2, -1), False), ((1, 2, 0), False)]:
        a, b, c = currents
        weights = [sp.Rational(j, a+b+c) for j in (b, c, a)]
        assert sum(weights) == 1
        assert all(w > 0 for w in weights) == inside
    print("PASS both senses, mixed signs and zero-bond boundary case")


if __name__ == "__main__":
    check_sections()
    check_affine()
    check_signs()
