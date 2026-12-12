#!/usr/bin/env python3
"""Test native signed-charge candidates and propagate the archived alpha estimates."""

from itertools import permutations, product

import numpy as np
from pyscf import lib
from scipy.constants import alpha, c, e, h, m_e
import sympy as sp
from sympy.polys.matrices import DomainMatrix

from verify_helium_radiation import (
    NIST_O_VII_SINGLET, NIST_O_VII_TRIPLET, NIST_SINGLET_LEVEL,
    NIST_TRIPLET_LEVELS, two_electron_line,
)
from verify_native_helium_exchange import native


def slot_action(permutation, invert=False):
    action = np.arange(len(native.H0))
    for (chamber, i, j), slot in native.outer.items():
        action[slot] = native.outer[chamber ^ invert, permutation[i], permutation[j]]
    for (chamber, i), slot in native.inner.items():
        action[slot] = native.inner[chamber ^ invert, permutation[i]]
    return action


def scalar_odd_basis(transpose_sign):
    """Integer basis for tetrahedral-scalar, chamber-odd matrices."""
    size = len(native.H0)
    actions = [
        (slot_action(perm, invert), -1 if invert else 1)
        for perm in permutations(range(4)) for invert in (False, True)
    ]
    visited = set()
    basis = []
    for i, j in product(range(size), repeat=2):
        if (i, j) in visited:
            continue
        images = {}
        for action, sign in actions:
            a, b = action[i], action[j]
            images.setdefault((a, b), set()).add(sign)
            images.setdefault((b, a), set()).add(transpose_sign * sign)
        visited.update(images)
        if any(len(signs) != 1 for signs in images.values()):
            continue
        matrix = np.zeros((size, size), dtype=int)
        for (a, b), signs in images.items():
            matrix[a, b] = next(iter(signs))
        basis.append(matrix)
    return basis


def check_stage_vii_charge():
    operators = []
    for operator, denominator in ((native.H0, 10), (native.V, 2)):
        integer = np.rint(denominator*operator).astype(int)
        np.testing.assert_allclose(integer, denominator*operator, atol=2e-14)
        operators.append(integer)
        for permutation in permutations(range(4)):
            for invert in (False, True):
                action = slot_action(permutation, invert)
                np.testing.assert_array_equal(integer[np.ix_(action, action)], integer)

    for label, transpose_sign in (("real symmetric", 1), ("imaginary skew", -1)):
        basis = scalar_odd_basis(transpose_sign)
        columns = [
            np.concatenate([(operator @ matrix - matrix @ operator).ravel()
                            for operator in operators])
            for matrix in basis
        ]
        constraint = np.column_stack(columns)
        constraint = constraint[np.any(constraint, axis=1)]
        exact_rank = DomainMatrix.from_Matrix(sp.Matrix(constraint.tolist())).rank()
        print(f"Stage VII {label} scalar odd read: {len(basis)} candidates, exact rank {exact_rank}.")
        assert exact_rank == len(basis)

    # A balanced chamber-A pattern has exact carrier frequency one for every
    # amplitude. Its common phase winds once per period at any occupation.
    state = np.zeros(len(native.H0))
    for (chamber, i, j), slot in native.outer.items():
        if chamber == 0:
            matching = np.flatnonzero(native.S[i] == native.S[j]).item()
            state[slot] = (1, -1, 0)[matching]
    state /= np.linalg.norm(state)
    for occupation in (0.25, 1., 4.):
        sample = np.sqrt(occupation)*np.exp(0.3j)*state
        np.testing.assert_allclose(native.rhs(sample), -1j*sample, atol=2e-14)
        np.testing.assert_allclose(np.vdot(sample, sample), occupation, atol=2e-14)
    print("The same native phase winding occurs at occupations 1/4, 1 and 4.")


def check_dressed_rotor():
    # Use the repository's separate compact-rotor completion in its one-matter
    # sector. The theta raising operator connects B,m to A,m+1.
    flux = np.arange(-4, 5)
    count = len(flux)
    charge = np.r_[2*flux - 1, 2*flux + 1]
    raising = np.diag(np.ones(count - 1), k=-1)
    hopping = 0.5

    for inertia in (0.25, 1., 4.):
        kinetic = np.diag(flux**2/(2*inertia))
        hamiltonian = np.block([[kinetic, hopping*raising], [hopping*raising.T, kinetic]])
        np.testing.assert_array_equal((charge[:, None] - charge)*hamiltonian, 0)
        energies = {}
        for sector in (1, 3, 5, -1, -3, -5):
            indices = np.flatnonzero(charge == sector)
            observed = np.linalg.eigvalsh(hamiltonian[np.ix_(indices, indices)])
            central = (sector**2 + 1)/(8*inertia)
            half_gap = np.sqrt(hopping**2 + sector**2/(16*inertia**2))
            np.testing.assert_allclose(observed, [central - half_gap, central + half_gap], atol=2e-14)
            energies[sector] = observed[0]
        assert energies[1] < energies[3] < energies[5]
        np.testing.assert_allclose([energies[1], energies[3], energies[5]],
                                   [energies[-1], energies[-3], energies[-5]], atol=2e-14)
    print("Dressed rotor: charge is conserved and the lowest one-matter sectors are Q=±1.")


def check_impedance_and_gaps():
    lib.num_threads(1)
    d, k = 3, 4
    tree_inverse = 2**d*(k*k + 1) + 1 + 1/(k*(k+d))
    tree = 1/tree_inverse
    face = 1/(tree_inverse + tree/(8*np.pi))
    print("\nIndependent dimensionless neutral-helium and O VII Coulomb solves:")
    helium_gap = two_electron_line("aug-cc-pV5Z", 3, "He")[3]
    oxygen_gap = two_electron_line("aug-cc-pV5Z", 3, "O")[3]
    reference = (np.array([NIST_SINGLET_LEVEL, NIST_O_VII_SINGLET])
                 - np.array([np.average(NIST_TRIPLET_LEVELS, weights=(1, 3, 5)),
                             np.average(NIST_O_VII_TRIPLET, weights=(1, 3, 5))]))
    reference *= 100*h*c/e

    # Convert the dimensionless correlated gaps with each candidate's Hartree
    # energy m_e*c^2*alpha^2. No atomic line appears in the conversion.
    candidates = (("geometric tree", tree), ("single-face proposal", face), ("CODATA control", alpha))
    print("\nInput                 alpha^-1       Z0 (ohm)       He gap (eV)    O VII gap (eV)")
    gaps = {}
    for label, coupling in candidates:
        impedance = 2*(h/e**2)*coupling   # Ohms expressed with the SI charge unit.
        gap = np.array([helium_gap, oxygen_gap]) * (m_e*c*c/e) * coupling**2
        gaps[label] = gap
        np.testing.assert_allclose(gap/reference, 1, atol=0.004, rtol=0)
        print(f"{label:21} {1/coupling:13.9f} {impedance:14.8f} {gap[0]:15.9f} {gap[1]:17.9f}")
    print(f"NIST centroids: He={reference[0]:.9f} eV, O VII={reference[1]:.9f} eV.")
    shift = gaps["geometric tree"][0] - gaps["CODATA control"][0]
    model_error = gaps["CODATA control"][0] - reference[0]
    assert abs(shift) < abs(model_error)/100
    print(f"He tree-alpha shift {shift*1e6:.4f} µeV; Coulomb-model residual {model_error*1e6:.2f} µeV.")

    # Positive field coefficients at the same dimensionless wave speed.
    # Fix q=1 and 4*sqrt(κβ)=1. The remaining factor multiplies α.
    for multiplier in (0.5, 1., 2.):
        electric = np.pi*tree*multiplier
        magnetic = 1/(16*electric)
        effective_alpha = np.sqrt(electric/magnetic)/(4*np.pi)
        np.testing.assert_allclose(4*np.sqrt(electric*magnetic), 1., atol=2e-15)
        np.testing.assert_allclose(effective_alpha, multiplier*tree, atol=2e-15)
        gap = helium_gap * (m_e*c*c/e) * effective_alpha**2
        np.testing.assert_allclose(gap, multiplier**2*gaps["geometric tree"][0], rtol=2e-14)
        print(f"Same wave speed, impedance multiplier {multiplier:g}: He gap {gap:.9f} eV.")


if __name__ == "__main__":
    check_stage_vii_charge()
    check_dressed_rotor()
    check_impedance_and_gaps()
