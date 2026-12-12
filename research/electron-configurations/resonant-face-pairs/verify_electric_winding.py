#!/usr/bin/env python3
"""Hydrogen dipole and winding benchmark for the native tetrahedral read."""

import numpy as np
from scipy.constants import G, c, e, epsilon_0, h, hbar, m_e, m_p
from scipy.integrate import quad
import sympy as sp

from verify_face_pairs import TETRAHEDRON
from verify_torsion_resonance import stage_ix_model


def sphere_average(polynomial, coordinates):
    return sum(
        coefficient*sp.prod(sp.factorial2(power-1) for power in powers)
        /sp.factorial2(sum(powers)+1)
        for powers, coefficient in sp.Poly(polynomial, *coordinates).terms()
        if all(power % 2 == 0 for power in powers)
    )


def hydrogen_dipole():
    radius = sp.symbols("r", positive=True)
    coordinates = sp.symbols("x y z", real=True)
    r10 = 2*sp.exp(-radius)
    r20 = (2-radius)*sp.exp(-radius/2)/(2*sp.sqrt(2))
    r21 = radius*sp.exp(-radius/2)/(2*sp.sqrt(6))
    for radial in (r10, r20, r21):
        assert sp.integrate(radius**2*radial**2, (radius, 0, sp.oo)) == 1

    radial_dipole = sp.integrate(radius**3*r10*r21, (radius, 0, sp.oo))
    dipole = radial_dipole*sp.Matrix(3, 3, lambda i, j: sp.sqrt(3)*
                                   sphere_average(coordinates[i]*coordinates[j], coordinates))
    expected = 256/(243*sp.sqrt(2))
    assert dipole == expected*sp.eye(3)
    assert all(sphere_average(drive, coordinates) == 0 for drive in coordinates)
    radial_numerical, _ = quad(lambda r: r**4*np.exp(-1.5*r)/np.sqrt(6), 0, np.inf)
    np.testing.assert_allclose(radial_numerical/np.sqrt(3), float(expected), atol=2e-13)
    oscillator_strength = 2*sp.Rational(3, 8)*expected**2
    assert oscillator_strength == sp.Rational(8192, 19683)

    x, y, z = coordinates
    linear = z
    plus, minus = (x+sp.I*y)/sp.sqrt(2), (x-sp.I*y)/sp.sqrt(2)
    for winding, mode in ((0, linear), (1, plus), (-1, minus)):
        generator = -sp.I*(x*sp.diff(mode, y) - y*sp.diff(mode, x))
        assert sp.simplify(generator - winding*mode) == 0
    assert sp.simplify(plus*sp.conjugate(plus) - minus*sp.conjugate(minus)) == 0
    return expected, oscillator_strength


def tetrahedral_phase_read():
    n = sp.Matrix(TETRAHEDRON)
    assert n.T*n == 4*sp.eye(3)
    fields = [
        sp.Matrix([0, 0, 1]),
        sp.Matrix([1, sp.I, 0])/sp.sqrt(2),
        sp.Matrix([1, -sp.I, 0])/sp.sqrt(2),
    ]
    records = [((n*b/2)*(n*b/2).conjugate().T).applyfunc(sp.simplify) for b in fields]
    intensities = sp.ones(4, 1)/4
    assert all(sp.Matrix(record.diagonal()).T.applyfunc(sp.simplify) == intensities for record in records)
    assert records[0].applyfunc(sp.im) == sp.zeros(4)
    assert records[1].applyfunc(sp.im) == -records[2].applyfunc(sp.im)
    assert records[1].applyfunc(sp.im) != sp.zeros(4)
    assert records[1].applyfunc(sp.re) == records[2].applyfunc(sp.re)
    for m, field in zip((0, 1, -1), fields):
        assert (-sp.I*field.conjugate().cross(field)).applyfunc(sp.simplify) == sp.Matrix([0, 0, m])


def check_native_polar_response():
    # Only test the inherited dimensionless polar susceptibility, not its units.
    cell, *_ = stage_ix_model()
    input_ports = np.eye(36)[:, 33:36]
    polarizations = np.array([[0, 0, 1], [1/np.sqrt(2), 1j/np.sqrt(2), 0],
                              [1/np.sqrt(2), -1j/np.sqrt(2), 0]])
    for nu in (0.15+0.3j, 1.3+0.2j, 2.4+0.15j):
        response = np.linalg.solve(nu*np.eye(36)-cell, input_ports)
        tensor = input_ports.T@response
        gain = np.trace(tensor)/3
        np.testing.assert_allclose(tensor, gain*np.eye(3), atol=3e-14)
        np.testing.assert_allclose(response[32], 0, atol=3e-14)
        scaled = (tensor@polarizations.T).T
        axial = (-1j*np.cross(scaled.conj(), scaled)).real
        np.testing.assert_allclose(axial, np.array([[0, 0, 0], [0, 0, 1], [0, 0, -1]])*
                                   abs(gain)**2, atol=3e-14)


def main():
    dipole, strength = hydrogen_dipole()
    tetrahedral_phase_read()
    check_native_polar_response()
    reduced_mass = m_e*m_p/(m_e+m_p)
    coulomb = e**2/(4*np.pi*epsilon_0)
    hartree = reduced_mass*coulomb**2/hbar**2
    transition = 3*hartree/8
    gravity_fraction = G*m_e*m_p/coulomb
    print(f"Hydrogen 1s–2p model transition: {transition/e:.6f} eV, {h*c/transition*1e9:.6f} nm")
    print(f"Reduced-mass dipole matrix element: {float(dipole):.8f} Bohr radii")
    print(f"Oscillator strength (summed over 2p): {float(strength):.8f}")
    print(f"Newtonian-to-electric force ratio for e–p: {gravity_fraction:.6e}")
    print("Linear and both circular polarization probes have identical four-tile intensities.")
    print("Circular probes carry opposite phase wedges. The native polar response preserves this distinction.")
    print("All hydrogen, phase-read, and native response checks passed.")


if __name__ == "__main__":
    main()
