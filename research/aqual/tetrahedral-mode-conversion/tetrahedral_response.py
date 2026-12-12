#!/usr/bin/env python3
"""Compute quadratic mode conversion and check its boundary current."""

import argparse
from functools import partial

import numpy as np
from scipy.integrate import quad, solve_bvp
import sympy as sp


SQUARE_COEFFICIENTS = {0: 1/105, 4: -1/22, 6: 1}


def material(r, share, branch):
    """Return mu, A, mu_x and mu_x + x mu_xx / 2 on a spherical background."""
    x_inner = share/(1 - share)**(branch + 1)
    z = x_inner*share/r**2
    if branch == 0:
        x = (z + np.hypot(z, 2*np.sqrt(z)))/2
        mu = x/(1 + x)
    else:
        root = np.sqrt(z)
        x = root + z
        mu = root/(1 + root)
    complement = 1 - mu
    denominator = 1 + branch*mu
    mu_x = complement**(branch + 2)/denominator
    mu_xx = -mu_x**2*((branch + 2)/complement + branch/denominator)
    return mu, mu + x*mu_x, mu_x, mu_x + x*mu_xx/2


def solve_mode(grid, background, degree, trace, tolerance, forcing=None):
    """Solve for potential and total radial current times r^2."""
    eigenvalue = degree*(degree + 1)

    def ode(r, state):
        mu, axial, _, _ = background(r)
        radial, tangent = (0, 0) if forcing is None else forcing(r)
        potential, current = state
        return np.array([
            (current/r**2 - radial)/axial,
            eigenvalue*(mu*potential + r*tangent),
        ])

    def boundary(inner, outer):
        return [inner[0] - trace, outer[0]]

    solution = solve_bvp(
        ode, boundary, grid, np.zeros((2, grid.size)), tol=tolerance, max_nodes=8000
    )
    if not solution.success:
        raise RuntimeError(solution.message)
    return solution.sol


def conversion(share, branch, outer_radius, tolerance=1e-9):
    background = partial(material, share=share, branch=branch)
    grid = np.geomspace(1, outer_radius, 130)
    drive = solve_mode(grid, background, degree=3, trace=1, tolerance=tolerance)
    results = {}
    for degree, weight in SQUARE_COEFFICIENTS.items():
        eigenvalue = degree*(degree + 1)

        def quadratic_flux(r):
            _, axial, mu_x, coefficient = background(r)
            u, current = drive(r)
            derivative = current/(r*r*axial)
            radial = weight*(coefficient*derivative**2 +
                             mu_x*(12 - eigenvalue/2)*u**2/(2*r*r))
            tangent = weight*mu_x*u*derivative/(2*r)
            return radial, tangent

        generated = solve_mode(grid, background, degree, 0, tolerance, quadratic_flux)
        test = solve_mode(grid, background, degree, 1, tolerance)

        def green_integrand(r):
            _, axial, _, _ = background(r)
            h, current = test(r)
            radial, tangent = quadratic_flux(r)
            return current*radial/axial + eigenvalue*h*r*tangent

        flux = -generated(1)[1]
        integral, _ = quad(green_integrand, 1, outer_radius, epsabs=3e-11, epsrel=3e-11)
        np.testing.assert_allclose(flux, integral, rtol=1e-8, atol=1e-10)
        results[degree] = {
            "boundary_flux": float(flux),
            "potential_at_r2": float(generated(2)[0]),
            "green_identity_error": float(abs(flux - integral)),
        }
    assert results[4]["boundary_flux"] > 0
    return results


def sphere_average(polynomial, coordinates):
    integral = 0
    for powers, coefficient in sp.Poly(polynomial, *coordinates).terms():
        if all(power % 2 == 0 for power in powers):
            moment = sp.prod(sp.factorial2(power - 1) for power in powers)
            integral += coefficient*moment/sp.factorial2(sum(powers) + 1)
    return integral


def verify_symbolic():
    share = sp.symbols("m", positive=True)
    x, y, z = sp.symbols("x y z")
    radius_sq = x*x + y*y + z*z
    cubic = x**4 + y**4 + z**4 - sp.Rational(3, 5)*radius_sq**2
    sixth = x*x*y*y*z*z + radius_sq*cubic/22 - radius_sq**3/105
    for polynomial in (cubic, sixth):
        assert sp.expand(sum(sp.diff(polynomial, v, 2) for v in (x, y, z))) == 0
    coordinates = (x, y, z)
    modes_d = [3*z*z - radius_sq, x*x - y*y, x*y, x*z, y*z]
    for i, mode in enumerate(modes_d):
        norm = sphere_average(mode**2, coordinates)
        expected = sp.Rational(4, 35) if i < 2 else -sp.Rational(8, 105)
        assert sphere_average(cubic*mode**2, coordinates) == expected*norm
        assert all(sphere_average(cubic*mode*other, coordinates) == 0 for other in modes_d[:i])
        assert all(sphere_average(sixth*mode*other, coordinates) == 0 for other in modes_d)
    for branch in (0, 1):
        drive = share/(1 - share)**(branch + 1)
        expected = (1 - share)**(branch + 2)/(1 + branch*share)
        assert sp.simplify(sp.diff(drive, share)*expected - 1) == 0
        curvature_ratio = 1 + drive*sp.diff(expected, share)/2
        target = (1 - share) if branch == 0 else 1/(1 + share)**2
        assert sp.simplify(curvature_ratio - target) == 0
    x = sp.symbols("x", positive=True)
    energy_d = x*x - 2*x + 2*sp.log(1 + x)
    energy_b = x*x + x - (sp.Rational(2, 3)*x + sp.Rational(1, 6))*sp.sqrt(1 + 4*x) + sp.Rational(1, 6)
    for energy, mu in (
        (energy_d, x/(1 + x)),
        (energy_b, (sp.sqrt(1 + 4*x) - 1)/(sp.sqrt(1 + 4*x) + 1)),
    ):
        assert sp.simplify(sp.diff(energy, x)/(2*x) - mu) == 0

    # The decaying deep-field l=3 drive gives these exterior l=4 and l=6 profiles.
    r = sp.symbols("r", positive=True)
    k = sp.sqrt(6)
    for j, weight in ((4, -sp.Rational(1, 22)), (6, sp.Integer(1))):
        eigenvalue = j*(j + 1)
        forcing = weight*k*(24 - eigenvalue)*r**(-2*k-1)
        particular = forcing*r/(48 - eigenvalue)
        solution = particular - particular.subs(r, 1)*r**(-sp.sqrt(sp.Rational(eigenvalue, 2)))
        residual = sp.diff(2*r*sp.diff(solution, r), r) - eigenvalue*solution/r - forcing
        assert sp.simplify(residual) == 0
        assert solution.subs(r, 1) == 0 and sp.limit(solution, r, sp.oo) == 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shares", type=float, nargs="+", default=[0.1, 0.35, 0.45, 0.5, 0.75, 0.9])
    parser.add_argument("--outer-radius", type=float, default=8.0)
    args = parser.parse_args()
    if not np.isfinite(args.outer_radius) or args.outer_radius <= 2:
        parser.error("--outer-radius must be finite and greater than 2")
    if any(not 0 < share < 1 for share in args.shares):
        parser.error("--shares must lie strictly between 0 and 1")
    verify_symbolic()
    print("Exact energies, angular decomposition, deep-field modes and shell matrix elements verified.")
    print("Each current coefficient checked independently by Green's identity.")
    print("branch    share   mode     boundary_flux     potential_at_r2")
    for share in args.shares:
        for branch, name in enumerate(("drained", "bound")):
            results = conversion(share, branch, args.outer_radius)
            for degree, result in results.items():
                flux = result["boundary_flux"]
                potential = result["potential_at_r2"]
                print(f"{name:8} {share:6.3f}   l={degree}    {flux:+.10f}       {potential:+.10f}")


if __name__ == "__main__":
    main()
