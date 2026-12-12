#!/usr/bin/env python3
"""Check the native core-current identification and seeded Stage VII transfer."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
import sympy as sp

from verify_face_pairs import TETRAHEDRON, angular_directions, angular_samples, tiles


def load_stage_vii():
    research = Path(__file__).resolve().parents[2]
    path = research / "hadamard-null-cone-vortex-flywheel" / "closure-audit" / "stage_vii.py"
    spec = spec_from_file_location("gfd_stage_vii", path)
    native = module_from_spec(spec)
    spec.loader.exec_module(native)
    return native


def verify_core_geometry():
    samples = angular_samples(angular_directions(tiles(TETRAHEDRON)))
    modes = samples[:, [4, 5, 12, 13, 14]]
    assert modes.rank() == 5
    ones = sp.ones(4, 1)
    for index in range(5):
        array = modes[:, index].reshape(4, 4)
        assert all(array[j, j] == 0 for j in range(4))
        assert (array*ones).is_zero_matrix and (array.T*ones).is_zero_matrix
        assert array.T == (array if index < 2 else -array)
    return modes


def verify_circular_read():
    directions = [sp.Matrix(v) for v in TETRAHEDRON]
    n = sp.Matrix(TETRAHEDRON)
    h = sp.Matrix(sp.symbols("hx hy hz", real=True))
    norm_sq = h.dot(h)
    real_record = n*(sp.eye(3) - h*h.T)*n.T/2
    pair_types = {
        (i, j): next(k for k in range(3) if n[i, k] == n[j, k])
        for i in range(4) for j in range(4) if i != j
    }
    averages = [
        sum(real_record[i, j] for (i, j), k in pair_types.items() if k == axis)/4
        for axis in range(3)
    ]
    mean = sum(averages)/3
    even = sp.Matrix(4, 4, lambda i, j: 0 if i == j else averages[pair_types[i, j]] - mean)
    odd = sp.Matrix(4, 4, lambda i, j: directions[i].cross(directions[j]).dot(h)/2)
    ones = sp.ones(4, 1)
    assert (even*ones).applyfunc(sp.simplify).is_zero_matrix and (odd*ones).is_zero_matrix
    assert even == even.T and odd == -odd.T
    for (i, j), k in pair_types.items():
        assert sp.expand(even[i, j] - (norm_sq/3 - h[k]**2)) == 0
    squared_even = sum(entry**2 for entry in even)
    squared_odd = sum(entry**2 for entry in odd)
    assert sp.expand(squared_even - 4*(sum(v**4 for v in h) - norm_sq**2/3)) == 0
    assert sp.expand(squared_odd - 8*norm_sq) == 0


def verify_invariant_block(native, modes):
    # Stage VII orders the same signs differently from the previous face-pair check.
    index = [TETRAHEDRON.index(tuple(row)) for row in native.S]
    current_basis = sp.zeros(33, 10)
    for (side, i, j), row in native.outer.items():
        current_basis[row, 5*side:5*(side + 1)] = modes[4*index[i] + index[j], :]

    def exact(matrix):
        return sp.Matrix(matrix).applyfunc(lambda value: sp.Rational(str(float(value))))

    local, read = exact(native.H0), exact(native.V)
    parity = sp.diag(1, 1, -1, -1, -1)
    reduced_read = sp.BlockMatrix([[sp.zeros(5), -parity/2], [-parity/2, sp.zeros(5)]]).as_explicit()
    assert local*current_basis == current_basis
    assert read*current_basis == current_basis*reduced_read
    modes_a = current_basis[:, :5]
    orthogonal_a = sp.Matrix.hstack(*sp.GramSchmidt([modes_a[:, j] for j in range(5)], True))
    return local, read, np.array(orthogonal_a, dtype=complex)


def winding_background(native, local, read, orientation):
    """Construct the existing g=1 circular carrier for a given orientation."""
    q = sp.Matrix(native.S)*orientation/4
    unscaled = sp.zeros(33, 1)
    for (_, i, j), row in native.outer.items():
        unscaled[row] = q[i]/3 + q[j]
    for (_, i), row in native.inner.items():
        unscaled[row] = -sp.Rational(4, 15)*q[i]
    omega = sp.Rational(11, 10)
    assert ((local + read)*unscaled - omega*unscaled).applyfunc(sp.simplify).is_zero_matrix
    quadratic_read = sp.simplify((unscaled.conjugate().T*read*unscaled)[0]/2)
    assert quadratic_read > 0
    chi = sp.Rational(59, 308)
    scale = sp.sqrt(chi/quadratic_read)
    background = np.array(unscaled*scale, dtype=complex)[:, 0]
    np.testing.assert_allclose(native.gain(np.vdot(background, native.V@background).real/2),
                               1, atol=2e-14)
    return background, float(omega)


def verify_native_evolution(native, mode_basis, background, omega):
    time = np.pi
    outer_b = [row for (side, _, _), row in native.outer.items() if side == 1]
    parity = np.array([1, 1, -1, -1, -1])
    amplitude = 0.3

    def evolve(initial):
        result = solve_ivp(lambda _, state: native.rhs(state), (0, time), initial, method="DOP853",
                           rtol=2e-11, atol=2e-13)
        assert result.success
        return result.y[:, -1]

    for mode_number, mode_a in enumerate(mode_basis.T):
        empty = evolve(amplitude*mode_a)
        np.testing.assert_allclose(empty, amplitude*np.exp(-1j*time)*mode_a, atol=2e-10)
        combined = evolve(background + amplitude*mode_a)
        dark = combined - np.exp(-1j*omega*time)*background
        expected = np.zeros(33, dtype=complex)
        for (side, i, j), row in native.outer.items():
            if side == 1:
                expected[row] = amplitude*np.exp(-1j*time)*1j*parity[mode_number]*mode_a[native.outer[0, i, j]]
        np.testing.assert_allclose(dark, expected, atol=2e-10)
        np.testing.assert_allclose(np.linalg.norm(dark[outer_b])**2/amplitude**2, 1, atol=2e-10)


def main():
    modes = verify_core_geometry()
    verify_circular_read()
    native = load_stage_vii()
    local, read, mode_basis = verify_invariant_block(native, modes)
    axis = sp.Matrix([1, sp.I, 0])
    diagonal = sp.Matrix([1, -1, 0])/sp.sqrt(2) + sp.I*sp.Matrix([1, 1, -2])/sp.sqrt(6)
    for direction in (axis, diagonal):
        background, omega = winding_background(native, local, read, direction)
        if direction == axis:
            np.testing.assert_allclose(background, native.branch(1)["p"], atol=3e-14)
        verify_native_evolution(native, mode_basis, background, omega)
    print("Exact match: five dark angular patterns = balanced core-current space (E + T1).")
    print("Exact circular read: E records 1/3 - h_k^2; T1 is the chirality cross-product read.")
    print("Exact Stage VII block: local I, cross read -tau/2, no added Origin states.")
    print("Full 33-amplitude integration: empty control transfers zero.")
    print("Axis and body-diagonal winding backgrounds each transfer all five modes.")


if __name__ == "__main__":
    main()
