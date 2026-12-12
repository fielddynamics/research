#!/usr/bin/env python3
"""Test whether the published neutral-ring energy can start a ring from zero."""

import numpy as np
from scipy.integrate import solve_ivp
import sympy as sp

from verify_face_pairs import TETRAHEDRON


HOPPING, INVENTORY_GAIN, ALIGNMENT = 0.4, 0.5, 0.9
N_PLUS = (2 + np.sqrt(1 - 3*0.2))/3


def matter_projections(time):
    # Precess the prescribed matter polarization to test even a changing load.
    tangent = np.array([0, np.cos(time), np.sin(time)])
    polarization = np.sqrt(N_PLUS/2)*(np.array([1, 0, 0]) + 1j*tangent)
    signs = np.array(TETRAHEDRON)
    return np.array([(signs[np.arange(4) != i] + signs[i]/3)@polarization for i in range(4)])


def generator(ring, load):
    inventory = np.vdot(load, load).real
    return (HOPPING*np.ones((3, 3))
            + (np.vdot(ring, ring).real - INVENTORY_GAIN*inventory + ALIGNMENT*inventory)*np.eye(3)
            - ALIGNMENT*np.outer(load, load.conj()))


def verify_exact_symmetry():
    # Check the norm derivative with independent real and imaginary components.
    a, b, c, d = (sp.Matrix(sp.symbols(name, real=True))
                  for name in ("a0:3", "b0:3", "c0:3", "d0:3"))
    w = a + sp.I*b
    v = c + sp.I*d
    h, g, zeta = sp.symbols("h g zeta", positive=True)
    inventory = (v.conjugate().T*v)[0]
    norm = (w.conjugate().T*w)[0]
    operator = h*sp.ones(3) + (norm - g*inventory + zeta*inventory)*sp.eye(3) - zeta*v*v.conjugate().T
    assert operator.H == operator
    derivative = 2*sp.re((-sp.I*w.conjugate().T*operator*w)[0])
    assert sp.simplify(derivative.expand(complex=True)) == 0


def verify_numerical():
    load = matter_projections(0)
    np.testing.assert_allclose(load.sum(axis=1), 0, atol=2e-15)
    state = np.sqrt(INVENTORY_GAIN)*load
    for row, source in zip(state, load):
        np.testing.assert_allclose(generator(row, source)@row, 0, atol=2e-14)
        directed = np.array([2*HOPPING*np.imag(row[j].conj()*row[(j+1) % 3]) for j in range(3)])
        np.testing.assert_allclose(abs(directed), [4*HOPPING*INVENTORY_GAIN*N_PLUS/3]*3, atol=2e-14)
        t = np.vdot(source, source).real
        eigenvalues = np.linalg.eigvalsh(generator(np.zeros(3), source))
        np.testing.assert_allclose(
            eigenvalues, [-INVENTORY_GAIN*t, (ALIGNMENT-INVENTORY_GAIN)*t,
                          3*HOPPING+(ALIGNMENT-INVENTORY_GAIN)*t], atol=2e-14
        )

    def evolve(initial):
        def rhs(time, flat):
            rings = flat.reshape(4, 3)
            return np.concatenate([-1j*generator(ring, v)@ring
                                   for ring, v in zip(rings, matter_projections(time))])

        out = solve_ivp(rhs, (0, 10), initial.reshape(-1), method="DOP853",
                        t_eval=np.linspace(0, 10, 81), atol=1e-12, rtol=1e-11)
        assert out.success
        return out.y.T.reshape(-1, 4, 3)

    np.testing.assert_allclose(evolve(np.zeros_like(state)), 0, atol=1e-14)
    seeded = 0.05*state
    result = evolve(seeded)
    initial_norms = np.sum(abs(seeded)**2, axis=1)
    np.testing.assert_allclose(np.sum(abs(result)**2, axis=2),
                               np.broadcast_to(initial_norms, (81, 4)), atol=2e-12)
    print(f"Published stationary ring current magnitude: {4*HOPPING*INVENTORY_GAIN*N_PLUS/3:.6f}.")
    print("Under a rotating matter load, zero rings stay empty and all seeded ring norms are constant.")


if __name__ == "__main__":
    verify_exact_symmetry()
    verify_numerical()
    print("Exact norm conservation and original ring-response checks passed.")
