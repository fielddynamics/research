#!/usr/bin/env python3
"""Test a paired-detuning Origin for the native five dark angular modes."""

import numpy as np
from scipy.linalg import expm
import sympy as sp

from verify_face_pairs import (
    TETRAHEDRON, angular_directions, angular_samples, tile_hopping, tiles,
)


def verify_reduced_block():
    detuning = sp.symbols("Delta", positive=True)
    probe = sp.symbols("nu")
    coupling = sp.sqrt((detuning + 1)/2)
    for sign in (1, -1):
        contact = coupling*sp.Matrix([[1, 1], [sign, -sign]])
        origin = sp.diag(detuning, -detuning)
        zero = sp.zeros(2)
        generator = zero.row_join(contact).col_join(contact.T.row_join(origin))
        expected = (probe**2 - 1)*(probe**2 - (detuning + 1)**2)
        assert sp.expand(generator.charpoly(probe).as_expr() - expected) == 0
        assert generator[1, 0] == 0 and sp.simplify((generator**2)[1, 0]) == 0
        assert sp.simplify((generator**3)[1, 0] - 2*sign*coupling**2*detuning) == 0
        response = contact*(probe*sp.eye(2) - origin).inv()*contact.T
        reversal = sp.Matrix([[0, sign], [sign, 0]])
        derived = 2*coupling**2*(probe*sp.eye(2) + detuning*reversal)/(probe**2 - detuning**2)
        assert (response - derived).applyfunc(sp.simplify).is_zero_matrix
        for parity in (1, -1):
            pole = -sign*parity
            vector = sp.Matrix([1, parity])
            residual = (probe*sp.eye(2) - response).subs(probe, pole)*vector
            assert residual.applyfunc(sp.simplify).is_zero_matrix
        # One shared direction leaves an uncoupled chamber parity at zero.
        single = contact[:, :1]
        one_pole = zero.row_join(single).col_join(single.T.row_join(sp.Matrix([[detuning]])))
        assert one_pole.det() == 0
        # Chamber residue at the lower pole in the positive-detuning block.
        bright = sp.Matrix([[0, sp.sqrt(2)*coupling], [sp.sqrt(2)*coupling, detuning]])
        low_projector = ((detuning + 1)*sp.eye(2) - bright)/(detuning + 2)
        assert sp.simplify(low_projector[0, 0] - (detuning + 1)/(detuning + 2)) == 0


def native_cell():
    a = tiles(TETRAHEDRON)
    b = tiles([tuple(-coordinate for coordinate in point) for point in TETRAHEDRON])
    chamber = tile_hopping(a, a)
    discarded_cross = tile_hopping(a, b)
    angular = angular_samples(angular_directions(a))
    dark = angular[:, [4, 5, 12, 13, 14]]
    basis = sp.Matrix.hstack(*sp.GramSchmidt([dark[:, j] for j in range(5)], True))
    parity = sp.diag(1, 1, -1, -1, -1)
    assert (basis.T*basis - sp.eye(5)).applyfunc(sp.simplify).is_zero_matrix
    assert chamber*basis == basis
    assert discarded_cross*basis == -basis*parity

    # Preserve Stage IX's ordinary common and polar Origin couplings.
    central_a = sp.zeros(16, 4)
    central_b = sp.zeros(16, 4)
    for j, normal in enumerate(TETRAHEDRON):
        central_a[5*j, :] = sp.Matrix([[-1, *normal]])
        central_b[5*j, :] = sp.Matrix([[-1, *(-v for v in normal)]])
    assert (central_a.T*basis).is_zero_matrix and (central_b.T*basis).is_zero_matrix
    entries = chamber, discarded_cross, basis, parity, central_a, central_b
    return tuple(np.array(entry, dtype=float) for entry in entries)


def full_generator(chamber, basis, parity, central_a, central_b, detuning, *, weight=None):
    """Embed the proposed ten Origin directions with no direct chamber hops."""
    generator = np.zeros((46, 46))
    a, b = slice(0, 16), slice(16, 32)
    old, upper, lower = slice(32, 36), slice(36, 41), slice(41, 46)

    def connect(left, right, block):
        generator[left, right] = block
        generator[right, left] = block.T

    generator[a, a] = chamber - np.eye(16)
    generator[b, b] = chamber - np.eye(16)
    generator[old, old] = -np.eye(4)
    generator[upper, upper] = detuning*np.eye(5)
    generator[lower, lower] = -detuning*np.eye(5)
    connect(a, old, central_a)
    connect(b, old, central_b)
    contact = basis if weight is None else basis@weight
    contact = np.sqrt((detuning + 1)/2)*contact
    connect(a, upper, contact)
    connect(a, lower, contact)
    connect(b, upper, contact@parity)
    connect(b, lower, -contact@parity)
    assert not generator[a, b].any()
    return generator


def verify_embedded_transfer():
    chamber, cross, basis, parity, central_a, central_b = native_cell()
    initial = np.vstack([basis, np.zeros((30, 5))])
    control = full_generator(chamber, basis, parity, central_a, central_b, detuning=18)
    control[:32, 36:] = control[36:, :32] = 0
    np.testing.assert_allclose(expm(-1j*control*np.pi/2)@initial, initial, atol=2e-13)

    direct = np.block([[chamber - np.eye(16), cross], [cross, chamber - np.eye(16)]])
    direct_at_exchange = expm(-1j*direct*np.pi/2)@initial[:32]
    expected = np.vstack([np.zeros((16, 5)), 1j*basis@parity])
    np.testing.assert_allclose(direct_at_exchange, expected, atol=2e-13)
    print("Original four-port control: all five modes stay in TetA.")
    print("detuning    TetB at pi/2     Origin at pi/2     peak Origin")
    for detuning in (2, 18, 98):
        h = full_generator(chamber, basis, parity, central_a, central_b, detuning)
        transferred = expm(-1j*h*np.pi/2)@initial
        np.testing.assert_allclose(transferred[:32], direct_at_exchange, atol=4e-13)
        np.testing.assert_allclose(transferred[32:], 0, atol=4e-13)
        peak_time = np.pi/(detuning + 2)
        at_peak = expm(-1j*h*peak_time)@initial
        peak = 4*(detuning + 1)/(detuning + 2)**2
        np.testing.assert_allclose(np.sum(abs(at_peak[32:])**2, axis=0), peak, atol=2e-13)
        share = np.sum(abs(transferred[16:32, 0])**2)
        origin = np.sum(abs(transferred[32:, 0])**2)
        print(f"{detuning:8}    {share:12.9f}    {origin:15.3g}    {peak:11.6%}")

    # Exact pole matching is not the same as exact transfer at a specified time.
    detuning = 20
    h = full_generator(chamber, basis, parity, central_a, central_b, detuning)
    measured = expm(-1j*h*np.pi/2)@initial
    np.testing.assert_allclose(np.sum(abs(measured[16:32])**2, axis=0),
                               (detuning/(detuning + 2))**2, atol=2e-13)
    print("At detuning 20 the poles match, but the time-pi/2 chamber transfer is incomplete.")


if __name__ == "__main__":
    verify_reduced_block()
    print("Exact response, poles and cubic short-time transfer verified.")
    verify_embedded_transfer()
