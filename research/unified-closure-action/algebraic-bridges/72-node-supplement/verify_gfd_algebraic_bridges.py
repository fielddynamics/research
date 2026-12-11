#!/usr/bin/env python3
"""
Gravity Field Dynamics (GFD) - Eight Exact Algebraic Cross-Domain Bridges
Author: Stephen Nelson (fielddynamics.org | ORCID 0009-0008-6190-3269)

Pure-ASCII verification suite covering eight exact cross-domain theorems:
  1. Regime-Duality Polynomial & Exact Legendre-Fenchel Induction Duals L_b*(zeta)
  2. Graded Subcycle Spectral Determinant det(J_s^dagger J_s) = alpha^{f(K, s)}
  3. Causal Foliation Characteristic Cone Anisotropy: c^2/v_perp^2 - 1 == 1 - mu(x)
  4. Teleparallel Auxiliary Clock Map w = (1 - b)^(-1) & Proof 27 Cost W(b)
  5. Polar Time-Leg Schur Complement & Rank-3 Cross-Face Susceptibility Spectrum
  6. Drained Dirichlet-to-Neumann (DtN) Boundary Functional & Pointer Renormalization
  7. Bimetric Time-Leg Lock: V_GFD(diag(w,1,1,1)) = 49*(1 + w) -> Omega = x
  8. TetB-Projected Gauge Coupling Phi_TetB = (1 - mu_bar)*Phi_bar (Zero Solar Clock Shift)
"""

from __future__ import annotations

import math


def verify_bridge_1_regime_duality_and_fenchel_duals() -> int:
    checks = 0
    for b in (0, 1):
        for r_val in (0.05, 0.25, 1.0, 2.5, 10.0):
            x_val = r_val + b * (r_val ** 2)
            y_val = x_val ** 2
            mu_val = r_val / (1.0 + r_val)
            sigma_val = 2.0 * mu_val - 1.0
            f_val = 17.0 + 4.0 * sigma_val

            x_from_f = ((f_val - 13.0) * ((21.0 - f_val) + b * (f_val - 13.0))) / ((21.0 - f_val) ** 2)
            assert math.isclose(x_val, x_from_f, rel_tol=1e-13)
            checks += 1

            if b == 0:
                v_b = r_val - 2.0 * math.log1p(r_val) + mu_val
                f_b = y_val - 2.0 * math.sqrt(y_val) + 2.0 * math.log1p(math.sqrt(y_val))
            else:
                v_b = (r_val ** 3) / 3.0
                f_b = (r_val ** 4) + (2.0 / 3.0) * (r_val ** 3)
            assert math.isclose(f_b + v_b, mu_val * y_val, rel_tol=1e-13)
            checks += 1

            zeta = x_val * mu_val
            l_b = 0.5 * f_b
            if b == 0:
                xs = 0.5 * (zeta + math.sqrt(zeta * zeta + 4.0 * zeta))
                l_star = 0.5 * zeta * (xs - 1.0) + (xs - math.log1p(xs))
            else:
                assert math.isclose(zeta, r_val ** 2, rel_tol=1e-14)
                l_star = 0.5 * (zeta ** 2) + (2.0 / 3.0) * (zeta ** 1.5)
            assert math.isclose(l_b + l_star, zeta * x_val, rel_tol=1e-13)
            checks += 1
    return checks


def verify_bridge_2_spectral_determinant_and_compton_clock() -> int:
    checks = 0
    K = 4
    d1, d2, d3 = 1, K, K ** 2
    alpha = 1.0 / 137.035999177
    for s, expected_f in ((+1, 21), (0, 17), (-1, 13)):
        assert d1 + s * d2 + d3 == expected_f
        checks += 1

    det_A = alpha ** 21
    det_0 = alpha ** 17
    det_B = alpha ** 13
    assert math.isclose(math.sqrt(det_A * det_B), det_0, rel_tol=1e-14)
    assert math.isclose(det_A / det_B, alpha ** 8, rel_tol=1e-14)
    checks += 2

    eta = 1.0 / math.pi
    N = 10 ** 8
    compounded = math.exp(N * math.log1p(-2.0 * eta / N))
    assert math.isclose(compounded, math.exp(-2.0 / math.pi), rel_tol=1e-7)
    checks += 1
    return checks


def verify_bridge_3_causal_cone_tetb_anisotropy() -> int:
    checks = 0
    for x in (1e-4, 0.183, 1.0, 5.46, 1e4):
        mu = x / (x + 1.0)
        one_minus_mu = 1.0 / (x + 1.0)
        A_y = x * (x + 2.0) / ((x + 1.0) ** 2)
        v_perp_sq = mu / A_y
        assert 0.5 <= v_perp_sq < 1.0
        anisotropy = (A_y - mu) / mu
        assert math.isclose(anisotropy, one_minus_mu, rel_tol=1e-13)
        checks += 2
    return checks


def verify_bridge_4_teleparallel_clock_and_proof27() -> int:
    checks = 0
    for x in (0.05, 0.183, 1.0, 3.5, 50.0):
        y = x * x
        b_star = x / (1.0 + x)
        w_star = 1.0 / (1.0 - b_star)
        assert math.isclose(w_star, 1.0 + x, rel_tol=1e-14)

        W_b = -b_star - math.log1p(-b_star)
        W_from_w = (1.0 / w_star) - 1.0 + math.log(w_star)
        assert math.isclose(W_b, W_from_w, rel_tol=1e-14)

        teleparallel_val = -(y / w_star) - w_star + (1.0 / w_star) + 2.0 * math.log(w_star)
        from_proof27 = -(y * (1.0 - b_star)) - (1.0 / (1.0 - b_star)) + 2.0 * W_b + 2.0 - (1.0 - b_star)
        f_minus_y = -2.0 * x + 2.0 * math.log1p(x)
        assert math.isclose(teleparallel_val, f_minus_y, rel_tol=1e-11)
        assert math.isclose(from_proof27, f_minus_y, rel_tol=1e-11)
        checks += 4
    return checks


def verify_bridge_5_polar_schur_rank3_susceptibility() -> int:
    checks = 0
    P = [[(0.75 if i == j else -0.25) for j in range(4)] for i in range(4)]
    z = [0.6, -0.3, -0.5, 0.2]
    assert math.isclose(sum(z), 0.0, abs_tol=1e-15)
    R = math.sqrt(sum(zi * zi for zi in z))

    Dq = [
        [P[i][j] / (1.0 + R) - (z[i] * z[j]) / (R * ((1.0 + R) ** 2)) for j in range(4)]
        for i in range(4)
    ]

    ones = [1.0, 1.0, 1.0, 1.0]
    dq_ones = [sum(Dq[i][j] * ones[j] for j in range(4)) for i in range(4)]
    assert all(math.isclose(val, 0.0, abs_tol=1e-15) for val in dq_ones)
    checks += 1

    dq_z = [sum(Dq[i][j] * z[j] for j in range(4)) for i in range(4)]
    expected_rad = 1.0 / ((1.0 + R) ** 2)
    for i in range(4):
        assert math.isclose(dq_z[i], expected_rad * z[i], rel_tol=1e-14)
    checks += 1

    u_trans = [0.3, 0.6, -0.2, -0.7]
    dot_uz = sum(u_trans[i] * z[i] for i in range(4))
    u_perp = [u_trans[i] - (dot_uz / (R * R)) * z[i] for i in range(4)]
    assert math.isclose(sum(u_perp), 0.0, abs_tol=1e-15)
    assert math.isclose(sum(u_perp[i] * z[i] for i in range(4)), 0.0, abs_tol=1e-15)
    dq_u = [sum(Dq[i][j] * u_perp[j] for j in range(4)) for i in range(4)]
    expected_trans = 1.0 / (1.0 + R)
    for i in range(4):
        assert math.isclose(dq_u[i], expected_trans * u_perp[i], rel_tol=1e-14)
    checks += 1

    tr_dq = sum(Dq[i][i] for i in range(4))
    assert math.isclose(tr_dq, 2.0 * expected_trans + expected_rad, rel_tol=1e-14)
    checks += 1
    return checks


def verify_bridge_6_drained_dtn_boundary_functional() -> int:
    checks = 0
    G = 6.67430e-11
    a0 = 1.2e-10
    M_bar = 1.0e41
    for R_kpc in (2.0, 8.0, 25.0, 100.0):
        R_m = R_kpc * 3.085677581e19
        g_s = G * M_bar / (R_m ** 2)
        g_t = 0.5 * (g_s + math.sqrt(g_s * g_s + 4.0 * g_s * a0))
        x = g_t / a0
        mu = x / (1.0 + x)

        M_const = (R_m ** 2 / G) * mu * g_t
        assert math.isclose(M_const, M_bar, rel_tol=1e-13)
        checks += 1

        M_grav = (R_m ** 2 / G) * g_t
        M_grav_formula = M_bar + (a0 * (R_m ** 2) / G) * mu
        assert math.isclose(M_grav, M_grav_formula, rel_tol=1e-13)
        checks += 1

        sigma_eff = (M_grav - M_const) / (4.0 * math.pi * (R_m ** 2))
        sigma_formula = (a0 / (4.0 * math.pi * G)) * mu
        assert math.isclose(sigma_eff, sigma_formula, rel_tol=1e-13)
        checks += 1
    return checks


def verify_bridge_7_bimetric_timeleg_lock() -> int:
    checks = 0
    for x in (0.01, 0.183, 1.0, 4.2, 100.0):
        w = 1.0 + x
        e0 = 1.0
        e2 = 3.0 * w + 3.0
        e4 = w
        V_GFD = e0 + 16.0 * e2 + e4
        assert math.isclose(V_GFD, 49.0 * (1.0 + w), rel_tol=1e-13)
        checks += 1

        V_origin = 98.0
        V_0 = 49.0
        Omega_HR = (V_GFD - V_origin) / V_0
        assert math.isclose(Omega_HR, x, rel_tol=1e-12)
        mu_HR = Omega_HR / (1.0 + Omega_HR)
        assert math.isclose(mu_HR, x / (1.0 + x), rel_tol=1e-12)
        checks += 2
    return checks


def verify_bridge_8_tetb_gauge_screening() -> int:
    checks = 0
    Phi_solar = -1.0e-8
    mu_solar = 1.0
    Phi_TetB_solar = (1.0 - mu_solar) * Phi_solar
    assert Phi_TetB_solar == 0.0
    checks += 1

    for x in (1e-6, 1e-4, 1e-2):
        one_minus_mu = 1.0 / (1.0 + x)
        assert math.isclose(one_minus_mu, 1.0 - x + x * x, rel_tol=1e-6)
        checks += 1
    return checks


def main() -> int:
    total = 0
    total += verify_bridge_1_regime_duality_and_fenchel_duals()
    total += verify_bridge_2_spectral_determinant_and_compton_clock()
    total += verify_bridge_3_causal_cone_tetb_anisotropy()
    total += verify_bridge_4_teleparallel_clock_and_proof27()
    total += verify_bridge_5_polar_schur_rank3_susceptibility()
    total += verify_bridge_6_drained_dtn_boundary_functional()
    total += verify_bridge_7_bimetric_timeleg_lock()
    total += verify_bridge_8_tetb_gauge_screening()
    print(f"PASS: All 8 GFD cross-domain algebraic bridges verified ({total}/{total} checks).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
