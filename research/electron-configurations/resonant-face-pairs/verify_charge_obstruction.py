#!/usr/bin/env python3
"""Identify the EM04 doublets and test conserved tetrahedral scalar reads."""

from itertools import permutations, product

import numpy as np
from scipy.linalg import expm
import sympy as sp

from verify_face_pairs import PAIRS, TETRAHEDRON, angular_directions, angular_samples, tiles
from verify_torsion_resonance import stage_ix_model


IDENTITY = sp.eye(16)
ZERO = sp.zeros(16)


def native_symmetries():
    cell, *_ = stage_ix_model()
    integer_cell = np.rint(cell).astype(int)
    np.testing.assert_array_equal(cell, integer_cell)
    hamiltonian = sp.Matrix(integer_cell)
    inversion = sp.BlockMatrix([[ZERO, IDENTITY, sp.zeros(16, 4)],
                                [IDENTITY, ZERO, sp.zeros(16, 4)],
                                [sp.zeros(4, 16), sp.zeros(4, 16), sp.diag(1, -1, -1, -1)]]).as_explicit()
    charge = sp.diag(-IDENTITY, IDENTITY, sp.zeros(4))
    assert hamiltonian*inversion == inversion*hamiltonian
    assert inversion*charge*inversion == -charge
    axes = sp.eye(3)
    n = [sp.Matrix(vertex) for vertex in TETRAHEDRON]
    operations = []
    for perm in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            if np.prod(signs) != 1:
                continue
            rotation = sp.diag(*signs)*axes[list(perm), :]
            labels = [n.index(rotation*v) for v in n]
            tile = sp.zeros(16)
            for column, (i, j) in enumerate(PAIRS):
                tile[PAIRS.index((labels[i], labels[j])), column] = 1
            transform = sp.diag(tile, tile, sp.Integer(1), rotation)
            assert transform*hamiltonian == hamiltonian*transform
            operations.append((perm, signs, transform))
    return hamiltonian, inversion, charge, operations


def verify_doublets(hamiltonian, inversion, charge, operations):
    # Work in the two inversion sectors without selecting numerical eigenvectors.
    even = sp.diag(IDENTITY.col_join(IDENTITY), 1).col_join(sp.zeros(3, 17))
    odd = sp.diag(IDENTITY.col_join(-IDENTITY), sp.eye(3))
    odd = odd[:32, :].col_join(sp.zeros(1, 19)).col_join(odd[32:, :])
    polynomials = []
    for sign, basis in ((1, even), (-1, odd)):
        assert inversion*basis == sign*basis
        projected = (basis.T*basis).inv()*basis.T*hamiltonian*basis
        polynomials.append(projected.charpoly().as_poly())
    common = sp.gcd(*polynomials)
    lam = common.gen
    assert common == sp.Poly(lam**2*(lam-2)**2, lam)

    dark = angular_samples(angular_directions(tiles(TETRAHEDRON)))[:, [4, 5, 12, 13, 14]]
    grade = sp.diag(1, 1, -1, -1, -1)
    flip_group = [action for perm, _, action in operations if perm == (0, 1, 2)]
    mean_flip = sum(flip_group, sp.zeros(36))/4
    spaces = []
    for energy, sign in ((0, 1), (2, -1)):
        basis = sp.Matrix.vstack(dark, sign*dark*grade, sp.zeros(4, 5))
        assert basis.rank() == 5 and hamiltonian*basis == energy*basis
        assert len((hamiltonian - energy*sp.eye(36)).nullspace()) == 5
        assert inversion*basis == sign*basis*grade
        assert mean_flip*basis == basis*sp.diag(1, 1, 0, 0, 0)
        spaces.append(basis)
    assert charge*spaces[0] == -spaces[1]
    assert charge*spaces[1] == -spaces[0]
    return spaces


def phase_coordinates(outer):
    """Use the matching-value E doublet and cross-product T1 triplet."""
    n = [sp.Matrix(vertex) for vertex in TETRAHEDRON]
    e_values = sp.zeros(3, 1)
    for weight, (i, j) in zip(outer, PAIRS):
        if i != j:
            axis = next(k for k in range(3) if n[i][k] == n[j][k])
            e_values[axis] += weight/4
    cross = sp.Matrix.vstack(*(n[i].cross(n[j]).T for i, j in PAIRS))
    assert cross.T*cross == 32*sp.eye(3)
    return e_values, cross.T*outer/32


def quartic_expression(e_values, v):
    return sum(
        sp.conjugate(e_values[(j+1) % 3]-e_values[(j+2) % 3])*
        sp.conjugate(v[j])*v[(j+1) % 3]*v[(j+2) % 3]
        for j in range(3)
    )


def quartic_read(e_values, v):
    return sp.simplify(sp.re(quartic_expression(e_values, v)))


def verify_quartic(hamiltonian, inversion, operations, space):
    # A real charge candidate still has to work for complex internal phases.
    ex, ey, vx, vy, vz = sp.symbols("ex ey vx vy vz", complex=True)
    e_values = sp.Matrix([ex, ey, -ex-ey])
    v = sp.Matrix([vx, vy, vz])
    baseline = quartic_read(e_values, v)
    axes = sp.eye(3)
    for perm, signs, _ in operations:
        rotate = sp.diag(*signs)*axes[list(perm), :]
        angular = rotate.det()*rotate*v
        transformed = quartic_read(e_values[list(perm), :], angular)
        assert sp.simplify(transformed-baseline) == 0
    assert quartic_read(e_values, -v) == -baseline
    expression = quartic_expression(e_values, v)
    assert sp.expand(quartic_expression(e_values.conjugate(), v.conjugate())
                     - sp.conjugate(expression)) == 0
    phase = sp.exp(sp.I*sp.symbols("theta", real=True))
    assert sp.simplify(quartic_expression(phase*e_values, phase*v)-expression) == 0

    e_values = sp.Matrix([1, -1, 0])
    v = sp.Matrix([1, sp.I, sp.I])
    n = [sp.Matrix(vertex) for vertex in TETRAHEDRON]
    e_tile, f_tile = [], []
    for i, j in PAIRS:
        matching = next(k for k in range(3) if n[i][k] == n[j][k])
        e_tile.append(0 if i == j else e_values[matching])
        f_tile.append(n[i].cross(n[j]).dot(v))
    even_part = sp.Matrix(e_tile)
    odd_part = sp.Matrix(f_tile)
    f_state = sp.Matrix.vstack(odd_part, -odd_part, sp.zeros(4, 1))
    state = sp.Matrix.vstack(even_part+odd_part, even_part-odd_part, sp.zeros(4, 1))
    assert hamiltonian*state == sp.zeros(36, 1)
    assert quartic_read(*phase_coordinates(state[:16, :])) == 2
    assert quartic_read(*phase_coordinates((inversion*state)[:16, :])) == -2

    # Lift the accidental d/f degeneracy while preserving the spatial symmetry.
    f_basis = space[:, 2:]
    f_projector = f_basis*(f_basis.T*f_basis).inv()*f_basis.T
    for _, _, transform in operations:
        assert transform*f_projector == f_projector*transform
    assert f_projector*inversion == inversion*f_projector
    assert f_projector*state == f_state
    detuning = 0.1
    generator = np.array(hamiltonian+detuning*f_projector, dtype=float)
    state_array = np.array(state, dtype=complex)[:, 0]
    for t in (0, 2, 7, 12):
        propagated = expm(-1j*t*generator)@state_array
        coefficient = float(quartic_read(*phase_coordinates(sp.Matrix(propagated[:16]))))
        np.testing.assert_allclose(coefficient, 2*np.cos(detuning*t), atol=2e-11)


if __name__ == "__main__":
    hamiltonian, inversion, charge, operations = native_symmetries()
    spaces = verify_doublets(hamiltonian, inversion, charge, operations)
    print("EM04 doublets = orbital d doublet + f triplet at both poles (0 and 2).")
    print("Conserved inversion-odd quadratic operators have 24 real dimensions before tetrahedral symmetry.")
    print("Tetrahedral scalar projection kills all 24: even flips fix d and average f to zero.")
    verify_quartic(hamiltonian, inversion, operations, spaces[0])
    print("Quartic scalar: symmetry, signed read, time reversal and degeneracy test passed.")
