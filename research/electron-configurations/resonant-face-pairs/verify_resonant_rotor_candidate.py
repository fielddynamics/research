#!/usr/bin/env python3
"""Test an internal phase reservoir in the native Stage VII resonance."""

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh
from scipy.optimize import minimize_scalar
import sympy as sp

from verify_native_helium_exchange import native


def native_slice():
    energies, eigenvectors = eigh(native.R @ native.A @ native.Ri)
    chamber_a = np.r_[0:12, 24:28]
    chamber_b = np.r_[12:24, 28:32]
    vectors = np.zeros((len(native.H0), 4))
    for offset, direction in enumerate(np.eye(3)[:2]):
        triplet = np.sqrt(2) * native.embed(direction).real @ native.Ri @ eigenvectors
        vectors[chamber_a, 2*offset] = triplet[chamber_a, 0]
        vectors[chamber_b, 2*offset + 1] = triplet[chamber_b, -1]
    np.testing.assert_allclose(vectors.T @ vectors, np.eye(4), atol=2e-14)
    np.testing.assert_allclose(native.H0 @ vectors, vectors*energies[[0, -1, 0, -1]],
                               atol=2e-14)
    overlap = vectors.T @ native.V @ vectors
    carrier = overlap[0, 1]
    expected = np.kron(np.eye(2), np.array([[0., carrier], [carrier, 0.]]))
    np.testing.assert_allclose(overlap, expected, atol=2e-14)
    return energies[-1] - energies[0], carrier, vectors


def test_native_dynamics(detuning, carrier, vectors):
    gamma = carrier**2 / native.CHI  # t=1 in the inherited finite-capacity law
    prepared = np.array([1., 1., 1., -1j])/2  # A, B, V, U
    x, y = prepared[[0, 2]].conj() * prepared[[1, 3]]
    paired_flux = 2*gamma*np.imag(x*y.conjugate())
    expected = paired_flux*np.array([1., -1., -1., 1.])
    period = 2*np.pi/detuning
    assert paired_flux > 1
    errors = []
    for scale in (0.04, 0.025, 0.016):
        initial = scale * (vectors @ prepared)
        evolved = solve_ivp(lambda _, state: native.rhs(state), (0., period), initial,
                            t_eval=[period], method="DOP853", rtol=2e-12, atol=2e-15)
        assert evolved.success
        final = evolved.y[:, -1]
        selected = vectors.T @ final
        fluxes = (abs(selected)**2 - abs(scale*prepared)**2)/(period*scale**4)
        errors.append(np.max(abs(fluxes - expected)))
        print(f"Scale {scale:.3f}, opposite transfers per scaled time: "
              + ", ".join(f"{flux:+.6f}" for flux in fluxes))
    assert errors[2] < errors[1] < errors[0] and errors[2] < 0.02
    print(f"Native detuning {detuning:.8f}, overlap {carrier:.8f}, Γ={gamma:.8f}, "
          f"averaged flux magnitude {paired_flux:.8f}.")
    return gamma


def test_charge_curvature(gamma, carrier):
    # The angular energy is smallest at the opposing phase. At fixed common
    # imbalance σ the relaxed occupations share a common fractional imbalance.
    matter, reservoir, sigma = sp.symbols("M R sigma", positive=True)
    m = matter*sigma/(matter - reservoir)
    p = -reservoir*sigma/(matter - reservoir)
    common_factor_squared = 1 - 4*sigma**2/(matter-reservoir)**2
    assert sp.simplify(m + p - sigma) == 0
    assert sp.simplify(m/matter + p/reservoir) == 0
    assert sp.simplify(matter**2/4 - m*m - matter**2*common_factor_squared/4) == 0
    assert sp.simplify(reservoir**2/4 - p*p - reservoir**2*common_factor_squared/4) == 0
    assert sp.simplify((matter-reservoir)**2*common_factor_squared/4
                       - (matter-reservoir)**2/4 + sigma**2) == 0

    for matter_norm, reservoir_norm in ((0.7, 0.3), (0.3, 0.7), (0.55, 0.45)):
        for imbalance in (0.005, 0.02):
            lower = max(-matter_norm/2, imbalance-reservoir_norm/2)
            upper = min(matter_norm/2, imbalance+reservoir_norm/2)

            def energy(variable):
                matter_amp = np.sqrt(matter_norm**2/4 - variable**2)
                reservoir_amp = np.sqrt(reservoir_norm**2/4 - (imbalance-variable)**2)
                return gamma*(matter_amp-reservoir_amp)**2

            optimum = minimize_scalar(energy, bounds=(lower, upper), method="bounded")
            assert optimum.success
            expected = gamma*((matter_norm-reservoir_norm)**2/4 - imbalance**2)
            np.testing.assert_allclose(optimum.fun, expected, atol=3e-11, rtol=0)
    print(f"Relaxed native reservoir charge curvature d²H/dQ² = {-gamma/2:.8f}.")

    def averaged_saturation(amplitude):
        def saturated(phase):
            overlap = abs(carrier)*amplitude*np.cos(phase)
            return 4*(overlap - native.CHI*np.log1p(overlap/native.CHI))
        return (2/np.pi)*quad(saturated, 0, np.pi/2, epsabs=2e-14)[0]

    for amplitude in (0.02, 0.1, 0.25):
        charge = amplitude/10
        displaced = np.sqrt(amplitude**2 - charge**2/4)
        assert averaged_saturation(displaced) < averaged_saturation(amplitude)
    print("Averaging the full saturation on the frozen carrier orbit retains the negative sign.")


if __name__ == "__main__":
    detuning, carrier, vectors = native_slice()
    test_charge_curvature(test_native_dynamics(detuning, carrier, vectors), carrier)
