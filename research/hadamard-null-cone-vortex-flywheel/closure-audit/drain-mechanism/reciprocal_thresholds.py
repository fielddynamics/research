"""Check the distinction between a mode DOS and a reciprocal threshold law."""

import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
import sympy as sp


def analytic_checks():
    K, x = sp.symbols("K x", positive=True)
    correction = sp.integrate(1, (K, 0, x)) + sp.integrate(x/K, (K, x, 1))
    assert sp.simplify(correction - x*(1-sp.log(x))) == 0
    t = K**sp.Rational(2, 3)
    strength = sp.Rational(2, 3)*K**sp.Rational(-1, 3)
    assert sp.simplify(strength/sp.diff(t, K)) == 1
    assert sp.integrate(strength, (K, 0, 1)) == 1

    # A real locked amplitude a and a circular polar triplet b satisfy
    # N-C=a². The maximum read at these invariants is sqrt(N²-C²).
    a = sp.symbols("a", positive=True)
    pmax = a*sp.sqrt(2-a*a)
    density_real_a = sp.limit(1/sp.diff(pmax, a), a, 0, dir="+")
    density_complex_a_slope = sp.limit(2*a/sp.diff(pmax, a)/pmax, a, 0, dir="+")
    assert density_real_a == 1/sp.sqrt(2) and density_complex_a_slope == 1
    return {"constant_read_surface_correction": str(sp.factor(correction)),
            "normalized_read_coupling_power": 1/3, "normalized_threshold_power": 2/3,
            "phase_locked_real_density_at_zero": float(density_real_a),
            "complex_amplitude_density_slope_at_zero": float(density_complex_a_slope)}


def orientation_energy(radius, amplitude_density):
    def per_projection(y):
        stop = y / np.sqrt(1+np.sqrt(1-y*y))  # inverse of u sqrt(2-u²)
        return quad(lambda u: 0.5*(y-u*np.sqrt(2-u*u))**2*amplitude_density(u),
                    0, stop, epsabs=1e-22)[0]

    return 3*quad(lambda mu: per_projection(radius * mu), 0, 1, epsabs=1e-22)[0]


if __name__ == "__main__":
    summary = analytic_checks()
    tests = []
    for radius in (0.02, 0.01, 0.005, 0.0025):
        energy_real = orientation_energy(radius, lambda u: 1.)
        energy_complex = orientation_energy(radius, lambda u: 2*u)
        tests.append({"drive": radius, "locked_real_energy_over_cubed_drive": energy_real/radius**3,
                      "unlocked_complex_energy_over_fourth_power_drive": energy_complex/radius**4})
    assert abs(tests[-1]["locked_real_energy_over_cubed_drive"] - 1/(8*np.sqrt(2))) < 1e-6
    assert abs(tests[-1]["unlocked_complex_energy_over_fourth_power_drive"] - 1/40) < 1e-6
    summary["quadrature"] = tests
    print(summary)
    Path(__file__).with_name("threshold_consistency.json").write_text(json.dumps(summary,indent=2)+"\n")
