#!/usr/bin/env python3
"""Exact and independent array checks for the orbital-to-connection lift."""

from itertools import combinations, permutations, product

import numpy as np
import sympy as sp


LABELS = tuple(range(4))
PAIRS = tuple(product(LABELS, repeat=2))
TILES = tuple(product(LABELS, repeat=3))
SLOTS = tuple(
    [(1, i, a, b) for i in LABELS for a in LABELS for b in LABELS if a <= b]
    + [(-1, i, a, b) for i in LABELS for a, b in combinations(LABELS, 2)]
)
VERTICES = tuple(v for v in product((-1, 1), repeat=3) if v[0]*v[1]*v[2] == 1)


def sign(sequence):
    inversions = sum(x > y for i, x in enumerate(sequence) for y in sequence[i + 1:])
    return (-1)**inversions


def slot(sign_of_slot, i, a, b):
    factor = -1 if sign_of_slot == -1 and a > b else 1
    return (sign_of_slot, i, min(a, b), max(a, b)), factor


def destination(i, j, k):
    """The signed slot dictionary of Proof 23, in orthonormal bases."""
    if j == k:
        return slot(1, i, j, j)
    if j == i:
        return slot(-1, i, i, k)
    if k == i:
        a, b = (v for v in LABELS if v not in (i, j))
        if sign((i, j, a, b)) < 0:
            a, b = b, a
        return slot(-1, i, a, b)
    unused = next(v for v in LABELS if v not in (i, j, k))
    return slot(1, i, i, unused) if sign((i, j, k, unused)) > 0 else slot(1, i, j, k)


def dictionary():
    entries = {}
    for col, tile in enumerate(TILES):
        target, factor = destination(*tile)
        entries[SLOTS.index(target), col] = factor
    return sp.SparseMatrix(64, 64, entries)


def refine(diagonal, lateral):
    """Parent-local A4-equivariant lift, with arbitrary complex weights."""
    def amplitude(i, j, k):
        if i == j:
            return diagonal[0 if k == i else 1]
        if k == i:
            return lateral[0]
        if k == j:
            return lateral[1]
        unused = next(v for v in LABELS if v not in (i, j, k))
        return lateral[2 if sign((i, j, k, unused)) > 0 else 3]

    return sp.SparseMatrix(64, 16, {
        (row, PAIRS.index((i, j))): amplitude(i, j, k)
        for row, (i, j, k) in enumerate(TILES)
    })


def permutation_matrix(labels, permute):
    entries = {}
    for col, label in enumerate(labels):
        target, factor = permute(label)
        entries[labels.index(target), col] = factor
    return sp.SparseMatrix(len(labels), len(labels), entries)


def currents():
    """Evaluate the d doublet and f triplet on the native first-level tiles."""
    values = []
    for i, j in PAIRS:
        n, m = map(sp.Matrix, (VERTICES[i], VERTICES[j]))
        x, y, z = -n/sp.sqrt(3) if i == j else (3*m - n)/6
        values.append([x*x - y*y, 3*z*z - 1, x*(y*y - z*z), y*(z*z - x*x), z*(x*x - y*y)])
    return sp.Matrix(values)


def extractors():
    """Euclidean label trace and exterior product, acting on the torsion slots."""
    contraction = sp.zeros(4, 64)
    exterior = sp.zeros(4, 64)
    for column, (sector, i, a, b) in enumerate(SLOTS):
        if sector == 1:
            continue
        if i == a:
            contraction[b, column] = 1
        elif i == b:
            contraction[a, column] = -1
        else:
            missing = next(v for v in LABELS if v not in (i, a, b))
            exterior[missing, column] = sign((i, a, b))
    return contraction, exterior


def bucket(label):
    sector, i, a, b = label
    if sector == -1:
        return "torsion incident" if i in (a, b) else "torsion nonincident"
    if a == b:
        return "symmetric diagonal"
    return "symmetric mixed incident" if i in (a, b) else "symmetric mixed nonincident"


def numeric_tensor_checks(check, map_uniform, modes, torsion_projector):
    """Build full tensors and independently extract transpose, trace and wedge."""
    rng = np.random.default_rng(301)
    samples = rng.normal(size=(512, 16)) + 1j*rng.normal(size=(512, 16))
    samples /= np.linalg.norm(samples, axis=1, keepdims=True)
    samples = np.concatenate((np.eye(16, dtype=complex), samples))
    coefficients = samples@np.array(map_uniform, dtype=float).T
    tensor = np.zeros((len(samples), 4, 4, 4), dtype=complex)
    for c, (sector, i, a, b) in enumerate(SLOTS):
        if a == b:
            tensor[:, i, a, b] += coefficients[:, c]
        else:
            tensor[:, i, a, b] += coefficients[:, c]/np.sqrt(2)
            tensor[:, i, b, a] += sector*coefficients[:, c]/np.sqrt(2)
    torsion = (tensor - tensor.swapaxes(2, 3))/2
    alternating = sum(
        sign(p)*torsion.transpose(0, *(v + 1 for v in p))
        for p in permutations(range(3))
    )/6
    def norm(value):
        return np.sum(abs(value)**2, axis=tuple(range(1, value.ndim)))

    labels = samples.reshape(-1, 4, 4)
    diagonal = np.diagonal(labels, axis1=1, axis2=2)
    trace = np.einsum("siij->sj", torsion)
    def close(a, b):
        return np.allclose(a, b, rtol=1e-12, atol=2e-14)

    check("528 basis and complex probes preserve their full tensor norm", close(norm(tensor), 1))
    check("independent lower-index antisymmetrization matches torsion norm",
          close(norm(torsion), 1/4 + norm(diagonal)/2))
    check("independent tensor trace gives the trace-sector norm",
          close(2*norm(trace)/3, norm(diagonal.sum(axis=1, keepdims=True) - diagonal)/12))
    check("independent full antisymmetrization gives the axial-sector norm",
          close(norm(alternating), norm(labels.sum(axis=1) - diagonal)/12))
    check("independent lifted mode Gram agrees with the predicted torsion Gram",
          close(np.asarray((map_uniform*modes).T*torsion_projector*(map_uniform*modes), float),
                np.asarray(modes.T*modes/4, float)))


def main():
    checks = 0

    def check(name, condition):
        nonlocal checks
        if not condition:
            raise SystemExit(f"FAIL {name}")
        checks += 1
        print(f"PASS {name}")

    phi = dictionary()
    diagonal = sp.diag(*(int(i == j) for i, j in PAIRS))
    pointing = sp.diag(*((-1)**(int(i == j) + int(i == k)) for i, j, k in TILES))
    torsion = sp.diag(*(int(sector < 0) for sector, *_ in SLOTS))
    reversal = permutation_matrix(PAIRS, lambda pair: (pair[::-1], 1))
    check("dictionary is a bijective signed permutation", phi.T*phi == sp.eye(64))
    check("dictionary intertwines pointing and the lower-index swap",
          phi*pointing == (sp.eye(64) - 2*torsion)*phi)
    even_actions = []
    odd_actions = []
    for perm in permutations(LABELS):
        fine = permutation_matrix(TILES, lambda labels: (tuple(perm[i] for i in labels), 1))
        coarse = permutation_matrix(PAIRS, lambda labels: (tuple(perm[i] for i in labels), 1))
        target = permutation_matrix(SLOTS, lambda label: slot(label[0], *(perm[i] for i in label[1:])))
        (even_actions if sign(perm) == 1 else odd_actions).append((fine, coarse, target))
    check("all twelve proper rotations intertwine the signed slot dictionary",
          all(phi*fine == target*phi for fine, _, target in even_actions))
    check("all twelve odd permutations expose the untwisted graded obstruction",
          all(phi*fine != target*phi for fine, _, target in odd_actions))

    half = sp.Rational(1, 2)
    uniform = refine((half, half), (half,)*4)
    mapped = phi*uniform
    check("equal-weight refinement is isometric", uniform.T*uniform == sp.eye(16))
    check("refinement commutes with simultaneous relabeling of all 24 permutations",
          all(fine*uniform == uniform*coarse for fine, coarse, _ in even_actions + odd_actions))
    check("all diagonal and off-diagonal inputs have the derived pointing compression",
          uniform.T*pointing*uniform == sp.eye(16)/2 - diagonal)
    check("torsion norm form has eigenvalues 3/4 and 1/4 on the two coarse supports",
          mapped.T*torsion*mapped == sp.eye(16)/4 + diagonal/2)
    support = [PAIRS.index((0, 1)), PAIRS.index((1, 0))]
    check("fine pointing preserves each parent fiber while coarse swap exchanges two fibers",
          (pointing*uniform[:, support[0]]).dot(uniform[:, support[1]]) == 0
          and uniform[:, support[0]] != uniform[:, support[1]]
          and reversal[:, support[0]] == sp.eye(16)[:, support[1]])

    modes = currents()
    d_matching = [(sp.Rational(-1, 3), sp.Rational(1, 3)),
                  (sp.Rational(1, 3), sp.Rational(1, 3)),
                  (0, sp.Rational(-2, 3))]
    expected_d = sp.Matrix([
        (0, 0) if i == j else d_matching[next(
            axis for axis in range(3) if VERTICES[i][axis] == VERTICES[j][axis]
        )] for i, j in PAIRS
    ])
    expected_f = sp.Matrix.vstack(*(
        -sp.Matrix(VERTICES[i]).cross(sp.Matrix(VERTICES[j])).T/9 for i, j in PAIRS
    ))
    check("native d samples reduce to the three matching values", modes[:, :2] == expected_d)
    check("native f samples are the oriented corner cross products", modes[:, 2:] == expected_f)
    off_diagonal = sp.eye(16) - diagonal
    row_balance = sp.Matrix(4, 16, lambda row, col: int(row == PAIRS[col][0]))
    col_balance = sp.Matrix(4, 16, lambda row, col: int(row == PAIRS[col][1]))
    check("all five evaluated angular modes are independent", modes.rank() == 5)
    check("both orbital sectors vanish on the four diagonal parents", (diagonal*modes).is_zero_matrix)
    check("d doublet is swap-even and f triplet swap-odd",
          reversal*modes == modes*sp.diag(1, 1, -1, -1, -1))
    check("the five modes span the space with both row and column balance",
          (row_balance*modes).is_zero_matrix and (col_balance*modes).is_zero_matrix
          and (row_balance.col_join(col_balance)*off_diagonal).rank() == 7)
    for name in ("symmetric diagonal", "symmetric mixed incident",
                 "symmetric mixed nonincident", "torsion nonincident"):
        mask = sp.diag(*(int(bucket(label) == name) for label in SLOTS))
        check(f"{name} receives one quarter of the full off-diagonal Gram form",
              off_diagonal*mapped.T*mask*mapped*off_diagonal == off_diagonal/4)
    check("off-diagonal parents give zero incident torsion",
          all((mapped*off_diagonal)[i, :].is_zero_matrix
              for i, label in enumerate(SLOTS) if bucket(label) == "torsion incident"))

    contraction, exterior = extractors()
    check("trace and axial projectors have rank four and mutually orthogonal images",
          contraction*contraction.T == 3*sp.eye(4) and exterior*exterior.T == 3*sp.eye(4)
          and (contraction*exterior.T).is_zero_matrix)
    trace_expected = sp.Matrix(4, 16, lambda j, col:
                               half*int(PAIRS[col][0] == PAIRS[col][1] and PAIRS[col][0] != j))
    axial_expected = sp.diag(*((-1)**(j+1) for j in LABELS))*col_balance*off_diagonal/2
    check("exact trace map reads the sum of the other diagonal parents",
          contraction*mapped == trace_expected)
    check("exact exterior map reads signed off-diagonal column sums",
          exterior*mapped == axial_expected)
    check("all five orbital modes lie in the trace-free and axial-free torsion sector",
          (contraction*mapped*modes).is_zero_matrix and (exterior*mapped*modes).is_zero_matrix)
    check("uniform lift has an eight-dimensional pure-tensor preimage",
          (contraction*mapped).col_join(exterior*mapped).rank() == 8)
    timelike_label = sp.diag(*(-1 if i == 0 else 1 for _, i, _, _ in SLOTS))
    check("changing the first-label metric can create an axial signal",
          (contraction*timelike_label*mapped*modes).is_zero_matrix
          and not (exterior*timelike_label*mapped*modes).is_zero_matrix)
    row_only = sp.eye(16)[:, PAIRS.index((0, 1))] - sp.eye(16)[:, PAIRS.index((0, 2))]
    check("row balance alone leaves an axial signal",
          (row_balance*row_only).is_zero_matrix and (exterior*mapped*row_only).norm()**2 == half)

    a, b, c, d, e, f = sp.symbols("a b c d e f", complex=True)
    weighted = refine((a, b), (c, d, e, f))
    check("arbitrary complex local weights in the two fiber types are A4-equivariant",
          all(fine*weighted == weighted*coarse for fine, coarse, _ in even_actions))
    weighted_map = phi*weighted
    check("changing proper-rotation-equivariant weights preserves the torsion type of the dark modes",
          (contraction*weighted_map*modes).is_zero_matrix and (exterior*weighted_map*modes).is_zero_matrix)
    check("general torsion norm form reads central-child weight off diagonal",
          weighted_map.H*torsion*weighted_map == 3*b*sp.conjugate(b)*diagonal
          + c*sp.conjugate(c)*off_diagonal)
    for central in (0, 1):
        endpoint = phi*refine((half, half), (central, 1-central, 0, 0))*modes
        check(f"normalized local lift attains the dark-mode torsion fraction {central}",
              endpoint.H*torsion*endpoint == central*modes.T*modes)
    changed = uniform.copy()
    changed[TILES.index((0, 1, 0)), PAIRS.index((0, 1))] = 1/sp.sqrt(2)
    changed[TILES.index((0, 1, 1)), PAIRS.index((0, 1))] = 0
    check("a normalized but symmetry-breaking child weight can create axial leakage",
          changed.T*changed == sp.eye(16) and not (exterior*phi*changed*modes).is_zero_matrix)
    numeric_tensor_checks(check, mapped, modes, torsion)
    print(f"{checks}/{checks} checks passed")


if __name__ == "__main__":
    main()
