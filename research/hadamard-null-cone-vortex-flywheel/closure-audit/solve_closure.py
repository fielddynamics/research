"""Solve the Stage VII forced branch and a spherical static closure interface.

Run with Python, NumPy, SciPy and SymPy. The original Stage VII model is in
stage_vii.py. All vortex drives and energies below are in native model units.
"""

import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.special import hyp2f1
import sympy as sp

import stage_vii as native


G = native.G
C = native.C
A = native.A
IDENTITY = np.eye(3)
RECEIVER = np.array([1, 1, 1, 6])
PORTS = {
    "filtered": np.outer(RECEIVER, RECEIVER) / 54,
    "full": np.array([[0, 2, 2, 1], [2, 0, 2, 1], [2, 2, 0, 1], [1, 1, 1, 6]]) / 9,
}


def exact_vortex_response():
    metric, interaction, bare = [sp.Matrix(m).applyfunc(lambda v: sp.Rational(str(v)))
                                 for m in (G, C, A)]
    identity = sp.eye(3)
    gain, frequency = sp.symbols("g omega", real=True)
    face, corner, core = sp.symbols("a d c", real=True)
    omega = sp.Rational(11, 10)
    seed = sp.Matrix([sp.Rational(1, 3), 1, -sp.Rational(4, 15)])
    even = bare + interaction - omega * identity
    odd = bare - interaction - omega * identity
    assert even * seed == sp.zeros(3, 1)
    norm = (seed.T * metric * seed)[0]
    h = (seed.T * metric * interaction * seed)[0] / (2 * norm)
    omega_prime = 2 * h
    rhs = (omega_prime * identity - interaction) * seed
    system = even.row_join(seed).col_join((seed.T * metric).row_join(sp.zeros(1, 1)))
    seed_prime = system.inv() * rhs.col_join(sp.zeros(1, 1))
    h_prime = (seed.T * metric * interaction * seed_prime[:3, :])[0] / norm
    chi_scale = sp.Rational(59, 308)
    assert h == chi_scale
    discriminant = h_prime - 2 * chi_scale
    assert discriminant < 0

    # The complete odd block has no null modes at the base frequency.
    odd_labels = [(native.outer[0, i, j], native.outer[1, i, j])
                  for i in range(4) for j in range(4) if i != j]
    odd_labels += [(native.inner[0, i], native.inner[1, i]) for i in range(4)]
    parity_basis = sp.zeros(33, 16)
    for column, (left, right) in enumerate(odd_labels):
        parity_basis[left, column] = 1
        parity_basis[right, column] = -1
    full_shifted = sp.Matrix(native.H0 + native.V).applyfunc(
        lambda v: sp.Rational(str(v))) - omega * sp.eye(33)
    odd_det = (parity_basis.T * full_shifted * parity_basis / 2).det()
    assert odd_det != 0

    general = sp.Matrix([face, corner, core])
    correction = sp.factor((2 * general.T * metric * odd.inv() * general)[0])
    homogeneous = correction.subs(corner, 0)
    assert sp.simplify(homogeneous + 2 * (260 * face**2 - 90 * face * core + 11 * core**2) / 167) == 0
    assert 260 * 11 - 45**2 == 835 > 0
    assert correction.subs({face: 0, corner: 1, core: 0}) == sp.Rational(3080, 167)

    print("Even characteristic polynomial × 40:", sp.expand(
        40 * (frequency * identity - bare - gain * interaction).det()))
    print(f"Odd determinant: {odd.det()}; full 16-mode odd determinant: {odd_det}")
    print(f"h'(1)-chi'(1): {discriminant}; odd polar correction slope: {correction}")

    outputs = {}
    for name, b in {
        "filtered": sp.Rational(13, 18) * sp.Matrix([1, 0, 6]),
        "full": sp.Matrix([sp.Rational(10, 9), 0, sp.Rational(13, 3)]),
    }.items():
        v = odd.inv() * b
        v_prime = odd.inv() * (interaction + omega_prime * identity) * v
        denominator = (v.T * metric * (h * identity + interaction / 2) * v)[0]
        gain_z = denominator / discriminant
        m0 = (2 * b.T * metric * v)[0]
        m_z = (2 * b.T * metric * v_prime)[0] * gain_z
        print(f"{name}: m(0)={m0} ({float(m0):.9f}), "
              f"g_z={float(gain_z):.9f}, m_z={float(m_z):.9f}")
        outputs[name] = (float(m0), float(gain_z), float(m_z))
    return outputs


def amplitude_branch(gain, port):
    eig, vectors = eigh(native.R @ (A + gain * C) @ native.Ri)
    frequency = eig[-1]
    y = native.Ri @ vectors[:, -1]
    if y @ G @ native.X < 0:
        y = -y
    h = y @ G @ C @ y / 2
    chi = native.CHI * gain / (2 - gain)
    v = np.linalg.solve(A - gain * C - frequency * IDENTITY, port)
    n = v @ G @ v
    denominator = h * n + v @ G @ C @ v / 2
    return frequency, y, h - chi, v, n, denominator


def branch_derivatives(gain, port):
    frequency, y, mismatch, v, n, denominator = amplitude_branch(gain, port)
    even = A + gain * C - frequency * IDENTITY
    odd = A - gain * C - frequency * IDENTITY
    omega_prime = y @ G @ C @ y
    bordered = np.block([[even, y[:, None]], [(G @ y)[None, :], np.zeros((1, 1))]])
    y_prime = np.linalg.solve(bordered, np.r_[(omega_prime * IDENTITY - C) @ y, 0])[:3]
    h_prime = y @ G @ C @ y_prime
    mismatch_prime = h_prime - 2 * native.CHI / (2 - gain)**2
    v_prime = np.linalg.solve(odd, (C + omega_prime * IDENTITY) @ v)
    denominator_prime = h_prime * n + v @ G @ (omega_prime * IDENTITY + C) @ v_prime
    z = mismatch / denominator
    z_prime = (mismatch_prime - z * denominator_prime) / denominator
    return z, z_prime, 2 * port @ G @ v, 2 * port @ G @ v_prime


def native_force(drive, port):
    z = np.dot(drive, drive)

    def branch_equation(gain):
        _, _, mismatch, _, _, denominator = amplitude_branch(gain, port)
        return mismatch - z * denominator

    gain = brentq(branch_equation, 0.93, 1.07, xtol=1e-15)
    frequency, y, _, v, n, _ = amplitude_branch(gain, port)
    if z * n >= 1:
        raise ValueError("Driven odd sector has exhausted the norm of the continued branch")
    p = np.sqrt(1 - z * n) * (native.embed() @ y) + native.embed(drive, odd=True) @ v
    return p, gain, frequency, 2 * (port @ G @ v) * drive


def boundary_source(drive, weight):
    """Matrix action of each inherited port on the same coherent incoming profile."""
    source = np.zeros(33)
    for chamber in range(2):
        for face, sign in enumerate(native.S):
            slots = [native.outer[chamber, face, other] for other in range(4) if face != other]
            slots.append(native.inner[chamber, face])
            amplitude = (-1)**chamber * np.dot(sign, drive) / np.sqrt(8)
            source[slots] = amplitude * (weight @ RECEIVER)
    return source


def run_vortex_checks(exact):
    drives = [np.eye(3)[0], np.ones(3) / np.sqrt(3), np.array([1., -2, 0]) / np.sqrt(5)]
    radii = [0., 1e-3, 0.01, 0.03, 0.04, 0.07]
    even_embed = np.column_stack([native.embed(axis) for axis in np.eye(3)])
    odd_embed = np.column_stack([native.embed(axis, odd=True) for axis in np.eye(3)])
    for basis, parity in ((even_embed, 1), (odd_embed, -1)):
        np.testing.assert_allclose(basis.T @ basis, np.kron(IDENTITY, G), atol=3e-15)
        np.testing.assert_allclose(native.H0 @ basis, basis @ np.kron(IDENTITY, A), atol=3e-15)
        np.testing.assert_allclose(native.V @ basis, parity * basis @ np.kron(IDENTITY, C), atol=3e-15)
    np.testing.assert_allclose(native.embed().conj().T @ native.embed(drives[2], True),
                               np.zeros((3, 3)), atol=3e-15)

    data = {}
    for name, weight in PORTS.items():
        incoming = weight @ RECEIVER
        assert np.allclose(incoming[:3], incoming[0])
        b = np.array([incoming[0], 0, incoming[3]])
        slope, gain_z, slope_z = exact[name]
        max_residual = 0.
        max_grad_error = 0.
        max_hessian_error = 0.
        table = []
        for radius in radii:
            for direction in drives:
                drive = radius * direction
                p, gain, frequency, correction = native_force(drive, b)
                source = boundary_source(drive, weight)
                np.testing.assert_allclose(source, native.embed(drive, True) @ b, atol=2e-15)
                physical_gain = native.gain(np.vdot(p, native.V @ p).real / 2)
                residual = (native.H0 + physical_gain * native.V - frequency * np.eye(33)) @ p - source
                max_residual = max(max_residual, np.linalg.norm(residual))
                assert abs(np.vdot(p, p).real - 1) < 1e-13
                assert abs(physical_gain - gain) < 1e-13

                def energy(x):
                    state, *_ = native_force(x, b)
                    return native.energy(state) - 2 * np.vdot(state, boundary_source(x, weight)).real

                step = 1e-5
                gradient = np.array([(energy(drive + step * axis) - energy(drive - step * axis))
                                     / (2 * step) for axis in np.eye(3)])
                max_grad_error = max(max_grad_error, np.linalg.norm(gradient + correction))
                z, z_prime, coefficient, coefficient_prime = branch_derivatives(gain, b)
                np.testing.assert_allclose(z, radius**2, atol=2e-15)
                tangent = coefficient * IDENTITY + 2 * coefficient_prime / z_prime * np.outer(drive, drive)
                fd_tangent = np.column_stack([
                    (native_force(drive + step * axis, b)[-1] - native_force(drive - step * axis, b)[-1])
                    / (2 * step) for axis in np.eye(3)
                ])
                max_hessian_error = max(max_hessian_error, np.linalg.norm(tangent - fd_tangent))
                if radius == 0:
                    continue
                np.testing.assert_allclose(correction, coefficient * drive, atol=2e-14)
                if radius == radii[1]:
                    np.testing.assert_allclose((gain - 1) / radius**2, gain_z, rtol=5e-5)
                    np.testing.assert_allclose((coefficient - slope) / radius**2, slope_z, rtol=5e-5)
                if direction is drives[0]:
                    table.append({"drive": radius, "gain": gain, "signed_correction_per_drive": coefficient,
                                  "normalized_native": coefficient / slope,
                                  "proof27_correction_per_drive": 1 / (1 + radius),
                                  "native_longitudinal_correction": coefficient + 2 * radius**2 * coefficient_prime / z_prime,
                                  "proof27_longitudinal_correction": 1 / (1 + radius)**2})

        # Independent first derivative, solving the full real-coordinate odd block.
        full = native.H0 + native.V - 1.1 * np.eye(33)
        sources = np.column_stack([boundary_source(axis, weight) for axis in np.eye(3)])
        responses = np.linalg.lstsq(full, sources, rcond=1e-12)[0]
        np.testing.assert_allclose(full @ responses, sources, atol=1e-13)
        np.testing.assert_allclose(2 * sources.T @ responses, slope * IDENTITY, atol=1e-13)
        assert max_residual < 1e-12 and max_grad_error < 2e-8 and max_hessian_error < 2e-7
        fold_gain = brentq(lambda gain: branch_derivatives(gain, b)[1], 0.83, 0.88)
        fold_z = branch_derivatives(fold_gain, b)[0]
        for gain in np.linspace(fold_gain + 1e-5, 1., 50):
            assert branch_derivatives(gain, b)[1] < 0
        fold_drive = np.sqrt(fold_z)
        print(f"{name}: max full-state residual {max_residual:.2e}; "
              f"max gradient error {max_grad_error:.2e}; max Hessian error {max_hessian_error:.2e}; "
              f"fold drive {fold_drive:.9f}")
        data[name] = {"zero_drive_slope": slope, "gain_derivative_in_drive_squared": gain_z,
                      "slope_derivative_in_drive_squared": slope_z, "sweep": table,
                      "full_stationarity_residual": max_residual, "energy_gradient_error": max_grad_error,
                      "energy_hessian_error": max_hessian_error, "fold_gain": fold_gain,
                      "fold_drive": fold_drive}
    return data


def exact_interface_algebra():
    x = sp.symbols("x", positive=True)
    ell = sp.symbols("ell", positive=True)
    r = sp.sqrt(1 + x) / x
    mu = x / (1 + x)
    longitudinal = sp.simplify(sp.diff(x * mu, x))
    derivative = sp.diff(r, x)
    s = sp.sqrt(1 + x)
    potential = -s - sp.log((s - 1) / (s + 1))
    assert sp.simplify(sp.diff(potential, x) - x * derivative) == 0
    assert sp.simplify(r**2 * longitudinal / derivative + 2 * x / sp.sqrt(1 + x)) == 0
    t = sp.symbols("t", negative=True)
    function = sp.Function("f")
    u = x**(-ell / 2) * function(-1 / x)
    operator = sp.diff(u, x, 2) + (1 / x - 1 / (2 * (1 + x))) * sp.diff(u, x)
    operator -= ell * (ell + 1) * (x + 2) / (4 * x**2 * (1 + x)) * u
    ode = sp.simplify(operator.subs(x, -1 / t).doit() / (t**3 * (-1 / t)**(-ell / 2) / (1 - t)))
    hyper = (t * (1 - t) * sp.diff(function(t), t, 2)
             + (ell + sp.Rational(3, 2) - (ell + 1) * t) * sp.diff(function(t), t)
             + ell * (ell + 2) / 4 * function(t))
    assert sp.simplify(ode - hyper) == 0
    E, scattering, radius, Y = sp.symbols("E C R Y", nonzero=True)
    outer = E * radius**ell + scattering / radius**(ell + 1)
    ratio = sp.solve(sp.diff(outer, radius) - Y * outer, scattering)[0] / (E * radius**(2 * ell + 1))
    assert sp.simplify(ratio - (ell - radius * Y) / (ell + 1 + radius * Y)) == 0
    print("Exact interface: monopole potential, hypergeometric ODE and exterior matching verified symbolically")


def static_admittance(ell, radius):
    """Dimensionless radius r/r_M. Return radius × (normal flux / trace)."""
    x = (1 + np.sqrt(1 + 4 * radius**2)) / (2 * radius**2)
    if ell == 0:
        return 0.
    p = np.sqrt(ell * (ell + 1) / 2)
    a, b, c = ell / 2 + p, ell / 2 - p, ell + 1.5
    f = hyp2f1(a, b, c, -1 / x)
    f_prime = a * b / c * hyp2f1(a + 1, b + 1, c + 1, -1 / x)
    return -2 * x**2 / (1 + x) * (-ell / (2 * x) + f_prime / (f * x**2))


def integrated_admittance(ell, radius):
    # In log radius, impedance u_tangent = r*(normal flux / trace) obeys a Riccati equation.
    def ode(log_r, impedance):
        r = np.exp(log_r)
        x = (1 + np.sqrt(1 + 4 * r**2)) / (2 * r**2)
        mu = x / (1 + x)
        longitudinal = x * (x + 2) / (1 + x)**2
        return ell * (ell + 1) * mu - impedance - impedance**2 / longitudinal

    result = solve_ivp(ode, (np.log(1e-6), np.log(radius)), [ell], rtol=2e-12, atol=2e-13)
    assert result.success
    return result.y[0, -1]


def run_interface_checks():
    exact_interface_algebra()
    results = []
    max_error = 0.
    for ell in (0, 1, 2, 3, 4):
        for radius in (0.03, 0.1, 0.3, 1., 3., 10., 100.):
            impedance = static_admittance(ell, radius)
            numeric = integrated_admittance(ell, radius)
            max_error = max(max_error, abs(impedance - numeric))
            assert abs(impedance - numeric) < 2e-10
            scattering = (ell - impedance) / (ell + 1 + impedance)
            if ell > 0:
                assert 0 < impedance < ell
            results.append({"ell": ell, "radius_over_r_M": radius, "R_times_admittance": impedance,
                            "scattered_over_incident": scattering})
    print(f"Interface: 35 analytic/ODE comparisons; max error {max_error:.2e}")
    for item in results:
        if item["ell"] == 2 and item["radius_over_r_M"] in (0.1, 1., 10.):
            print(f"Quadrupole at R/r_M={item['radius_over_r_M']:g}: "
                  f"scattering={item['scattered_over_incident']:.9f}")
    return {"max_analytic_ode_error": max_error, "harmonics": results}


if __name__ == "__main__":
    vortex = run_vortex_checks(exact_vortex_response())
    interface = run_interface_checks()
    with Path(__file__).with_name("results.json").open("w") as report:
        json.dump({"vortex": vortex, "interface": interface}, report, indent=2)
        report.write("\n")
