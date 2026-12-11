"""Closed-form and independently integrated AQUAL boundary spectra."""

import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import hyp2f1


def field_at_radius(radius):
    """Return x where x*mu(x)=1/radius**2, with radius in transition units."""
    radius = np.asarray(radius, dtype=float)
    if np.any(~np.isfinite(radius)) or np.any(radius <= 0):
        raise ValueError("radius must be finite and positive")
    flux = radius**-2
    return (flux + np.hypot(flux, 2/radius))/2


def parameters(degree):
    if not isinstance(degree, int) or degree < 1:
        raise ValueError("the decaying response requires an integer degree >= 1")
    kappa = np.sqrt(degree*(degree + 1)/2)
    return kappa, kappa + degree/2, kappa - (degree + 1)/2, 1 + 2*kappa


def normalized_response(degree, share):
    """Evaluate Y = R*Lambda/mu using the Pfaff form on 0 <= share <= 1."""
    kappa, a, b, c = parameters(degree)
    z = np.asarray(share, dtype=float)
    if np.any(~np.isfinite(z)) or np.any((z < 0) | (z > 1)):
        raise ValueError("the constitutive share must lie in [0, 1]")
    if degree == 1:
        return np.full_like(z, 2.0)
    h = hyp2f1(c - a, b, c, z)
    derivative = ((c - a)*b/c) * hyp2f1(c - a + 1, b + 1, c + 1, z)
    return 2*kappa - 2*b*z + 2*z*(1 - z)*(derivative/h)


def share_from_quadrupole_ratio(ratio):
    """Invert Lambda_2/Lambda_1 for a finite nonzero spherical background."""
    if not 1.5 < ratio < np.sqrt(3):
        raise ValueError("a finite nonzero field requires 3/2 < ratio < sqrt(3)")
    return brentq(lambda z: normalized_response(2, z)/2 - ratio, 0, 1, xtol=1e-14)


def verify_symbolic():
    """Reduce the radial operator to the Gauss equation with z=-x."""
    x, r, k = sp.symbols("x r k", positive=True)
    ell = sp.symbols("l", positive=True, integer=True)
    v = sp.Function("v")(x)
    mu = x/(1 + x)
    coefficient = sp.diff(x*mu, x)
    radius = sp.sqrt(1 + x)/x
    u = x**k*v
    # A second derivative with respect to radius, expressed in x.
    d_dr = lambda f: sp.diff(f, x)/sp.diff(radius, x)
    radial = d_dr(radius**2*coefficient*d_dr(u)) - 2*k**2*mu*u
    standard = (
        sp.diff(u, x, 2)
        + (1/x - 1/(2*(1 + x)))*sp.diff(u, x)
        - k**2*(x + 2)/(2*x**2*(1 + x))*u
    )
    assert sp.simplify(radial - radius**2*coefficient*d_dr(x)**2*standard) == 0
    transformed = (
        x*(1 + x)*sp.diff(v, x, 2)
        + (1 + 2*k + (sp.Rational(1, 2) + 2*k)*x)*sp.diff(v, x)
        + k*(k - 1)*v/2
    )
    assert sp.simplify(x*(1 + x)*standard/x**k - transformed) == 0
    a = k + ell/2
    b = k - (ell + 1)/2
    assert sp.simplify(a + b - (2*k - sp.Rational(1, 2))) == 0
    assert sp.expand(a*b - k*(k - 1)/2 - (2*k**2 - ell**2 - ell)/4) == 0
    assert sp.simplify((2*k - 2*b) - (ell + 1)) == 0
    assert sp.simplify(-r*coefficient*(-2*x*mu/(r*coefficient))/mu - 2*x) == 0


def integrate_reference(degree, radii):
    """Solve the original radial slope equation in log radius."""
    angular = degree*(degree + 1)

    def slope_rhs(log_radius, slope):
        x = field_at_radius(np.exp(log_radius))
        share = x/(1 + x)
        A = x*(x + 2)/(1 + x)**2
        dlog_A = (2/(1 + x)**3)*(-2*x*share/A)/A
        return slope**2 - (1 + dlog_A)*slope - angular*share/A

    solution = solve_ivp(
        slope_rhs, (np.log(1e8), np.log(radii[0])), [np.sqrt(angular/2)],
        t_eval=np.log(radii[::-1]), method="DOP853", rtol=2e-12, atol=2e-13,
    )
    if not solution.success:
        raise RuntimeError(solution.message)
    x = field_at_radius(radii)
    return (x + 2)/(x + 1)*solution.y[0, ::-1]


def euler_reference(degree, x):
    """Evaluate the log derivative by high-precision Euler integrals."""
    with mp.workdps(65):
        k = mp.sqrt(mp.mpf(degree*(degree + 1))/2)
        a, b, c = k + mp.mpf(degree)/2, k - mp.mpf(degree + 1)/2, 1 + 2*k
        x = mp.mpf(str(x))

        def weight(t):
            return t**(b - 1)*(1 - t)**(c - b - 1)*(1 + x*t)**(-a)

        grid = [mp.mpf(0), mp.mpf("0.01"), mp.mpf("0.5"), mp.mpf(1)]
        integral = mp.quad(weight, grid)
        first = mp.quad(lambda t: weight(t)*t/(1 + x*t), grid)
        return float(2*k - 2*x*a*first/integral)


def verify_numerical():
    radii = np.geomspace(1e-3, 1e4, 141)
    x = field_at_radius(radii)
    share = x/(1 + x)
    endpoints = {}
    errors = {}
    for degree in range(1, 13):
        exact = normalized_response(degree, share)
        integrated = integrate_reference(degree, radii)
        np.testing.assert_allclose(exact, integrated, rtol=5e-10, atol=2e-10)
        near, far = normalized_response(degree, [1.0, 0.0])
        np.testing.assert_allclose([near, far], [degree + 1, np.sqrt(2*degree*(degree + 1))])
        if degree > 1:
            assert np.all(np.diff(exact) > 0)
            assert np.all(exact > near) and np.all(exact < far)
        errors[str(degree)] = float(np.max(np.abs(exact - integrated)))
        endpoints[str(degree)] = [float(near), float(far)]

    quadrature_errors = []
    for degree in (2, 4, 8):
        for drive in (0.01, 1.0, 100.0):
            exact = normalized_response(degree, drive/(1 + drive))
            integrated = euler_reference(degree, drive)
            np.testing.assert_allclose(exact, integrated, rtol=3e-12, atol=1e-12)
            quadrature_errors.append(abs(float(exact) - integrated))
    ratios = normalized_response(2, share)/2
    recovered_share = np.array([share_from_quadrupole_ratio(ratio) for ratio in ratios])
    np.testing.assert_allclose(recovered_share, share, rtol=5e-10, atol=2e-13)
    reference_share = (np.sqrt(5) - 1)/2
    return {
        "ode_comparisons": int(12*len(radii)),
        "degrees": [1, 12],
        "radii_in_transition_units": [float(radii[0]), float(radii[-1])],
        "maximum_absolute_ode_difference": max(errors.values()),
        "maximum_ode_difference_by_degree": errors,
        "euler_quadrature_comparisons": len(quadrature_errors),
        "maximum_absolute_euler_difference": max(quadrature_errors),
        "quadrupole_inversion_comparisons": len(ratios),
        "maximum_absolute_share_inversion_error": float(np.max(np.abs(share - recovered_share))),
        "limits_near_far": endpoints,
        "quadrupole_to_dipole_at_transition_radius": float(normalized_response(2, reference_share)/2),
    }


def plot_spectrum(output_directory):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    radius = np.geomspace(1e-2, 1e2, 501)
    drive = field_at_radius(radius)
    share = drive/(1 + drive)
    colors = ["#172554", "#0369a1", "#0f766e", "#b45309", "#9333a3"]
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.6), layout="constrained")
    for degree, color in zip((1, 2, 3, 4, 5), colors):
        mode = normalized_response(degree, share)
        axes[0].semilogx(radius, mode/(degree + 1), color=color, lw=2, label=rf"$\ell={degree}$")
    axes[0].axvline(1, color="#94a3b8", lw=1, ls=":")
    axes[0].set(title="Multipole response", xlabel=r"Radius $R/R_*$", ylabel=r"$R\Lambda_\ell/[\mu(\ell+1)]$")
    axes[0].legend(frameon=False, loc="upper left", ncols=2)

    mu = np.linspace(0, 1, 301)
    axes[1].plot(mu, normalized_response(2, mu)/2, color=colors[1], lw=2.5)
    axes[1].scatter([0, 1], [np.sqrt(3), 1.5], color=colors[1], s=18, zorder=3)
    axes[1].set(title="Quadrupole calibration", xlabel=r"Local share $\mu$", ylabel=r"$\Lambda_2/\Lambda_1$")
    for ax in axes:
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(alpha=0.18)
    fig.savefig(output_directory / "spherical-spectrum.pdf", metadata={"CreationDate": None})
    fig.savefig(output_directory / "spherical-spectrum.png", dpi=220)
    plt.close(fig)


if __name__ == "__main__":
    verify_symbolic()
    print(json.dumps(verify_numerical(), indent=2))
    plot_spectrum(Path(__file__).resolve().parent / "figures")
