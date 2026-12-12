#!/usr/bin/env python3
"""Check native Triforce angular readout and its linear resonance port."""

from itertools import product

import sympy as sp


PAIRS = tuple(product(range(4), repeat=2))
TETRAHEDRON = tuple(v for v in product((-1, 1), repeat=3) if v[0]*v[1]*v[2] == 1)
X, Y, Z = sp.symbols("x y z")
COORDINATES = (X, Y, Z)
R2 = X*X + Y*Y + Z*Z
HARMONICS = (
    (sp.Integer(1),),
    (X, Y, Z),
    (X*X - Y*Y, 3*Z*Z - R2, X*Y, Y*Z, Z*X),
    (
        X*(5*X*X - 3*R2), Y*(5*Y*Y - 3*R2), Z*(5*Z*Z - 3*R2),
        X*(Y*Y - Z*Z), Y*(Z*Z - X*X), Z*(X*X - Y*Y), X*Y*Z,
    ),
)


def tiles(corners):
    """Construct the actual four medial triangles on each tetrahedral face."""
    def midpoint(a, b):
        return tuple((x + y)//2 for x, y in zip(corners[a], corners[b]))

    triangles = []
    for i, j in PAIRS:
        face = [k for k in range(4) if k != j]
        if i == j:
            a, b, c = face
            points = (midpoint(a, b), midpoint(a, c), midpoint(b, c))
        else:
            points = (corners[i], *(midpoint(i, k) for k in face if k != i))
        triangles.append(frozenset(points))
    return triangles


def angular_samples(directions):
    return sp.Matrix([
        [polynomial.subs(dict(zip(COORDINATES, p))) for group in HARMONICS for polynomial in group]
        for p in directions
    ])


def angular_directions(triangles):
    directions = []
    for triangle in triangles:
        centroid = sum((sp.Matrix(vertex) for vertex in triangle), sp.zeros(3, 1))/3
        directions.append(centroid/centroid.norm())
    return directions


def tile_hopping(source, target):
    return sp.Matrix(
        len(source), len(target),
        lambda i, j: -sp.Integer(len(source[i] & target[j]) == 2),
    )


def main():
    for degree, group in enumerate(HARMONICS):
        for polynomial in group:
            assert sp.Poly(polynomial, COORDINATES).total_degree() == degree
            assert sp.expand(sum(sp.diff(polynomial, coordinate, 2) for coordinate in COORDINATES)) == 0

    triangles = tiles(TETRAHEDRON)
    opposite = tiles([tuple(-v for v in corner) for corner in TETRAHEDRON])
    points = angular_directions(triangles)
    for (i, j), point in zip(PAIRS, points):
        n_i, n_j = map(sp.Matrix, (TETRAHEDRON[i], TETRAHEDRON[j]))
        assert point == (-n_j/sp.sqrt(3) if i == j else (3*n_i - n_j)/6)

    samples = angular_samples(points)
    determinant = 8388608000*(414 + 239*sp.sqrt(3))/282429536481
    assert sp.simplify(samples.det(method="domain-ge") - determinant) == 0

    corners = [sp.Matrix(v)/sp.sqrt(3) for v in product((-1, 1), repeat=3)]
    axes = [sign*sp.eye(3)[:, j] for j in range(3) for sign in (-1, 1)]
    assert angular_samples(corners).rank() == 8
    assert angular_samples(corners + axes).rank() == 13

    # Stage IX uses shared tile edges. Separate the one-chamber block from cross edges.
    hamiltonian = tile_hopping(triangles, triangles)
    shortcut = tile_hopping(triangles, opposite)
    port = sp.zeros(16, 4)
    for j in range(4):
        port[5*j, j] = 1
    observable = sp.Matrix.hstack(*(hamiltonian**power*port for power in range(16)))
    dark = samples[:, [4, 5, 12, 13, 14]]
    assert dark.rank() == 5
    assert hamiltonian*dark == dark
    assert (port.T*dark).is_zero_matrix
    assert observable.rank() == 11
    assert (observable.T*dark).is_zero_matrix
    assert sum(abs(entry) for entry in shortcut) == 48
    assert shortcut*samples[:, 4:6] == -samples[:, 4:6]
    assert shortcut*samples[:, 12:15] == samples[:, 12:15]
    polynomial = hamiltonian.charpoly()
    lam = polynomial.gen
    expected = (lam - 1)**6*(lam + 1)**3*(lam + 3)*(lam**2 - 5)**3
    assert sp.expand(polynomial.as_expr() - expected) == 0

    swap = sp.Matrix(16, 16, lambda a, b: sp.Integer(PAIRS[a] == PAIRS[b][::-1]))
    assert swap*samples[:, 4:6] == samples[:, 4:6]
    assert swap*samples[:, 12:15] == -samples[:, 12:15]
    assert (swap - sp.eye(16)).rank() == 6
    assert (swap + sp.eye(16)).rank() == 10
    # One explicit distinction between reversing a face pair and angular inversion.
    reversed_x = (
        (-3 + 8*sp.sqrt(3)/15)*samples[:, 1]
        + (-8 + 4*sp.sqrt(3))*samples[:, 7]
        + (-6 + 12*sp.sqrt(3)/5)*samples[:, 9]
    )
    assert (swap*samples[:, 1] - reversed_x).applyfunc(sp.simplify).is_zero_matrix
    s = sp.symbols("s")
    assert sp.expand(1 + sp.trace(sp.eye(16) + s*swap)) == 17 + 4*s

    print("Angular sampling ranks: cube 8, cube plus octahedron 13, native tiles 16.")
    print("Native chamber characteristic polynomial:", sp.factor(polynomial.as_expr()))
    print("Linear Origin port: 11 accessible modes; five dark modes at local eigenvalue +1.")
    print("Stage IX cross edges: 48 direct hoppings; E sector -1, T1 sector +1 under inversion pairing.")
    print("The d doublet is swap-even; the dark f triplet is swap-odd.")
    print("All exact checks passed.")


if __name__ == "__main__":
    main()
