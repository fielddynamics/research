#!/usr/bin/env python3
"""Check the harmonic atlas and the forced second-order quadrupole."""

import numpy as np
import sympy as sp
from scipy.integrate import solve_bvp


def harmonic_atlas(x, y, z):
    """Representatives of the real solid harmonics, in Cartesian coordinates."""
    r2 = x*x + y*y + z*z
    return [
        (r"$s$", 0, 1),
        (r"$p_z$", 1, z),
        (r"$p_x$", 1, x),
        (r"$p_y$", 1, y),
        (r"$d_{z^2}$", 2, 3*z*z - r2),
        (r"$d_{x^2-y^2}$", 2, x*x - y*y),
        (r"$d_{xy}$", 2, 2*x*y),
        (r"$f_{z^3}$", 3, z*(5*z*z - 3*r2)),
        (r"$f_{xyz}$", 3, x*y*z),
        (r"$g$ · cubic invariant", 4, x**4 + y**4 + z**4 - 3*r2**2/5),
    ]


def drive(r):
    return (r**-2 + np.hypot(r**-2, 2/r))/2


def quadrupole_source(x, r):
    polynomial = 3*x**4 + 26*x**3 + 56*x**2 + 48*x + 16
    return -4*x**2*polynomial/(3*r*(1 + x)**2*(x + 2)**4)


def quadrupole_on_annulus(r_inner, r_outer, samples=300):
    """Solve the driven l=2 equation at zero second-order boundary trace."""
    grid = np.geomspace(r_inner, r_outer, samples)

    def ode(r, state):
        x = drive(r)
        mu = x/(1 + x)
        radial = x*(x + 2)/(1 + x)**2
        w, flux = state
        return np.array([flux/(r*r*radial), 6*mu*w + quadrupole_source(x, r)])

    def boundary(inner, outer):
        return np.array([inner[0], outer[0]])

    result = solve_bvp(ode, boundary, grid, np.zeros((2, samples)), tol=1e-9)
    if not result.success:
        raise RuntimeError(result.message)
    return grid, result.sol(grid)[0]


def main():
    checks = 0

    def check(name, condition):
        nonlocal checks
        if not condition:
            raise SystemExit(f"FAIL {name}")
        checks += 1
        print(f"PASS {name}")

    a, b, c = sp.symbols("a b c")
    r2 = a*a + b*b + c*c
    atlas = harmonic_atlas(a, b, c)
    for label, degree, shape in atlas:
        shape = sp.sympify(shape)
        laplacian = sp.expand(sum(sp.diff(shape, v, 2) for v in (a, b, c)))
        check(label, laplacian == 0
              and sp.Poly(shape, a, b, c).total_degree() == degree)
    xyz = a*b*c
    check("tetrahedral degree-three invariant flips under parity", xyz.subs(c, -c) == -xyz
          and xyz.subs({a: -a, b: -b}, simultaneous=True) == xyz)
    cubic = a**4 + b**4 + c**4 - sp.Rational(3, 5)*r2**2
    check("cubic degree-four invariant preserves every sign flip and interchange",
          cubic.subs(a, -a) == cubic
          and sp.expand(cubic.subs({a: b, b: c, c: a}, simultaneous=True) - cubic) == 0
          and sp.expand(cubic.subs({a: b, b: a}, simultaneous=True) - cubic) == 0)
    corner = {a: 1/sp.sqrt(3), b: 1/sp.sqrt(3), c: 1/sp.sqrt(3)}
    check("tetrahedral corner directions attain the xyz peak magnitude",
          sp.simplify(xyz.subs(corner)**2 - sp.Rational(1, 27)) == 0)
    check("cubic sign contrast between coordinate axes and both tetrahedra",
          cubic.subs({a: 1, b: 0, c: 0}) == sp.Rational(2, 5)
          and cubic.subs(corner) == sp.Rational(-4, 15))

    x = sp.symbols("x", positive=True)
    r = sp.sqrt(1 + x)/x
    mu = x/(1 + x)
    A = sp.diff(x*mu, x)

    def dr(expr):
        return sp.diff(expr, x)/sp.diff(r, x)

    def radial_operator(f, degree):
        return dr(r**2*A*dr(f)) - degree*(degree + 1)*mu*f

    check("background flux", sp.simplify(r**2*x*mu - 1) == 0)
    check("dipole is the translation tangent", sp.simplify(radial_operator(x, 1)) == 0)

    translation_q = (dr(x) - x/r)/3
    source = quadrupole_source(x, r)
    check("full-law quadrupole source from second translation derivative",
          sp.simplify(radial_operator(translation_q, 2) - source) == 0)

    # Independent second-order flux calculation from the radial and angular gradients.
    mu_prime = sp.diff(mu, x)
    quadratic_radial = sp.Rational(2, 3)*(
        (mu_prime + x*sp.diff(mu, x, 2)/2)*dr(x)**2 - mu_prime*x*x/(2*r*r))
    quadratic_tangent = mu_prime*dr(x)*x/(3*r)
    flux_source = -(dr(r*r*quadratic_radial) - 6*r*quadratic_tangent)
    check("full-law quadrupole source from the quadratic constitutive flux",
          sp.simplify(flux_source - source) == 0)
    check("source has strict sign throughout the exterior", source.is_negative is True)

    rho = sp.symbols("rho", positive=True)
    w = sp.Rational(2, 3)*(rho**(-sp.sqrt(3)) - rho**-2)
    deep_operator = sp.diff(2*rho*sp.diff(w, rho), rho) - 6*w/rho
    check("deep-field analytic coefficient solves the radial equation",
          sp.simplify(deep_operator + sp.Rational(4, 3)/rho**3) == 0)
    check("deep-field exterior boundary conditions", w.subs(rho, 1) == 0
          and sp.limit(w, rho, sp.oo) == 0)
    check("Newtonian translation quadrupole is harmonic",
          sp.simplify(sp.diff(rho**2*sp.diff(-rho**-3, rho), rho) + 6*rho**-3) == 0)

    radius, response = quadrupole_on_annulus(1, 8)
    check("full-law annulus has zero quadrupole at both boundaries",
          np.max(np.abs(response[[0, -1]])) < 1e-12)
    check("full-law annulus has positive interior quadrupole", np.min(response[1:-1]) > 0)
    peak = np.argmax(response)
    print(f"Annulus peak {response[peak]:.8f} near r/R*={radius[peak]:.4f}")
    print(f"{checks}/{checks} checks passed")


if __name__ == "__main__":
    main()
