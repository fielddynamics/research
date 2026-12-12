#!/usr/bin/env python3
"""Calculate two-electron E1 lines and an exchange-sensitive dark control."""

import numpy as np
import sympy as sp
from pyscf import ao2mo, gto, lib, scf, symm
from scipy.constants import alpha, c, e, h, physical_constants
from scipy.linalg import eigh


HARTREE_EV = physical_constants["Hartree energy in eV"][0]
ATOMIC_TIME = physical_constants["atomic unit of time"][0]
NIST_WAVELENGTH_NM = 58.433436
NIST_RATE = 17.989e8
# Spin-free comparison uses the degeneracy-weighted centroid of the fine structure.
NIST_TRIPLET_LEVELS = np.array([169087.82825101, 169086.84033581, 169086.76391031])
NIST_SINGLET_LEVEL = 171134.894441
NIST_O_VII_TRIPLET = np.array([4586332.527, 4586391.327, 4586942.885])
NIST_O_VII_SINGLET = 4629308.169


def check_frozen_pair():
    # Two orthonormal orbitals s and p. The spatial pair states have identical
    # one-electron density matrices and opposite exchange expectations.
    s, p = sp.eye(2).columnspace()
    singlet = (s * p.T + p * s.T) / sp.sqrt(2)
    triplet = (s * p.T - p * s.T) / sp.sqrt(2)
    ground = s * s.T
    dipole = sp.Matrix([[0, 1], [1, 0]])
    assert 2 * singlet * singlet.T == 2 * triplet * triplet.T == sp.eye(2)
    assert sp.trace(ground.T * (dipole * singlet + singlet * dipole.T)) == sp.sqrt(2)
    assert sp.trace(ground.T * (dipole * triplet + triplet * dipole.T)) == 0

    # The hydrogenic 1s/2p exchange integral. The expansion of 1/r12 selects
    # only rank 1 for the two 1s*2p charge factors. Integrate r>=s and double.
    radius, inner = sp.symbols("r s", positive=True)
    decay = sp.Rational(3, 2)
    exchange = sp.integrate(inner**4 * sp.exp(-decay * inner) * sp.integrate(
        radius * sp.exp(-decay * radius), (radius, inner, sp.oo)), (inner, 0, sp.oo)) / 9
    assert exchange == sp.Rational(112, 6561)
    print(f"Exact frozen-pair control: equal one-electron densities, K/Z={exchange} Hartree, "
          f"triplet E1 amplitude zero. At Z=2 the unscreened 2K is {4 * float(exchange) * HARTREE_EV:.6f} eV.")


def solve_state(one_body, two_body, orbital_symmetry, target, spin):
    size = len(orbital_symmetry)
    left, right = np.triu_indices(size, k=spin)
    parity = orbital_symmetry[left] ^ orbital_symmetry[right]
    keep = parity == symm.irrep_name2id("D2h", target)
    left, right = left[keep], right[keep]
    i, j = left[:, None], right[:, None]
    k, ell = left[None, :], right[None, :]

    def product_block(k, ell):
        return (one_body[i, k] * (j == ell) + one_body[j, ell] * (i == k)
                + two_body[i, k, j, ell])

    exchange_sign = (-1)**spin
    norm = np.sqrt(1 + (left == right))
    block = (product_block(k, ell) + exchange_sign * product_block(ell, k)) / np.outer(norm, norm)
    np.testing.assert_allclose(block, block.T, atol=2e-11, rtol=0)
    eigenvalues, vectors = eigh(block, subset_by_index=(0, 0))
    np.testing.assert_allclose(block @ vectors[:, 0], eigenvalues[0] * vectors[:, 0],
                               atol=2e-10, rtol=0)
    coefficients = np.zeros((size, size))
    pair_coefficients = vectors[:, 0] * norm / np.sqrt(2)
    coefficients[left, right] = pair_coefficients
    coefficients[right, left] = exchange_sign * pair_coefficients
    np.testing.assert_allclose(np.linalg.norm(coefficients), 1, atol=1e-12, rtol=0)
    return eigenvalues[0], coefficients


def two_electron_line(basis, diffuse_shells, element):
    orbital_basis = gto.basis.load(basis, "He")
    for angular_momentum in (0, 1):
        smallest = min(primitive[0] for shell in orbital_basis if shell[0] == angular_momentum
                       for primitive in shell[1:])
        for step in range(1, diffuse_shells + 1):
            orbital_basis.append([angular_momentum, [smallest / 3**step, 1.]])
    nuclear_charge = gto.charge(element)
    # Coulomb scaling transfers the same orbital basis construction to the ion.
    for shell in orbital_basis:
        for primitive in shell[1:]:
            primitive[0] *= (nuclear_charge / 2)**2
    mol = gto.M(atom=f"{element} 0 0 0", charge=nuclear_charge - 2,
                basis=orbital_basis, symmetry="D2h", unit="Bohr", verbose=0)
    mean_field = scf.RHF(mol)
    mean_field.conv_tol = 1e-12
    mean_field.kernel()
    assert mean_field.converged, basis
    orbitals = mean_field.mo_coeff
    orbital_symmetry = symm.label_orb_symm(mol, mol.irrep_id, mol.symm_orb, orbitals)
    size = len(orbital_symmetry)
    one_body = orbitals.T @ mean_field.get_hcore() @ orbitals
    two_body = ao2mo.restore(1, ao2mo.kernel(mol, orbitals), size)

    ground_energy, ground = solve_state(
        one_body, two_body, orbital_symmetry, "Ag", spin=0)
    singlet_energy, singlet = solve_state(
        one_body, two_body, orbital_symmetry, "B1u", spin=0)
    triplet_energy, triplet = solve_state(
        one_body, two_body, orbital_symmetry, "B1u", spin=1)
    gap = singlet_energy - ground_energy
    splitting = singlet_energy - triplet_energy

    def transition(initial, integrals):
        density = ground @ initial.T + ground.T @ initial
        density_ao = orbitals @ density @ orbitals.T
        return np.einsum("xij,ij->x", integrals, density_ao)

    positions = mol.intor("int1e_r", comp=3)
    gradients = mol.intor("int1e_ipovlp", comp=3)
    singlet_dipole = transition(singlet, positions)
    velocity_dipole = transition(singlet, gradients) / gap
    triplet_dipole = transition(triplet, positions)
    np.testing.assert_allclose(singlet_dipole[:2], 0, atol=1e-11, rtol=0)
    np.testing.assert_allclose(triplet_dipole, 0, atol=1e-10, rtol=0)

    wavelength = 2 * np.pi * c * ATOMIC_TIME * 1e9 / gap
    rate_factor = 4 * alpha**3 * gap**3 / (3 * ATOMIC_TIME)
    rate_length = rate_factor * np.dot(singlet_dipole, singlet_dipole)
    rate_velocity = rate_factor * np.dot(velocity_dipole, velocity_dipole)
    print(f"{basis}+{diffuse_shells:1} {wavelength:11.6f} {rate_length / 1e9:11.6f} "
          f"{rate_velocity / 1e9:11.6f} {splitting * HARTREE_EV:11.6f} "
          f"{abs(singlet_dipole[2]):10.6f} {np.linalg.norm(triplet_dipole):11.2e}")
    return wavelength, rate_length, rate_velocity, splitting


def main():
    lib.num_threads(1)
    check_frozen_pair()
    print("He I basis          λ (nm)    A_L (1e9/s) A_V (1e9/s) Δ_ST (eV)  |d_z| (au)   |d_T| (au)")
    for basis, diffuse_shells in (("aug-cc-pVTZ", 0), ("aug-cc-pVTZ", 2), ("aug-cc-pVQZ", 2),
                                  ("aug-cc-pVQZ", 3), ("aug-cc-pV5Z", 3)):
        wavelength, rate_length, rate_velocity, splitting = two_electron_line(
            basis, diffuse_shells, "He")
    triplet_centroid = np.average(NIST_TRIPLET_LEVELS, weights=(1, 3, 5))
    splitting_reference = (NIST_SINGLET_LEVEL - triplet_centroid) * 100 * h * c / e
    print(f"NIST: λ={NIST_WAVELENGTH_NM:.6f} nm, A={NIST_RATE:.6e} s^-1, "
          f"singlet–triplet centroid gap={splitting_reference:.6f} eV.")
    print(f"Largest-basis wavelength error {100 * (wavelength / NIST_WAVELENGTH_NM - 1):+.3f}%, "
          f"rate error {100 * (rate_length / NIST_RATE - 1):+.3f}%, "
          f"length/velocity rate difference {100 * abs(rate_length / rate_velocity - 1):.3f}%.")
    assert abs(wavelength / NIST_WAVELENGTH_NM - 1) < 0.001
    assert abs(rate_length / NIST_RATE - 1) < 0.005
    assert abs(rate_length / rate_velocity - 1) < 0.001
    assert abs(splitting * HARTREE_EV / splitting_reference - 1) < 0.01

    print("\nO VII basis         λ (nm)    A_L (1e9/s) A_V (1e9/s) Δ_ST (eV)  |d_z| (au)   |d_T| (au)")
    wavelength, rate_length, rate_velocity, splitting = two_electron_line("aug-cc-pV5Z", 3, "O")
    wavelength_reference = 1e7 / NIST_O_VII_SINGLET
    triplet_centroid = np.average(NIST_O_VII_TRIPLET, weights=(1, 3, 5))
    splitting_reference = (NIST_O_VII_SINGLET - triplet_centroid) * 100 * h * c / e
    print(f"NIST O VII: λ={wavelength_reference:.6f} nm, "
          f"singlet–triplet centroid gap={splitting_reference:.6f} eV.")
    print(f"O VII wavelength error {100 * (wavelength / wavelength_reference - 1):+.3f}%, "
          f"length/velocity rate difference {100 * abs(rate_length / rate_velocity - 1):.3f}%.")
    assert abs(wavelength / wavelength_reference - 1) < 0.001
    assert abs(rate_length / rate_velocity - 1) < 0.001
    assert abs(splitting * HARTREE_EV / splitting_reference - 1) < 0.01


if __name__ == "__main__":
    main()
