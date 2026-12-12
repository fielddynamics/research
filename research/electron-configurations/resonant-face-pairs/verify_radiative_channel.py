#!/usr/bin/env python3
"""Compare the atomic E1 radiation benchmark with the inherited scalar band."""

import numpy as np
from scipy.constants import c, e, epsilon_0, hbar, m_e, m_p
from scipy.linalg import eigh
import sympy as sp

from verify_electric_winding import hydrogen_dipole, sphere_average
from verify_matter_ring_response import matter_projections, generator
from verify_native_bloch import NORMALS, bloch, intercell
from verify_torsion_resonance import flower_face_blocks, stage_ix_model


def check_sign_reversal():
    # The original ring generator reads the sum of chamber matrices.
    projection = matter_projections(0.35)
    loads = ((projection, np.zeros_like(projection)), (np.zeros_like(projection), projection))
    for i in range(4):
        outer = [sum(np.outer(v[i], v[i].conj()) for v in pair) for pair in loads]
        np.testing.assert_array_equal(outer[0], outer[1])
        responses = [generator(np.zeros(3), pair[0][i]+pair[1][i]) for pair in loads]
        np.testing.assert_array_equal(responses[0], responses[1])
    print("Published neutral ring load and response are unchanged by charge-sign reversal.")


def radiative_benchmark():
    length, _ = hydrogen_dipole()
    reduced_mass = m_e*m_p/(m_e+m_p)
    coulomb = e**2/(4*np.pi*epsilon_0)
    bohr = hbar**2/(reduced_mass*coulomb)
    transition = 3*reduced_mass*coulomb**2/(8*hbar**2)
    frequency = transition/hbar
    moment = float(length)*e*bohr
    rate = frequency**3*moment**2/(3*np.pi*epsilon_0*hbar*c**3)
    coherent_power = frequency**4*moment**2/(12*np.pi*epsilon_0*c**3)
    np.testing.assert_allclose(coherent_power/transition, rate/4, rtol=2e-14)
    print(f"Hydrogen 2p -> 1s Maxwell E1 benchmark: {rate:.8e} s^-1, {1e9/rate:.6f} ns.")
    print(f"Classical initial dipole power for equal 1s/2p coherence: {coherent_power:.8e} W.")


def test_scalar_bath(filtered):
    cell, *_ = stage_ix_model()
    faces = flower_face_blocks(filtered=filtered)
    ref = bloch(cell, faces, np.zeros(3)).real
    energies, basis = eigh(ref)
    e0, u = energies[0], basis[:, 0]
    assert energies[1]-e0 > 0.5
    first_port, second_port = slice(33, 36), slice(69, 72)
    np.testing.assert_allclose(u[first_port], 0, atol=3e-14)
    np.testing.assert_allclose(u[second_port], 0, atol=3e-14)
    inverse = (basis[:, 1:]/(e0-energies[1:]))@basis[:, 1:].T
    beta = None
    stiffness = None
    for axis in np.eye(3):
        q = NORMALS@axis
        h1 = intercell(np.einsum("i,ijk->jk", 1j*q, faces))
        h2 = intercell(np.einsum("i,ijk->jk", -q*q/2, faces))
        u1 = inverse@h1@u
        d = (u.conj()@(h2@u+h1@u1)).real
        b = np.vdot(1j*axis, u1[first_port]).real
        np.testing.assert_allclose(u1[first_port], 1j*b*axis, atol=3e-14)
        np.testing.assert_allclose(u1[second_port], 1j*b*axis, atol=3e-14)
        if beta is not None:
            np.testing.assert_allclose([b, d], [beta, stiffness], atol=3e-14)
        beta, stiffness = b, d

    direction = np.array([1., 2., 3.])/np.sqrt(14)
    projection = np.eye(3)-np.outer(direction, direction)
    q = NORMALS@direction
    h1 = intercell(np.einsum("i,ijk->jk", 1j*q, faces))
    h2 = intercell(np.einsum("i,ijk->jk", -q*q/2, faces))
    u1 = inverse@h1@u
    u2 = inverse@(h2@u+h1@u1) - np.vdot(u1, u1).real*u/2
    angular = direction[[1, 2, 0]]*direction[[2, 0, 1]]
    gamma = (u2[first_port]@angular/(angular@angular)).real
    np.testing.assert_allclose(u2[first_port], gamma*angular, atol=3e-14)
    np.testing.assert_allclose(u2[second_port], -gamma*angular, atol=3e-14)
    assert abs(gamma) > 0.01

    k = 0.01
    energy, vector = eigh(bloch(cell, faces, k*direction), subset_by_index=[0, 0])
    mode = vector[:, 0]
    mode *= np.exp(-1j*np.angle(np.vdot(u, mode)))
    np.testing.assert_allclose((energy[0]-e0)/k**2, stiffness, rtol=3e-5)
    np.testing.assert_allclose(np.linalg.norm(mode[first_port])/k, abs(beta), rtol=3e-5)
    np.testing.assert_allclose(np.linalg.norm(projection@mode[first_port])/k**2,
                               abs(gamma)*np.linalg.norm(projection@angular), rtol=3e-5)
    kernel = "filtered" if filtered else "full"
    print(f"{kernel:8} scalar branch: D={stiffness:.8f}, |beta|={abs(beta):.8f}, "
          f"|gamma|={abs(gamma):.8f}.")


if __name__ == "__main__":
    check_sign_reversal()
    radiative_benchmark()
    x, y, z = sp.symbols("x y z", real=True)
    transverse_factor = y*y*z*z + z*z*x*x + x*x*y*y - 9*x*x*y*y*z*z
    assert sphere_average(transverse_factor, (x, y, z)) == sp.Rational(4, 35)
    test_scalar_bath(False)
    test_scalar_bath(True)
    print("Local polar spectral weight scales as Omega^(3/2); its transverse part as Omega^(5/2).")
    print("A Maxwell electric dipole requires an Omega^3 radiation spectrum.")
