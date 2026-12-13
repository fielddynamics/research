"""
GP-10 Verification Script: Antechamber Spectral Selection and the
Coupled Gallery-Antechamber-King's Chamber Junction.

Verifies Theorems 1 through 6 mathematically and numerically using
Petrie (1883) verified metrics and explicitly tagged illustrative defaults.
Strictly ASCII-only. Requires numpy and scipy.

    python verify_gp10_antechamber_junction.py
"""

import math
import sys
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh


# ---------------------------------------------------------------------------
# Input Register (Petrie 1883 verified rows + explicitly tagged defaults)
# ---------------------------------------------------------------------------
INCH_TO_M = 0.0254
CUBIT_IN = 20.632
CUBIT_M = CUBIT_IN * INCH_TO_M
C_AIR = 343.0

# Verified rows from metrics/METRICS.md (Petrie 1883)
L_AC = 116.3 * INCH_TO_M         # Petrie sec. 48 (N-S length)
W2_AC = 65.0 * INCH_TO_M         # Petrie sec. 48 (E-W breadth above wainscot)
H_AC = 149.35 * INCH_TO_M        # Petrie sec. 48 (total height)
H_PASS_MAX = 48.6 * INCH_TO_M    # Petrie sec. 150 (max passage height)

L_KC = 412.24 * INCH_TO_M        # Petrie sec. 155 (E-W length)
W_KC = 206.12 * INCH_TO_M        # Petrie sec. 155 (N-S width)
H_KC = 230.09 * INCH_TO_M        # Petrie sec. 155 (floor-to-ceiling height)

# Grand Gallery ideal cross-section area and length from GP-9
A_GG = (318.0 / 7.0) * (CUBIT_M ** 2)
L_GG = 88.0 * CUBIT_M

# Appendix E summary rows (Petrie sec. 154, queued for metrics/dataset.py)
W1_AC = 41.325 * INCH_TO_M       # midpoint of 41.2 - 41.45 in between wainscots
H_WAINSCOT = 103.01 * INCH_TO_M  # east wainscot height

# Illustrative geometric defaults (pending verbatim Petrie sec. 47-52 rows)
L_P1 = 52.0 * INCH_TO_M
W_P1 = 41.5 * INCH_TO_M
H_P1 = 43.0 * INCH_TO_M

L_P2 = 100.5 * INCH_TO_M
W_P2 = 41.5 * INCH_TO_M
H_P2 = 42.0 * INCH_TO_M

GROOVE_W = 21.6 * INCH_TO_M
GROOVE_D = 4.0 * INCH_TO_M
GROOVE_H = H_WAINSCOT
GROOVE_AREA_PAIR = 2.0 * GROOVE_W * GROOVE_D  # E + W wall pair
GROOVE_VOL_PAIR = GROOVE_AREA_PAIR * GROOVE_H
GROOVE_SPACING = 26.8 * INCH_TO_M

KC_DOOR_X1 = 10.0 * INCH_TO_M
KC_DOOR_X2 = KC_DOOR_X1 + W_P2
KC_DOOR_Z1 = 0.0
KC_DOOR_Z2 = H_P2


# ---------------------------------------------------------------------------
# Helper Functions
# ---------------------------------------------------------------------------
def hz(lam):
    """Cutoff frequency in Hz of a transverse eigenvalue lam (1/m^2)."""
    return (C_AIR / (2.0 * math.pi)) * math.sqrt(lam)


def stepped_section_moments(w1, w2, hw, h_tot):
    """Exact analytic moments (A, M1, M2, X2) for symmetric 2-tier section.

    w1, w2 are full widths of the lower and upper tiers.
    """
    half1 = 0.5 * w1
    half2 = 0.5 * w2
    area = 2.0 * half1 * hw + 2.0 * half2 * (h_tot - hw)
    m1 = half1 * (hw ** 2) + half2 * (h_tot ** 2 - hw ** 2)
    m2 = (2.0 / 3.0) * half1 * (hw ** 3) + (2.0 / 3.0) * half2 * (h_tot ** 3 - hw ** 3)
    x2 = (2.0 / 3.0) * (half1 ** 3) * hw + (2.0 / 3.0) * (half2 ** 3) * (h_tot - hw)
    return area, m1, m2, x2


def analytic_band():
    """Theorem 1(b) bounds in Hz: (f_e1 upper, f_o1 lower, f_o1 upper)."""
    a, m1, m2, x2 = stepped_section_moments(W1_AC, W2_AC, H_WAINSCOT, H_AC)
    return (hz(a / (m2 - m1 ** 2 / a)), hz((math.pi / W2_AC) ** 2), hz(a / x2))


def build_stepped_neumann_laplacian(w1, w2, hw, h_tot, nx=48, ny=72):
    """Cell-centred finite-volume Neumann Laplacian on symmetric 2-tier section."""
    assert nx % 2 == 0, "nx must be even for exact reflection symmetry"
    dx = w2 / nx
    dy = h_tot / ny
    xs = -0.5 * w2 + (np.arange(nx) + 0.5) * dx
    ys = (np.arange(ny) + 0.5) * dy

    active = np.zeros((ny, nx), dtype=bool)
    for j in range(ny):
        for i in range(nx):
            if ys[j] >= hw or abs(xs[i]) <= 0.5 * w1:
                active[j, i] = True

    idx_map = -np.ones((ny, nx), dtype=int)
    coords = []
    count = 0
    for j in range(ny):
        for i in range(nx):
            if active[j, i]:
                idx_map[j, i] = count
                coords.append((xs[i], ys[j], i, j))
                count += 1

    rows, cols, vals = [], [], []
    inv_dx2 = 1.0 / (dx * dx)
    inv_dy2 = 1.0 / (dy * dy)

    for u, (_, _, i, j) in enumerate(coords):
        diag = 0.0
        for di, dj, w in [(-1, 0, inv_dx2), (1, 0, inv_dx2),
                          (0, -1, inv_dy2), (0, 1, inv_dy2)]:
            ni, nj = i + di, j + dj
            if 0 <= ni < nx and 0 <= nj < ny and active[nj, ni]:
                v = idx_map[nj, ni]
                rows.append(u)
                cols.append(v)
                vals.append(-w)
                diag += w
        rows.append(u)
        cols.append(u)
        vals.append(diag)

    lap = sparse.csc_matrix((vals, (rows, cols)), shape=(count, count))
    # Exact reflection permutation R_x: (i, j) -> (nx - 1 - i, j)
    refl_perm = np.zeros(count, dtype=int)
    for u, (_, _, i, j) in enumerate(coords):
        refl_perm[u] = idx_map[j, nx - 1 - i]

    # Discrete moments matching the exact gridded domain
    cell_area = dx * dy
    x_arr = np.array([c[0] for c in coords])
    y_arr = np.array([c[1] for c in coords])
    a_d = count * cell_area
    m1_d = np.sum(y_arr) * cell_area
    m2_d = np.sum(y_arr ** 2) * cell_area
    x2_d = np.sum(x_arr ** 2) * cell_area
    return lap, refl_perm, (a_d, m1_d, m2_d, x2_d), dx, dy


def transfer_duct(area, length, k):
    """Exact 1D lossless transfer matrix D(A, l) for state (p, rho*c*U)^T."""
    ck = math.cos(k * length)
    sk = math.sin(k * length)
    return np.array([
        [ck, 1j * sk / area],
        [1j * area * sk, ck]
    ], dtype=complex)


def transfer_shunt(y_norm):
    """Exact 1D lossless side-branch shunt matrix B(Y) with admittance Y (area units)."""
    return np.array([
        [1.0, 0.0],
        [1j * y_norm, 1.0]
    ], dtype=complex)


def transfer_to_scattering(mat, area_left, area_right):
    """Convert 2x2 transfer matrix M (left from right) to power-normalised S.

    Power-normalised waves: p = (a+ + a-)/sqrt(A), rho*c*U = sqrt(A)*(a+ - a-).
    Incoming waves are a_L+ and a_R-; outgoing are a_L- and a_R+.
    """
    sl = math.sqrt(area_left)
    sr = math.sqrt(area_right)
    p_left = np.array([[1.0 / sl, 1.0 / sl], [sl, -sl]], dtype=complex)
    p_right = np.array([[1.0 / sr, 1.0 / sr], [sr, -sr]], dtype=complex)
    t_wave = np.linalg.inv(p_left) @ mat @ p_right
    t11, t12 = t_wave[0, 0], t_wave[0, 1]
    t21, t22 = t_wave[1, 0], t_wave[1, 1]
    s21 = 1.0 / t11
    s11 = t21 / t11
    s22 = -t12 / t11
    s12 = t22 - t21 * t12 / t11
    return np.array([[s11, s12], [s21, s22]], dtype=complex)


def kc_integral_1d(m, a, b, length):
    """Exact integral of cos(m*pi*x/L) from a to b."""
    if m == 0:
        return b - a
    return (length / (m * math.pi)) * (
        math.sin(m * math.pi * b / length) - math.sin(m * math.pi * a / length)
    )


def kc_doorway_overlap(nx, ny, nz):
    """Exact monopole overlap g_n of KC mode (nx, ny, nz) with north-wall doorway."""
    ex = 1.0 if nx == 0 else 2.0
    ey = 1.0 if ny == 0 else 2.0
    ez = 1.0 if nz == 0 else 2.0
    norm = math.sqrt((ex * ey * ez) / (L_KC * W_KC * H_KC))
    ix = kc_integral_1d(nx, KC_DOOR_X1, KC_DOOR_X2, L_KC)
    iz = kc_integral_1d(nz, KC_DOOR_Z1, KC_DOOR_Z2, H_KC)
    # On north wall y = 0, cos(ny * pi * 0 / W) = +1 for all ny
    return norm * ix * 1.0 * iz


# ---------------------------------------------------------------------------
# Verification Checks (10 Named Checks for Theorems 1-6)
# ---------------------------------------------------------------------------
def check_01_isometry_group_no_z3():
    """Theorem 1(a): C_2 x C_2 has no element of order 3, 7, or 21."""
    elems = [
        np.diag([1, 1]),
        np.diag([-1, 1]),
        np.diag([1, -1]),
        np.diag([-1, -1]),
    ]
    orders = []
    for g in elems:
        p = np.eye(2)
        for k in range(1, 25):
            p = p @ g
            if np.allclose(p, np.eye(2)):
                orders.append(k)
                break
    ok = all(o in (1, 2) for o in orders) and len(orders) == 4
    return ok, "element orders = %s (no order 3, 7, or 21)" % (orders,)


def check_02_stepped_section_analytic_bounds():
    """Theorem 1(b): exact moments and analytic parity-selective band of the Antechamber."""
    a_ex, m1_ex, m2_ex, x2_ex = stepped_section_moments(W1_AC, W2_AC, H_WAINSCOT, H_AC)
    pts, wts = np.polynomial.legendre.leggauss(64)
    y1 = 0.5 * H_WAINSCOT * (pts + 1.0)
    w_y1 = 0.5 * H_WAINSCOT * wts
    y2 = H_WAINSCOT + 0.5 * (H_AC - H_WAINSCOT) * (pts + 1.0)
    w_y2 = 0.5 * (H_AC - H_WAINSCOT) * wts

    a_q = W1_AC * np.sum(w_y1) + W2_AC * np.sum(w_y2)
    m1_q = W1_AC * np.sum(w_y1 * y1) + W2_AC * np.sum(w_y2 * y2)
    m2_q = W1_AC * np.sum(w_y1 * y1 ** 2) + W2_AC * np.sum(w_y2 * y2 ** 2)
    x2_q = ((W1_AC ** 3) / 12.0) * np.sum(w_y1) + ((W2_AC ** 3) / 12.0) * np.sum(w_y2)

    err = max(abs(a_ex - a_q), abs(m1_ex - m1_q), abs(m2_ex - m2_q), abs(x2_ex - x2_q))
    f_e1_upper, f_o1_lower, f_o1_upper = analytic_band()

    ok = (err < 1e-12) and (f_e1_upper < f_o1_lower < f_o1_upper)
    msg = (
        "quad_err=%.2e, f_e1<=%.4f Hz, %.4f Hz<=f_o1<=%.4f Hz"
        % (err, f_e1_upper, f_o1_lower, f_o1_upper)
    )
    return ok, msg


def check_03_stepped_section_fv_eigenmodes():
    """Theorem 1(b) numerical corroboration: FV Neumann eigenmodes obey Rayleigh bounds."""
    lap, refl_perm, (a_d, m1_d, m2_d, x2_d), _, _ = build_stepped_neumann_laplacian(
        W1_AC, W2_AC, H_WAINSCOT, H_AC, nx=48, ny=72
    )
    evals, evecs = eigsh(lap, k=10, sigma=-0.1, which="LM")
    order = np.argsort(evals)
    evals = evals[order]
    evecs = evecs[:, order]

    even_lams = []
    odd_lams = []
    max_parity_err = 0.0
    for idx in range(1, len(evals)):
        v = evecs[:, idx]
        rv = v[refl_perm]
        err_even = np.linalg.norm(rv - v)
        err_odd = np.linalg.norm(rv + v)
        if err_even < err_odd:
            even_lams.append(evals[idx])
            max_parity_err = max(max_parity_err, err_even)
        else:
            odd_lams.append(evals[idx])
            max_parity_err = max(max_parity_err, err_odd)

    lam_e1 = even_lams[0]
    lam_o1 = odd_lams[0]
    bound_e1_up = a_d / (m2_d - (m1_d ** 2) / a_d)
    bound_o1_lo = (math.pi / W2_AC) ** 2
    bound_o1_up = a_d / x2_d

    ok = (
        abs(evals[0]) < 1e-10
        and max_parity_err < 1e-8
        and lam_e1 <= bound_e1_up * (1.0 + 1e-6)
        and lam_o1 >= bound_o1_lo * 0.995
        and lam_o1 <= bound_o1_up * (1.0 + 1e-6)
    )
    msg = (
        "f_e1_num=%.2f Hz, f_e2_num=%.2f Hz, f_o1_num=%.2f Hz, parity_err=%.2e"
        % (hz(lam_e1), hz(even_lams[1]), hz(lam_o1), max_parity_err)
    )
    return ok, msg


def check_04_three_groove_passivity_and_bound():
    """Theorem 2(a): 3-groove transfer matrix passivity, reciprocity and reflection bound."""
    rng = np.random.default_rng(10101)
    j_mat = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
    a_eff = W1_AC * H_WAINSCOT + W2_AC * (H_AC - H_WAINSCOT)

    max_det_err = 0.0
    max_j_err = 0.0
    max_unit_err = 0.0
    max_rec_err = 0.0
    max_bound_ratio = 0.0
    n_cases = 0

    freqs = np.linspace(5.0, 120.0, 40)
    for freq in freqs:
        k = 2.0 * math.pi * freq / C_AIR
        if abs(math.cos(k * GROOVE_H)) < 0.05:
            continue
        y_comp = k * GROOVE_VOL_PAIR
        y_stub = GROOVE_AREA_PAIR * math.tan(k * GROOVE_H)

        for y_val in (y_comp, y_stub):
            for _ in range(5):
                segs = rng.uniform(0.15, 0.90, size=4)
                m = (
                    transfer_duct(a_eff, segs[0], k)
                    @ transfer_shunt(y_val)
                    @ transfer_duct(a_eff, segs[1], k)
                    @ transfer_shunt(y_val)
                    @ transfer_duct(a_eff, segs[2], k)
                    @ transfer_shunt(y_val)
                    @ transfer_duct(a_eff, segs[3], k)
                )
                max_det_err = max(max_det_err, abs(np.linalg.det(m) - 1.0))
                max_j_err = max(max_j_err, np.linalg.norm(m.conj().T @ j_mat @ m - j_mat))

                s_mat = transfer_to_scattering(m, a_eff, a_eff)
                max_unit_err = max(max_unit_err, np.linalg.norm(s_mat.conj().T @ s_mat - np.eye(2)))
                max_rec_err = max(max_rec_err, abs(s_mat[0, 1] - s_mat[1, 0]))

                r_pow = abs(s_mat[0, 0]) ** 2
                eta_sum = 3.0 * math.asinh(abs(y_val) / (2.0 * a_eff))
                r_bound = math.tanh(eta_sum) ** 2
                if r_bound > 1e-15:
                    max_bound_ratio = max(max_bound_ratio, r_pow / r_bound)
                n_cases += 1

    ok = (
        max_det_err < 1e-10
        and max_j_err < 1e-10
        and max_unit_err < 1e-10
        and max_rec_err < 1e-10
        and max_bound_ratio <= 1.0 + 1e-10
    )
    msg = (
        "%d cascades, det_err=%.2e, unit_err=%.2e, rec_err=%.2e, max(R/bound)=%.6f"
        % (n_cases, max_det_err, max_unit_err, max_rec_err, max_bound_ratio)
    )
    return ok, msg


def check_05_z3_projector_and_gp4_sidelobes():
    """Theorem 2(b): exact 3-point Born nulls vs rank-2 Z_3 projector, and GP-4 sidelobes."""
    nulls_ok = True
    for theta in (math.pi / 3.0, 2.0 * math.pi / 3.0):
        f3 = (1.0 + np.exp(2j * theta) + np.exp(4j * theta)) / 3.0
        if abs(f3) > 1e-14:
            nulls_ok = False
    f3_mid = abs((1.0 + np.exp(1j * math.pi) + np.exp(2j * math.pi)) / 3.0)
    mid_ok = abs(f3_mid - (1.0 / 3.0)) < 1e-14

    # A passive single-mode 2-port's S_21 is a scalar; its zeros on a fine grid are isolated.
    a_eff = W1_AC * H_WAINSCOT + W2_AC * (H_AC - H_WAINSCOT)
    fgrid = np.linspace(5.0, 130.0, 20001)
    s21 = []
    for f in fgrid:
        k = 2.0 * math.pi * f / C_AIR
        y = GROOVE_AREA_PAIR * math.tan(k * GROOVE_H)
        m = transfer_duct(a_eff, 0.5, k)
        for _ in range(3):
            m = m @ transfer_shunt(y) @ transfer_duct(a_eff, GROOVE_SPACING, k)
        s21.append(abs(transfer_to_scattering(m, a_eff, a_eff)[1, 0]))
    s21 = np.array(s21)
    frac_small = np.mean(s21 < 1e-3)
    isolated_ok = frac_small < 0.01

    # The Z_3 projector I - P_0 is rank 2 on a 3-dimensional sector space
    w = np.exp(2j * math.pi / 3.0)
    fmat = np.array([[w ** (a * b) for b in range(3)] for a in range(3)]) / math.sqrt(3.0)
    p0 = np.outer(fmat[0], fmat[0].conj())
    proj = np.eye(3) - p0
    rank_ok = np.linalg.matrix_rank(proj) == 2 and np.allclose(proj @ proj, proj)

    # GP-4 Theorem 5: suppressing a = 0 mod 3 in Z_21 leaves -1/2 aliases at d = 7, 14
    s14 = [k for k in range(21) if k % 3 != 0]
    f14_vals = {}
    for d in range(21):
        f14_vals[d] = sum(np.exp(2j * math.pi * k * d / 21.0) for k in s14) / len(s14)
    alias_ok = (
        abs(f14_vals[0] - 1.0) < 1e-13
        and abs(f14_vals[7] + 0.5) < 1e-13
        and abs(f14_vals[14] + 0.5) < 1e-13
    )
    ok = nulls_ok and mid_ok and alias_ok and isolated_ok and rank_ok
    msg = "F3(pi/2)=%.4f, frac(|S21|<1e-3)=%.4f, rank(I-P0)=2, F14(7)=%.4f, F14(14)=%.4f" % (
        f3_mid, frac_small, f14_vals[7].real, f14_vals[14].real
    )
    return ok, msg


def check_06_low_passage_single_mode_bottleneck():
    """Theorem 3: single-mode cutoff > 138.9 Hz and exponential evanescent decay."""
    f_cut_petrie_max = C_AIR / (2.0 * H_PASS_MAX)
    f_cut_p1 = C_AIR / (2.0 * max(W_P1, H_P1))
    f_cut_p2 = C_AIR / (2.0 * max(W_P2, H_P2))

    lam_p2 = (math.pi / max(W_P2, H_P2)) ** 2
    att_50 = math.exp(-L_P2 * math.sqrt(lam_p2 - (2.0 * math.pi * 50.0 / C_AIR) ** 2))
    att_81 = math.exp(-L_P2 * math.sqrt(lam_p2 - (2.0 * math.pi * 81.81 / C_AIR) ** 2))

    ok = (
        f_cut_petrie_max > 138.9
        and f_cut_p1 > 120.0
        and f_cut_p2 > 120.0
        and att_50 < 2e-3
        and att_81 < 4e-3
    )
    msg = (
        "f_cut_max=%.2f Hz, f_p1=%.2f Hz, f_p2=%.2f Hz, att(50Hz)=%.2e, att(81.8Hz)=%.2e"
        % (f_cut_petrie_max, f_cut_p1, f_cut_p2, att_50, att_81)
    )
    return ok, msg


def check_07_coupled_3subdomain_dtn_schur():
    """Theorem 4: full 3-chamber problem = DtN Schur complement; Foster monotonicity; CS bound."""
    rng = np.random.default_rng(4242)
    n_i1, n_g1, n_i2, n_g2, n_i3 = 6, 2, 5, 2, 6
    n_tot = n_i1 + n_g1 + n_i2 + n_g2 + n_i3

    def rand_subdomain_lap(n_nodes):
        w = rng.uniform(0.5, 2.0, size=(n_nodes, n_nodes))
        w = 0.5 * (w + w.T)
        np.fill_diagonal(w, 0.0)
        return np.diag(np.sum(w, axis=1)) - w

    l1_loc = rand_subdomain_lap(n_i1 + n_g1)
    l2_loc = rand_subdomain_lap(n_g1 + n_i2 + n_g2)
    l3_loc = rand_subdomain_lap(n_g2 + n_i3)

    l_glob = np.zeros((n_tot, n_tot))
    d1_idx = list(range(0, n_i1 + n_g1))
    d2_idx = list(range(n_i1, n_i1 + n_g1 + n_i2 + n_g2))
    d3_idx = list(range(n_i1 + n_g1 + n_i2, n_tot))
    l_glob[np.ix_(d1_idx, d1_idx)] += l1_loc
    l_glob[np.ix_(d2_idx, d2_idx)] += l2_loc
    l_glob[np.ix_(d3_idx, d3_idx)] += l3_loc

    evals_glob = np.linalg.eigvalsh(l_glob)

    m1 = np.array([1.0] * n_i1 + [0.5] * n_g1)
    m2 = np.array([0.5] * n_g1 + [1.0] * n_i2 + [0.5] * n_g2)
    m3 = np.array([0.5] * n_g2 + [1.0] * n_i3)

    def sub_dtn(l_sub, m_sub, int_idx, bnd_idx, lam):
        a_mat = l_sub - lam * np.diag(m_sub)
        a_ii = a_mat[np.ix_(int_idx, int_idx)]
        a_ib = a_mat[np.ix_(int_idx, bnd_idx)]
        a_bi = a_mat[np.ix_(bnd_idx, int_idx)]
        a_bb = a_mat[np.ix_(bnd_idx, bnd_idx)]
        return a_bb - a_bi @ np.linalg.solve(a_ii, a_ib)

    ac_int = list(range(n_g1, n_g1 + n_i2))
    ac_bnd = list(range(n_g1)) + list(range(n_g1 + n_i2, n_g1 + n_i2 + n_g2))

    max_sym_err = 0.0
    max_sec_sv = 0.0
    max_off_sv_ratio = np.inf
    checked = 0
    for lam in evals_glob[1:7]:
        s_gg = sub_dtn(l1_loc, m1, list(range(n_i1)), list(range(n_i1, n_i1 + n_g1)), lam)
        s_ac = sub_dtn(l2_loc, m2, ac_int, ac_bnd, lam)
        s_kc = sub_dtn(l3_loc, m3, list(range(n_g2, n_g2 + n_i3)), list(range(n_g2)), lam)

        max_sym_err = max(max_sym_err, np.linalg.norm(s_ac - s_ac.T))
        s11 = s_ac[:n_g1, :n_g1]
        s12 = s_ac[:n_g1, n_g1:]
        s21 = s_ac[n_g1:, :n_g1]
        s22 = s_ac[n_g1:, n_g1:]

        s_load = s22 - s21 @ np.linalg.solve(s_gg + s11, s12)
        svs = np.linalg.svd(s_kc + s_load, compute_uv=False)
        max_sec_sv = max(max_sec_sv, svs[-1] / svs[0])
        checked += 1

    # Control: away from the spectrum the secular matrix is nonsingular
    lam_off = 0.5 * (evals_glob[2] + evals_glob[3])
    s_gg = sub_dtn(l1_loc, m1, list(range(n_i1)), list(range(n_i1, n_i1 + n_g1)), lam_off)
    s_ac = sub_dtn(l2_loc, m2, ac_int, ac_bnd, lam_off)
    s_kc = sub_dtn(l3_loc, m3, list(range(n_g2, n_g2 + n_i3)), list(range(n_g2)), lam_off)
    s_load = s_ac[n_g1:, n_g1:] - s_ac[n_g1:, :n_g1] @ np.linalg.solve(
        s_gg + s_ac[:n_g1, :n_g1], s_ac[:n_g1, n_g1:])
    svs_off = np.linalg.svd(s_kc + s_load, compute_uv=False)
    max_off_sv_ratio = svs_off[-1] / svs_off[0]

    # Foster monotonicity dS_AC/dlam < 0 at a non-pole value
    lam0 = 0.25
    eps = 1e-6
    s_p = sub_dtn(l2_loc, m2, ac_int, ac_bnd, lam0 + eps)
    s_m = sub_dtn(l2_loc, m2, ac_int, ac_bnd, lam0 - eps)
    ds_dlam = (s_p - s_m) / (2.0 * eps)
    foster_max_eig = np.max(np.linalg.eigvalsh(0.5 * (ds_dlam + ds_dlam.T)))

    # Cauchy-Schwarz mediator overlap bound below the lowest Dirichlet pole of AC
    ac_g1 = list(range(n_g1))
    ac_g2 = list(range(n_g1 + n_i2, n_g1 + n_i2 + n_g2))
    a_ii0 = l2_loc[np.ix_(ac_int, ac_int)]
    lam_pole_min = np.min(np.linalg.eigvalsh(a_ii0))
    lam_below = 0.5 * lam_pole_min
    a_inv = np.linalg.inv(a_ii0 - lam_below * np.eye(n_i2))
    v1 = l2_loc[np.ix_(ac_int, ac_g1)] @ np.array([1.0, -0.5])
    v2 = l2_loc[np.ix_(ac_int, ac_g2)] @ np.array([0.7, 1.2])
    lhs_cs = (v1 @ a_inv @ v2) ** 2
    rhs_cs = (v1 @ a_inv @ v1) * (v2 @ a_inv @ v2)

    ok = (
        checked == 6
        and max_sym_err < 1e-11
        and max_sec_sv < 1e-6
        and max_off_sv_ratio > 1e-4
        and foster_max_eig < -1e-6
        and lhs_cs <= rhs_cs + 1e-12
    )
    msg = (
        "sym_err=%.2e, sec_sv_rel=%.2e (off-spectrum %.2e), max_eig(dS/dlam)=%.4f, CS_ratio=%.4f"
        % (max_sym_err, max_sec_sv, max_off_sv_ratio, foster_max_eig, lhs_cs / rhs_cs)
    )
    return ok, msg


def check_08_kc_doorway_overlap_quadrature():
    """Theorem 5(a): exact doorway overlap formula matches 2D Gauss-Legendre quadrature."""
    pts, wts = np.polynomial.legendre.leggauss(24)
    xs = 0.5 * (KC_DOOR_X2 - KC_DOOR_X1) * pts + 0.5 * (KC_DOOR_X2 + KC_DOOR_X1)
    wx = 0.5 * (KC_DOOR_X2 - KC_DOOR_X1) * wts
    zs = 0.5 * (KC_DOOR_Z2 - KC_DOOR_Z1) * pts + 0.5 * (KC_DOOR_Z2 + KC_DOOR_Z1)
    wz = 0.5 * (KC_DOOR_Z2 - KC_DOOR_Z1) * wts

    max_err = 0.0
    y_even_coupled = y_odd_coupled = x_odd_coupled = z_odd_coupled = False

    for nx in range(5):
        for ny in range(3):
            for nz in range(3):
                if nx == 0 and ny == 0 and nz == 0:
                    continue
                g_exact = kc_doorway_overlap(nx, ny, nz)
                ex = 1.0 if nx == 0 else 2.0
                ey = 1.0 if ny == 0 else 2.0
                ez = 1.0 if nz == 0 else 2.0
                norm = math.sqrt((ex * ey * ez) / (L_KC * W_KC * H_KC))
                val_x = np.sum(wx * np.cos(nx * math.pi * xs / L_KC))
                val_z = np.sum(wz * np.cos(nz * math.pi * zs / H_KC))
                g_quad = norm * val_x * val_z
                max_err = max(max_err, abs(g_exact - g_quad))
                if abs(g_exact) > 1e-4:
                    if ny % 2 == 0:
                        y_even_coupled = True
                    else:
                        y_odd_coupled = True
                    if nx % 2 == 1:
                        x_odd_coupled = True
                    if nz % 2 == 1:
                        z_odd_coupled = True

    ok = max_err < 1e-13 and y_even_coupled and y_odd_coupled and x_odd_coupled and z_odd_coupled
    return ok, "max_quad_err=%.2e, all_parities_coupled=%s" % (
        max_err, y_even_coupled and y_odd_coupled and x_odd_coupled and z_odd_coupled)


def check_09_kc_bright_dark_degeneracy_splitting():
    """Theorem 5(b): rank-1 doorway loading splits GP-7 doublets into bright and dark states."""
    beta = 0.05  # illustrative reactance loading coefficient
    ratios = []
    max_dark_err = 0.0
    max_bright_err = 0.0
    max_degen_err = 0.0

    for k_idx in (0, 1, 2, 3):
        # Degeneracy of (2,2,k) and (4,1,k) at the surveyed 2:1 floor ratio
        q_a = (2 / L_KC) ** 2 + (2 / W_KC) ** 2 + (k_idx / H_KC) ** 2
        q_b = (4 / L_KC) ** 2 + (1 / W_KC) ** 2 + (k_idx / H_KC) ** 2
        max_degen_err = max(max_degen_err, abs(q_a - q_b) / q_a)

        ga = kc_doorway_overlap(2, 2, k_idx)
        gb = kc_doorway_overlap(4, 1, k_idx)
        ratios.append(abs(ga / gb))

        g_vec = np.array([ga, gb])
        dh = beta * np.outer(g_vec, g_vec)
        evals, evecs = np.linalg.eigh(dh)
        max_dark_err = max(max_dark_err, abs(evals[0]), abs(g_vec @ evecs[:, 0]))
        expected_bright = beta * (ga ** 2 + gb ** 2)
        max_bright_err = max(max_bright_err, abs(evals[1] - expected_bright))

    ratio_spread = max(ratios) - min(ratios)
    ok = (
        max_degen_err < 1e-12
        and max_dark_err < 1e-14
        and max_bright_err < 1e-14
        and ratio_spread < 1e-12
    )
    msg = (
        "degen_err=%.1e, dark_err=%.2e, bright_err=%.2e, |g_22k/g_41k|=%.4f (k-spread=%.2e)"
        % (max_degen_err, max_dark_err, max_bright_err, ratios[0], ratio_spread)
    )
    return ok, msg


def check_10_global_3chamber_cascade_passivity():
    """Theorem 6: full GG -> P1 -> AC(3 grooves) -> P2 -> KC cascade is passive and reciprocal."""
    j_mat = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
    a_p1 = W_P1 * H_P1
    a_p2 = W_P2 * H_P2
    a_ac = W1_AC * H_WAINSCOT + W2_AC * (H_AC - H_WAINSCOT)
    a_kc = W_KC * H_KC

    max_unit_err = 0.0
    max_rec_err = 0.0
    max_asym_err = 0.0
    max_lossy_norm = 0.0
    max_loss = 0.0

    freqs = np.linspace(5.0, 150.0, 100)
    for freq in freqs:
        k = 2.0 * math.pi * freq / C_AIR
        y_g = k * GROOVE_VOL_PAIR
        m_tot = (
            transfer_duct(A_GG, L_GG, k)
            @ transfer_duct(a_p1, L_P1, k)
            @ transfer_duct(a_ac, 0.30 * L_AC, k)
            @ transfer_shunt(y_g)
            @ transfer_duct(a_ac, 0.23 * L_AC, k)
            @ transfer_shunt(y_g)
            @ transfer_duct(a_ac, 0.23 * L_AC, k)
            @ transfer_shunt(y_g)
            @ transfer_duct(a_ac, 0.24 * L_AC, k)
            @ transfer_duct(a_p2, L_P2, k)
            @ transfer_duct(a_kc, L_KC, k)
        )
        s_tot = transfer_to_scattering(m_tot, A_GG, a_kc)
        max_unit_err = max(max_unit_err, np.linalg.norm(s_tot.conj().T @ s_tot - np.eye(2)))
        max_rec_err = max(max_rec_err, abs(s_tot[0, 1] - s_tot[1, 0]))
        max_asym_err = max(max_asym_err, abs(abs(s_tot[0, 1]) - abs(s_tot[1, 0])))
        if np.linalg.norm(m_tot.conj().T @ j_mat @ m_tot - j_mat) > 1e-9:
            return False, "J-unitarity violated at f=%.2f Hz" % (freq,)

        # Passive damping: a conductive shunt draws flow g*p in phase, i.e. iY = kV*i + g,
        # so Y = k V - i*g with g > 0; then S^dag S <= I (strict loss)
        m_lossy = (
            transfer_duct(a_ac, 0.5 * L_AC, k)
            @ transfer_shunt(y_g - 0.05j * a_ac)
            @ transfer_duct(a_ac, 0.5 * L_AC, k)
        )
        s_l = transfer_to_scattering(m_lossy, a_ac, a_ac)
        max_lossy_norm = max(max_lossy_norm, np.linalg.norm(s_l, 2))
        max_loss = max(max_loss, 1.0 - np.min(np.linalg.eigvalsh(s_l.conj().T @ s_l)))
        max_rec_err = max(max_rec_err, abs(s_l[0, 1] - s_l[1, 0]))

    ok = (
        max_unit_err < 1e-9
        and max_rec_err < 1e-9
        and max_asym_err < 1e-9
        and max_lossy_norm <= 1.0 + 1e-12
        and max_loss > 1e-3
    )
    msg = (
        "unit_err=%.2e, rec_err=%.2e, max(|S12|-|S21|)=%.2e, lossy ||S||=%.6f, max absorbed=%.4f (no acoustic diode)"
        % (max_unit_err, max_rec_err, max_asym_err, max_lossy_norm, max_loss)
    )
    return ok, msg


def main():
    checks = [
        ("01_isometry_group_no_z3", check_01_isometry_group_no_z3),
        ("02_stepped_section_analytic_bounds", check_02_stepped_section_analytic_bounds),
        ("03_stepped_section_fv_eigenmodes", check_03_stepped_section_fv_eigenmodes),
        ("04_three_groove_passivity_and_bound", check_04_three_groove_passivity_and_bound),
        ("05_z3_projector_and_gp4_sidelobes", check_05_z3_projector_and_gp4_sidelobes),
        ("06_low_passage_single_mode_bottleneck", check_06_low_passage_single_mode_bottleneck),
        ("07_coupled_3subdomain_dtn_schur", check_07_coupled_3subdomain_dtn_schur),
        ("08_kc_doorway_overlap_quadrature", check_08_kc_doorway_overlap_quadrature),
        ("09_kc_bright_dark_degeneracy_splitting", check_09_kc_bright_dark_degeneracy_splitting),
        ("10_global_3chamber_cascade_passivity", check_10_global_3chamber_cascade_passivity),
    ]

    print("GP-10: Antechamber spectral selection and the coupled junction")
    print("=" * 78)
    passed = 0
    for name, fn in checks:
        ok, detail = fn()
        status = "PASS" if ok else "FAIL"
        print("[%s] %s: %s" % (status, name, detail))
        if ok:
            passed += 1

    print("=" * 78)
    print("GP-10: %d/%d checks passed" % (passed, len(checks)))
    sys.exit(0 if passed == len(checks) else 1)


if __name__ == "__main__":
    main()
