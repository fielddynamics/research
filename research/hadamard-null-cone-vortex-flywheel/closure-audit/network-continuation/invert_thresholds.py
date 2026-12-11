"""Invert the isotropic directional saturation model against the AQUAL flux."""

import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
import sympy as sp


def exact_inverse():
    R, t, y = sp.symbols("R t y", positive=True)
    Q = R / (1 + R)
    clipped_mean = sp.factor((2 * Q + R * sp.diff(Q, R)) / 3)
    survival = sp.factor(sp.diff(clipped_mean, R))
    density = sp.factor(-sp.diff(survival, R))
    assert clipped_mean == R * (2 * R + 3) / (3 * (R + 1)**2)
    assert sp.integrate(density, (R, 0, sp.oo)) == 1
    assert sp.integrate(R * density, (R, 0, sp.oo)) == sp.Rational(2, 3)
    assert sp.simplify(sp.integrate(survival.subs(R, t), (t, 0, R)) - clipped_mean) == 0
    assert sp.simplify(3 / R**2 * sp.integrate(y * clipped_mean.subs(R, y), (y, 0, R)) - Q) == 0
    internal = sp.simplify(sp.integrate((y - t)**2 * density.subs(R, t) / 2, (t, 0, y)))
    assert sp.simplify(sp.diff(internal, y) - (y - clipped_mean.subs(R, y))) == 0
    flux = sp.factor(R - Q)
    energy = sp.simplify(sp.integrate(flux.subs(R, t), (t, 0, R)))
    assert energy == R**2 / 2 - R + sp.log(R + 1)

    # For four tetrahedral directions, the quadratic moment is isotropic but
    # the absolute third moment differs between these two probe directions.
    signs = sp.Matrix([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
    tetra = signs / sp.sqrt(3)
    assert tetra.T * tetra / 4 == sp.eye(3) / 3
    cube_axis = sum(abs(p)**3 for p in tetra[:, 0]) / 4
    tetra_axis = sum(abs(p)**3 for p in tetra * tetra[0, :].T) / 4
    assert sp.simplify(tetra_axis / cube_axis) == 5 * sp.sqrt(3) / 6
    return {
        "threshold_density": str(density), "threshold_survival": str(survival),
        "threshold_density_at_zero": float(density.subs(R, 0)),
        "tetrahedral_cubic_axis_ratio": float(tetra_axis / cube_axis),
        "energy": str(energy), "flux": str(flux),
    }


def threshold_density(t):
    return 2 * (t + 4) / (3 * (1 + t)**4)


def flux_energy(radius):
    def response_at_projection(y):
        return quad(lambda t: (y - t) * threshold_density(t), 0, y, epsabs=1e-13)[0]

    def energy_at_projection(y):
        return quad(lambda t: 0.5 * (y - t)**2 * threshold_density(t), 0, y, epsabs=1e-13)[0]

    flux = 3 * quad(lambda u: u * response_at_projection(radius * u), 0, 1, epsabs=1e-12)[0]
    energy = 3 * quad(lambda u: energy_at_projection(radius * u), 0, 1, epsabs=1e-12)[0]
    return flux, energy


def run_checks():
    result = exact_inverse()
    checks = []
    for radius in np.geomspace(0.001, 10, 13):
        flux, energy = flux_energy(radius)
        target_flux = radius**2 / (1 + radius)
        # Integrate the rational flux independently to avoid subtractive
        # cancellation in R²/2 - R + log(1+R) at small R.
        target_energy = quad(lambda t: t**2 / (1+t), 0, radius, epsabs=1e-13)[0]
        np.testing.assert_allclose([flux, energy], [target_flux, target_energy], rtol=2e-10)
        checks.append({"drive": radius, "flux": flux, "energy": energy})
    result["quadrature"] = checks
    print("Exact threshold density:", result["threshold_density"])
    print("Survival:", result["threshold_survival"], "mean threshold: 2/3")
    print("Four-direction cubic anisotropy, tetrahedral axis / cube axis:", result["tetrahedral_cubic_axis_ratio"])
    print("Nested threshold and orientation quadrature passed at 13 drive magnitudes.")
    Path(__file__).with_name("threshold_results.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    run_checks()
