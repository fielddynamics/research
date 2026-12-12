#!/usr/bin/env python3
"""Test the inherited resonance against helium exchange and dipole selection."""

from itertools import permutations
from pathlib import Path
import sys

import numpy as np
from scipy.constants import physical_constants
from scipy.integrate import quad
from scipy.linalg import eigh
import sympy as sp

from verify_torsion_resonance import stage_ix_model

sys.path.insert(0, str(Path(__file__).resolve().parents[2]
                       / "hadamard-null-cone-vortex-flywheel" / "closure-audit"))
import stage_vii as native


def check_exchange_algebra():
    # Keep a possible complex scalar-to-polar vertex through the calculation.
    a, b, x, y, scale = sp.symbols("a b x y scale", real=True)
    vertex = sp.Matrix([[a, x + sp.I*y], [x - sp.I*y, b]])
    pairs = [1, 2]  # |sp>, |ps> in the product of the ordered (s,p) basis.
    pair_vertex = sp.kronecker_product(vertex, vertex).extract(pairs, pairs)
    exchange_basis = sp.Matrix([[1, 1], [1, -1]]) / sp.sqrt(2)
    reduced = (scale * exchange_basis.T * pair_vertex * exchange_basis).applyfunc(sp.simplify)
    expected = sp.diag(scale * (a*b + x*x + y*y), scale * (a*b - x*x - y*y))
    assert (reduced - expected).applyfunc(sp.simplify).is_zero_matrix
    f, chi = sp.symbols("t chi", positive=True)
    u = sp.symbols("u", real=True)
    saturation = 2*(1+f)*(u-f*chi*sp.log(1+u/(f*chi)))
    assert sp.simplify(sp.diff(saturation, u, 2).subs(u, 0)/4) == (1+f)/(2*f*chi)


def stage_vii_scalar_projector():
    # Permute the tetrahedral labels in both chambers, keeping the Origin fixed.
    labels = np.arange(len(native.H0))
    average = np.zeros_like(native.H0)
    for permutation in permutations(range(4)):
        action = labels.copy()
        for (chamber, i, j), slot in native.outer.items():
            action[slot] = native.outer[chamber, permutation[i], permutation[j]]
        for (chamber, i), slot in native.inner.items():
            action[slot] = native.inner[chamber, permutation[i]]
        for operator in (native.H0, native.V):
            np.testing.assert_array_equal(operator[np.ix_(action, action)], operator)
        average[action, labels] += 1
    projector = average / 24
    np.testing.assert_allclose(projector @ projector, projector, atol=2e-15)
    return projector


def check_stage_vii():
    projector = stage_vii_scalar_projector()
    values, vectors = eigh(projector)
    scalar = vectors[:, values > 0.5]
    other = vectors[:, values < 0.5]
    np.testing.assert_allclose(scalar.T @ native.V @ other, 0, atol=2e-14)

    # The two stages are not assumed to describe the same one-body Hamiltonian.
    # In Stage VII independently check its odd polar profiles and winding loading.
    polar = native.embed(np.array([0., 0., 1.]), odd=True)
    winding = native.branch(1)["p"]
    np.testing.assert_allclose(projector @ polar, 0, atol=2e-14)
    np.testing.assert_allclose(scalar.T @ native.V @ polar, 0, atol=2e-14)
    np.testing.assert_allclose(scalar.T @ native.V @ winding, 0, atol=2e-14)
    np.testing.assert_allclose(polar.conj().T @ native.V @ winding, 0, atol=2e-14)

    def canonical_block(space):
        poles, rotation = eigh(space.T @ native.V @ space)
        basis = space @ rotation
        return poles, basis.T @ native.H0 @ basis

    v_s, h_s = canonical_block(scalar)
    v_p, h_p = canonical_block(other)

    def ordered_block(v_a, h_a, v_b, h_b, gain_parameter):
        product = np.kron(h_a, np.eye(len(v_b))) + np.kron(np.eye(len(v_a)), h_b)
        u = abs(v_a[:, None] + v_b[None, :]) / 2
        t = gain_parameter
        energy = 2*(1+t)*(u - t*native.CHI*np.log1p(u/(t*native.CHI)))
        return product + np.diag(energy.ravel())

    # Exchange identifies the two ordering blocks exactly. Each eigenvector
    # yields one symmetric and one antisymmetric spatial pair at the same pole.
    column_swap = np.arange(len(v_s)*len(v_p)).reshape(len(v_p), len(v_s)).T.ravel()
    for parameter in (0.25, 1., 4.):
        sp_block = ordered_block(v_s, h_s, v_p, h_p, parameter)
        ps_block = ordered_block(v_p, h_p, v_s, h_s, parameter)
        np.testing.assert_allclose(sp_block, ps_block[np.ix_(column_swap, column_swap)],
                                   atol=2e-14, rtol=0)
        np.testing.assert_allclose(eigh(sp_block, eigvals_only=True),
                                   eigh(ps_block, eigvals_only=True), atol=2e-13, rtol=0)

    # Positive implementation control: the original vertex is not identically
    # zero across distinct carriers of the same spatial type.
    spectrum, rotation = eigh(native.R @ native.A @ native.Ri)
    carrier_vertex = rotation.T @ (native.R @ native.C @ native.Ri) @ rotation
    exchange = abs(carrier_vertex[0, -1])**2 / native.CHI
    assert exchange > 0.1 and spectrum[0] < spectrum[-1]
    print(f"Stage VII: scalar dimension {len(v_s)}, mixed-sector states {len(column_swap)} per ordering.")
    print("Stage VII scalar overlap: K_sp = 0 and zero gap in the full spectral-lift control.")
    print(f"Same-spatial-type carrier control has nonzero quartic exchange coefficient {exchange:.8f}.")


def check_stage_ix():
    cell, _, _, _ = stage_ix_model()
    energies, orbitals = eigh(cell)
    size = len(cell)
    identity = np.eye(size)
    scalar_port, polar_ports = identity[:, 32], identity[:, 33:36]
    origin_work = [np.outer(scalar_port, port) + np.outer(port, scalar_port)
                   for port in polar_ports.T]
    ground = orbitals[:, 0]
    np.testing.assert_allclose(polar_ports.T @ ground, 0, atol=2e-14)
    assert abs(scalar_port @ ground) > 0.1

    # The published axial receiver reads only the three polar Origin amplitudes.
    for axis in np.eye(3):
        axial = 1j * polar_ports @ np.cross(axis, np.eye(3)).T @ polar_ports.T
        np.testing.assert_allclose(axial @ ground, 0, atol=2e-14)

    def additive_action(operator, pair):
        return operator @ pair + pair @ operator.T

    ground_pair = np.outer(ground, ground)
    ground_energy = energies[0]
    bright_poles = []
    for pole in np.unique(energies.round(10)):
        eigenbasis = orbitals[:, np.isclose(energies, pole, atol=1e-9, rtol=0)]
        polar = eigenbasis @ (eigenbasis.T @ polar_ports[:, 2])
        weight = np.linalg.norm(polar)
        if weight < 1e-10:
            continue
        polar /= weight
        product = np.outer(ground, polar)
        symmetric = (product + product.T) / np.sqrt(2)
        antisymmetric = (product - product.T) / np.sqrt(2)
        for pair in (symmetric, antisymmetric):
            np.testing.assert_allclose(additive_action(cell, pair),
                                       (ground_energy + pole) * pair, atol=2e-10)
        dipole = np.array([ground @ operator @ polar for operator in origin_work])
        assert abs(dipole[2]) > 0.01
        np.testing.assert_allclose(dipole[:2], 0, atol=2e-14)
        for pair, expected in ((symmetric, np.sqrt(2)*dipole), (antisymmetric, np.zeros(3))):
            read = [np.vdot(ground_pair, additive_action(operator, pair)) for operator in origin_work]
            np.testing.assert_allclose(read, expected, atol=2e-14)
        # A unit coefficient here only checks the possible operator and sign.
        # The native work probe supplies no positive pair-energy coefficient.
        pair_polar = sum(operator @ product @ operator.T for operator in origin_work)
        np.testing.assert_allclose(np.vdot(product.T, pair_polar), np.vdot(dipole, dipole),
                                   atol=2e-14)
        bright_poles.append((pole, np.linalg.norm(np.sqrt(2)*dipole)))

    assert len(bright_poles) >= 2
    print("Stage IX: zero additive splitting at every polar-port-visible pole.")
    print("Stage IX: axial receiver annihilates the scalar factor. Existing polar work read gives")
    for pole, amplitude in bright_poles:
        print(f"  pole={pole: .8f}, |singlet amplitude|={amplitude:.8f}, triplet amplitude=0")


def diamond_exchange(spacing, cells):
    # The three primitive translations are d0-di for the four native bonds di.
    primitive = np.ones((3, 3)) * 2 - 2*np.eye(3)
    indices = np.stack(np.meshgrid(*([np.arange(cells) - cells//2]*3), indexing="ij"))
    sublattice_a = spacing * np.einsum("ij,j...->i...", primitive, indices)
    sublattice_b = sublattice_a + spacing
    coordinates = np.stack([sublattice_a, sublattice_b])
    radius = np.linalg.norm(coordinates, axis=1)
    z = coordinates[:, 2]
    nuclear_charge = 2
    ground = np.sqrt(nuclear_charge**3 / np.pi) * np.exp(-nuclear_charge * radius)
    polar = (nuclear_charge**2.5 / (4*np.sqrt(2*np.pi))) * z * np.exp(-nuclear_charge*radius/2)
    site_volume = 8*spacing**3
    ground /= np.sqrt(site_volume * np.vdot(ground, ground).real)
    polar -= ground * (site_volume * np.vdot(ground, polar).real)
    polar /= np.sqrt(site_volume * np.vdot(polar, polar).real)
    transition = ground*polar
    np.testing.assert_allclose(site_volume * transition.sum(), 0, atol=2e-15)

    # Invert the two-sublattice diamond Laplacian at each periodic momentum.
    phase = np.exp(-2j*np.pi*np.fft.fftfreq(cells))
    adjacency = 1 + phase[:, None, None] + phase[None, :, None] + phase[None, None, :]
    determinant = 16 - abs(adjacency)**2
    determinant[0, 0, 0] = 1
    density_a, density_b = np.fft.fftn(transition, axes=(1, 2, 3))
    factor = 2*spacing**2 / determinant
    potential_a = factor * (4*density_a + adjacency*density_b)
    potential_b = factor * (adjacency.conj()*density_a + 4*density_b)
    origin = (0, 0, 0)
    potential_a[origin] = spacing**2/8 * (density_a[origin] - density_b[origin])
    potential_b[origin] = -potential_a[origin]
    exchange = 4*np.pi * site_volume * (
        np.vdot(density_a, potential_a) + np.vdot(density_b, potential_b)).real / cells**3
    assert exchange > 0
    return exchange


def check_gauss_control():
    # Solve the continuum l=1 Green problem for the frozen hydrogenic
    # transition density C*r*exp(-3r/2)*cos(theta) using radial quadrature.
    # This tests the conditional charge coupling, independent of the exact
    # exchange integral in verify_helium_radiation.py.
    decay = 1.5

    def radial_energy(radius):
        inside = quad(lambda s: s**4*np.exp(-decay*s), 0, radius)[0]
        outside = quad(lambda s: s*np.exp(-decay*s), radius, np.inf)[0]
        return np.exp(-decay*radius) * (radius*inside + radius**4*outside)

    exchange_over_z = quad(radial_energy, 0, np.inf, epsabs=1e-11)[0] / 18
    np.testing.assert_allclose(exchange_over_z, 112/6561, rtol=2e-12)
    hartree_ev = physical_constants["Hartree energy in eV"][0]
    print(f"Positive Gauss control: frozen He splitting {4*exchange_over_z*hartree_ev:.6f} eV.")
    errors = []
    for spacing, cells in ((0.35, 24), (0.25, 34), (0.175, 48)):
        exchange = diamond_exchange(spacing, cells)
        errors.append(abs(exchange / (2*exchange_over_z) - 1))
        print(f"  diamond h={spacing:.3f} a0: frozen pair splitting {2*exchange*hartree_ev:.6f} eV")
    assert errors[2] < errors[1] < errors[0] and errors[2] < 0.1
    print("NIST helium centroid splitting: 0.253918 eV; correlated Coulomb control: 0.254489 eV.")


if __name__ == "__main__":
    check_exchange_algebra()
    check_stage_vii()
    check_stage_ix()
    check_gauss_control()
