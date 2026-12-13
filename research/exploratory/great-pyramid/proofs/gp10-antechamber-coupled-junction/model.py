"""GP-10 model: inputs, the stepped Antechamber section, 1D acoustic networks,
domain-decomposition algebra and King's Chamber doorway overlaps.

Every function is used by verify_gp10_antechamber_junction.py, tests/ and
generate_figures.py. Rigid walls, linear stationary homogeneous air, exp(+i w t).
ASCII only.
"""
import math

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh

# ---------------------------------------------------------------------------
# Input register (see SOURCES.md)
# ---------------------------------------------------------------------------
INCH = 0.0254
CUBIT = 20.632 * INCH
C = 343.0

# Tier P, metrics/METRICS.md
L_AC = 116.3 * INCH          # Petrie sec. 48, N-S length
W2_AC = 65.0 * INCH          # Petrie sec. 48, E-W breadth above the wainscots
H_AC = 149.35 * INCH         # Petrie sec. 48, height
H_PASS_MAX = 48.6 * INCH     # Petrie sec. 150, largest passage height recorded
L_KC = 412.24 * INCH         # Petrie sec. 155, E-W
W_KC = 206.12 * INCH         # Petrie sec. 155, N-S
H_KC = 230.09 * INCH         # Petrie sec. 155, floor to ceiling
KC_TOL = 0.12 * INCH         # Petrie sec. 155, length and width tolerance

# GP-9 ideal gallery
A_GG = (318.0 / 7.0) * CUBIT ** 2
L_GG = 88.0 * CUBIT

# Appendix E (Petrie sec. 154), queued for metrics/dataset.py
W1_AC = 41.325 * INCH        # midpoint of 41.2-41.45 in between the wainscots
H_W = 103.01 * INCH          # east wainscot height

# Illustrative, pending verbatim Petrie sec. 47-52
L_P1, W_P1, H_P1 = 52.0 * INCH, 41.5 * INCH, 43.0 * INCH
L_P2, W_P2, H_P2 = 100.5 * INCH, 41.5 * INCH, 42.0 * INCH
GROOVE_B = 21.6 * INCH       # groove width along the N-S axis
GROOVE_D = 4.0 * INCH        # groove depth into each wainscot
GROOVE_H = H_W               # grooves run the wainscot height
GROOVE_DA = 2.0 * GROOVE_D * GROOVE_H      # added section area, E + W groove
GROOVE_V = GROOVE_DA * GROOVE_B            # volume of one groove pair
GROOVE_PITCH = 26.8 * INCH   # centre-to-centre spacing
DOOR_X1 = 10.0 * INCH        # doorway, north wall, measured from the E wall
DOOR_X2 = DOOR_X1 + W_P2
DOOR_Z2 = H_P2

A_AC = W1_AC * H_W + W2_AC * (H_AC - H_W)  # Antechamber section area


def hz(lam):
    """Cutoff (Hz) of a transverse eigenvalue lam (1/m^2)."""
    return C * math.sqrt(max(lam, 0.0)) / (2.0 * math.pi)


# ---------------------------------------------------------------------------
# Theorem 1: stepped section
# ---------------------------------------------------------------------------
def section_moments(w1=W1_AC, w2=W2_AC, hw=H_W, h=H_AC):
    """Exact (A, M1, M2, X2) of the symmetric two-tier section; w1, w2 full widths."""
    a1, a2 = w1 / 2.0, w2 / 2.0
    area = w1 * hw + w2 * (h - hw)
    m1 = a1 * hw ** 2 + a2 * (h ** 2 - hw ** 2)
    m2 = (2.0 / 3.0) * (a1 * hw ** 3 + a2 * (h ** 3 - hw ** 3))
    x2 = (2.0 / 3.0) * (a1 ** 3 * hw + a2 ** 3 * (h - hw))
    return area, m1, m2, x2


def band(w1=W1_AC, w2=W2_AC, hw=H_W, h=H_AC):
    """Theorem 1(b) in Hz: (f_e1 upper bound, f_o1 lower bound, f_o1 upper bound)."""
    a, m1, m2, x2 = section_moments(w1, w2, hw, h)
    return hz(a / (m2 - m1 ** 2 / a)), hz((math.pi / w2) ** 2), hz(a / x2)


def section_fv(r=1, w1=W1_AC, w2=W2_AC, hw_east=H_W, hw_west=None, h=H_AC, k=12):
    """Mesh-aligned finite-volume Neumann modes of the section.

    The tensor grid has lines at x = +-w1/2, +-w2/2 and at both wainscot tops,
    so the stepped boundary is represented exactly. r is the refinement level.
    Returns (lams, vecs, perm, mass, xy): perm is the exact reflection x -> -x
    when the section is symmetric (hw_west None or equal to hw_east), else None;
    mass holds the cell areas and xy the cell centres.
    """
    hw_west = hw_east if hw_west is None else hw_west
    nx_side, nx_mid = 6 * r, 12 * r
    if w2 > w1:
        xe = np.concatenate([
            np.linspace(-w2 / 2, -w1 / 2, nx_side + 1),
            np.linspace(-w1 / 2, w1 / 2, nx_mid + 1)[1:],
            np.linspace(w1 / 2, w2 / 2, nx_side + 1)[1:],
        ])
    else:
        xe = np.linspace(-w1 / 2, w1 / 2, nx_mid + 1)
    lo, hi = sorted({hw_east, hw_west}), h
    yb = [0.0] + lo + [hi]
    ye = np.array([0.0])
    for a, b in zip(yb[:-1], yb[1:]):
        n = max(1, int(round(18 * r * (b - a) / h)))
        ye = np.concatenate([ye, np.linspace(a, b, n + 1)[1:]])
    xc, yc = 0.5 * (xe[1:] + xe[:-1]), 0.5 * (ye[1:] + ye[:-1])
    dx, dy = np.diff(xe), np.diff(ye)
    nx, ny = len(xc), len(yc)

    def inside(x, y):
        if abs(x) <= w1 / 2:
            return True
        return y >= (hw_west if x < 0 else hw_east)

    act = np.array([[inside(xc[i], yc[j]) for i in range(nx)] for j in range(ny)])
    idx = -np.ones((ny, nx), dtype=int)
    idx[act] = np.arange(act.sum())
    rows, cols, vals, mass = [], [], [], np.zeros(act.sum())
    for j in range(ny):
        for i in range(nx):
            u = idx[j, i]
            if u < 0:
                continue
            mass[u] = dx[i] * dy[j]
            diag = 0.0
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ni, nj = i + di, j + dj
                if not (0 <= ni < nx and 0 <= nj < ny) or idx[nj, ni] < 0:
                    continue
                if di:
                    t = dy[j] / (0.5 * (dx[i] + dx[ni]))
                else:
                    t = dx[i] / (0.5 * (dy[j] + dy[nj]))
                rows.append(u); cols.append(idx[nj, ni]); vals.append(-t)
                diag += t
            rows.append(u); cols.append(u); vals.append(diag)
    n = act.sum()
    lap = sparse.csc_matrix((vals, (rows, cols)), shape=(n, n))
    mm = sparse.diags(mass).tocsc()
    lams, vecs = eigsh(lap, k=k, M=mm, sigma=-1e-3, which="LM")
    order = np.argsort(lams)
    lams, vecs = lams[order], vecs[:, order]
    perm = None
    if hw_west == hw_east:
        perm = np.array([idx[j, nx - 1 - i] for j in range(ny) for i in range(nx) if idx[j, i] >= 0])
    xy = np.array([(xc[i], yc[j]) for j in range(ny) for i in range(nx) if idx[j, i] >= 0])
    return lams, vecs, perm, mass, xy


def probe_overlaps(vecs, mass, xy):
    """Per mode, |<x, phi>| and |<y - ybar, phi>| (odd and even probes), normalised."""
    x, y = xy[:, 0], xy[:, 1]
    y = y - np.sum(mass * y) / mass.sum()
    out = []
    for v in vecs.T:
        nv = math.sqrt(np.sum(mass * v * v))
        out.append((abs(np.sum(mass * x * v)) / nv / math.sqrt(np.sum(mass * x * x)),
                    abs(np.sum(mass * y * v)) / nv / math.sqrt(np.sum(mass * y * y))))
    return np.array(out)


def classify(lams, vecs, perm, mass):
    """Split nonzero modes into even/odd lists; return (even, odd, max parity error)."""
    even, odd, err = [], [], 0.0
    for lam, v in zip(lams[1:], vecs[:, 1:].T):
        nv = math.sqrt(np.sum(mass * v * v))
        e, o = np.sqrt(np.sum(mass * (v[perm] - v) ** 2)) / nv, np.sqrt(np.sum(mass * (v[perm] + v) ** 2)) / nv
        (even if e < o else odd).append(lam)
        err = max(err, min(e, o))
    return even, odd, err


# ---------------------------------------------------------------------------
# Theorems 2, 3, 6: 1D networks in the state (p, rho c U)
# ---------------------------------------------------------------------------
J = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)


def duct(area, length, k):
    ck, sk = math.cos(k * length), math.sin(k * length)
    return np.array([[ck, 1j * sk / area], [1j * area * sk, ck]], dtype=complex)


def shunt(y):
    """Side branch drawing rho c U = i Y p. Lossless: Y real. Passive: Y = kV - i g, g >= 0."""
    return np.array([[1.0, 0.0], [1j * y, 1.0]], dtype=complex)


def chain(*mats):
    m = np.eye(2, dtype=complex)
    for x in mats:
        m = m @ x
    return m


def scatter(m, a_left, a_right):
    """Power-normalised S (incoming a_L+, a_R-; outgoing a_L-, a_R+) of left-from-right M."""
    sl, sr = math.sqrt(a_left), math.sqrt(a_right)
    pl = np.array([[1 / sl, 1 / sl], [sl, -sl]], dtype=complex)
    pr = np.array([[1 / sr, 1 / sr], [sr, -sr]], dtype=complex)
    t = np.linalg.inv(pl) @ m @ pr
    s21 = 1.0 / t[0, 0]
    s11 = t[1, 0] / t[0, 0]
    s22 = -t[0, 1] / t[0, 0]
    s12 = t[1, 1] - t[1, 0] * t[0, 1] / t[0, 0]
    return np.array([[s11, s12], [s21, s22]], dtype=complex)


def eta_shunt(y, area):
    """Hyperbolic size of a shunt in a duct of the given area."""
    return math.asinh(abs(y) / (2.0 * area))


def eta_segment(area_seg, length, k, area):
    """Hyperbolic size of a uniform segment of area area_seg between leads of area."""
    m = area_seg / area
    return math.asinh(0.5 * abs(m - 1.0 / m) * abs(math.sin(k * length)))


def grooves(k, model="segment", pitch=GROOVE_PITCH, lead=0.3, area=A_AC):
    """Three groove pairs on the Antechamber duct; returns (M, sum of eta).

    model "segment": each groove pair is an exact widened segment of area
    area + GROOVE_DA and length GROOVE_B (the physical model of a groove open
    along its face). model "compliance": the shunt Y = k GROOVE_V alone, which
    omits the segment's reduced series inertance and so gives only about half
    its low-frequency reflection amplitude (kept as GP-9's comparison model).
    """
    gap = pitch - GROOVE_B
    mats, eta = [duct(area, lead, k)], 0.0
    for j in range(3):
        if model == "segment":
            mats.append(duct(area + GROOVE_DA, GROOVE_B, k))
            eta += eta_segment(area + GROOVE_DA, GROOVE_B, k, area)
        else:
            mats.append(shunt(k * GROOVE_V))
            eta += eta_shunt(k * GROOVE_V, area)
        mats.append(duct(area, gap if j < 2 else lead, k))
    return chain(*mats), eta


def full_chain(k, y_extra=0.0):
    """Illustrative 1D chain gallery -> P1 -> Antechamber -> P2 -> King's Chamber.

    The King's Chamber is entered through its north wall, so its plane-wave
    axis is N-S: length W_KC, section L_KC x H_KC. y_extra adds a shunt at
    the Antechamber's mid-length (use Y = -i g for a passive loss).
    """
    m_ac, _ = grooves(k, lead=0.5 * (L_AC - 2 * GROOVE_PITCH - GROOVE_B))
    m = chain(duct(A_GG, L_GG, k), duct(W_P1 * H_P1, L_P1, k), m_ac,
              shunt(y_extra), duct(W_P2 * H_P2, L_P2, k), duct(L_KC * H_KC, W_KC, k))
    return scatter(m, A_GG, L_KC * H_KC)


def passage_cutoff(w, h):
    return C / (2.0 * max(w, h))


def evanescent(f, length, w, h):
    lam = (math.pi / max(w, h)) ** 2
    k = 2.0 * math.pi * f / C
    return math.exp(-length * math.sqrt(lam - k * k))


# ---------------------------------------------------------------------------
# Theorem 4: domain decomposition on a weighted graph
# ---------------------------------------------------------------------------
def random_laplacian(n, rng):
    w = rng.uniform(0.5, 2.0, size=(n, n))
    w = 0.5 * (w + w.T)
    np.fill_diagonal(w, 0.0)
    return np.diag(w.sum(axis=1)) - w


def schur(l_sub, m_sub, interior, boundary, lam):
    a = l_sub - lam * np.diag(m_sub)
    ii, ib = np.ix_(interior, interior), np.ix_(interior, boundary)
    bi, bb = np.ix_(boundary, interior), np.ix_(boundary, boundary)
    return a[bb] - a[bi] @ np.linalg.solve(a[ii], a[ib])


class ThreeDomains:
    """Gallery (interior n1, aperture g1), Antechamber (g1, n2, g2), chamber (g2, n3)."""

    def __init__(self, seed, n1=6, g1=2, n2=5, g2=2, n3=6):
        rng = np.random.default_rng(seed)
        self.n = (n1, g1, n2, g2, n3)
        self.l1 = random_laplacian(n1 + g1, rng)
        self.l2 = random_laplacian(g1 + n2 + g2, rng)
        self.l3 = random_laplacian(g2 + n3, rng)
        self.m1 = np.r_[np.ones(n1), 0.5 * np.ones(g1)]
        self.m2 = np.r_[0.5 * np.ones(g1), np.ones(n2), 0.5 * np.ones(g2)]
        self.m3 = np.r_[0.5 * np.ones(g2), np.ones(n3)]
        tot = sum(self.n)
        lg = np.zeros((tot, tot))
        i1 = list(range(0, n1 + g1))
        i2 = list(range(n1, n1 + g1 + n2 + g2))
        i3 = list(range(n1 + g1 + n2, tot))
        lg[np.ix_(i1, i1)] += self.l1
        lg[np.ix_(i2, i2)] += self.l2
        lg[np.ix_(i3, i3)] += self.l3
        self.global_eigs = np.linalg.eigvalsh(lg)
        self.ac_int = list(range(g1, g1 + n2))
        self.ac_bnd = list(range(g1)) + list(range(g1 + n2, g1 + n2 + g2))

    def maps(self, lam):
        n1, g1, n2, g2, n3 = self.n
        s_gg = schur(self.l1, self.m1, list(range(n1)), list(range(n1, n1 + g1)), lam)
        s_ac = schur(self.l2, self.m2, self.ac_int, self.ac_bnd, lam)
        s_kc = schur(self.l3, self.m3, list(range(g2, g2 + n3)), list(range(g2)), lam)
        return s_gg, s_ac, s_kc

    def reduced(self, lam):
        g1 = self.n[1]
        s_gg, s_ac, s_kc = self.maps(lam)
        load = s_ac[g1:, g1:] - s_ac[g1:, :g1] @ np.linalg.solve(s_gg + s_ac[:g1, :g1], s_ac[:g1, g1:])
        return s_kc + load

    def full(self, lam):
        g1 = self.n[1]
        s_gg, s_ac, s_kc = self.maps(lam)
        s = s_ac.copy()
        s[:g1, :g1] += s_gg
        s[g1:, g1:] += s_kc
        return s


# ---------------------------------------------------------------------------
# Theorem 5: King's Chamber modes and doorway overlaps
# ---------------------------------------------------------------------------
def cos_integral(m, a, b, length):
    if m == 0:
        return b - a
    return length / (m * math.pi) * (math.sin(m * math.pi * b / length) - math.sin(m * math.pi * a / length))


def kc_norm(n):
    eps = np.prod([1.0 if q == 0 else 2.0 for q in n])
    return math.sqrt(eps / (L_KC * W_KC * H_KC))


def overlap(n, x1=DOOR_X1, x2=DOOR_X2, z2=DOOR_Z2):
    """Exact integral of the normalised mode n = (nx, ny, nz) over the doorway on y = 0."""
    nx, ny, nz = n
    return kc_norm(n) * cos_integral(nx, x1, x2, L_KC) * cos_integral(nz, 0.0, z2, H_KC)


def kc_freq(n, l=L_KC, w=W_KC, h=H_KC):
    return 0.5 * C * math.sqrt((n[0] / l) ** 2 + (n[1] / w) ** 2 + (n[2] / h) ** 2)


def doublet_split_bound(k):
    """Largest |f(2,2,k) - f(4,1,k)| over the sec. 155 tolerance box of L and W."""
    best = 0.0
    for dl in (-KC_TOL, KC_TOL):
        for dw in (-KC_TOL, KC_TOL):
            l, w = L_KC + dl, W_KC + dw
            best = max(best, abs(kc_freq((2, 2, k), l, w) - kc_freq((4, 1, k), l, w)))
    return best
