"""Epicyclic (Poisson) series fitting over the whole kernel span.

Model for one 3-vector signal over [t0, t1], with tc the midpoint,
h the half-span, s = (t - tc)/h in [-1, 1] and tau = t - tc:

    r(t) = sum_p  c_p T_p(s)                                 (deferent drift)
         + sum_j sum_{p<=P_j} T_p(s) [a_jp cos(w_j tau) + b_jp sin(w_j tau)]

Each frequency w_j is an epicycle.  T_p(s) with p >= 1 lets the epicycle's
radius vectors drift slowly: a degree-P_j modulation is equivalent to a
cluster of slower epicycles riding on w_j (sidebands closer together than
the span can resolve).  A "shift" in an orbit -- precession, a long-period
inequality, tidal drift in the Moon's longitude -- is absorbed here without
spending new lines.

Discovery (NAFF-style, batched):
  1. least-squares fit of the current dictionary (QR + residual refinement),
  2. Blackman-Harris windowed, zero-padded FFT of the residual,
  3. every residual peak within ~4 decades of the strongest becomes either
     a NEW epicycle at its refined, off-grid frequency or, if it sits within
     a resolution width of an existing epicycle, raises that epicycle's
     slow-modulation degree (the shift is a slower epicycle).
"""

import os
from dataclasses import dataclass, field

import numpy as np
import scipy.linalg as sla
from numpy.polynomial import chebyshev as C

RIDGE = 1e-13  # Tikhonov weight on equilibrated columns


@dataclass
class Series:
    tc: float
    h: float
    secular_deg: int
    omega: np.ndarray  # (M,)
    deg: np.ndarray  # (M,) int
    coef: np.ndarray | None = None  # (K, 3)
    info: dict = field(default_factory=dict)

    @property
    def ncols(self):
        return self.secular_deg + 1 + 2 * int((self.deg + 1).sum())

    def design(self, t):
        t = np.asarray(t, dtype=np.float64)
        s = (t - self.tc) / self.h
        tau = t - self.tc
        pmax = max(self.secular_deg, int(self.deg.max(initial=0)))
        T = C.chebvander(s, pmax)
        A = np.empty((t.size, self.ncols))
        A[:, : self.secular_deg + 1] = T[:, : self.secular_deg + 1]
        col = self.secular_deg + 1
        if self.omega.size:
            ph = tau[:, None] * self.omega[None, :]
            cs, sn = np.cos(ph), np.sin(ph)
            for p in range(int(self.deg.max()) + 1):
                sel = self.deg >= p
                m = int(sel.sum())
                A[:, col : col + m] = cs[:, sel] * T[:, p : p + 1]
                A[:, col + m : col + 2 * m] = sn[:, sel] * T[:, p : p + 1]
                col += 2 * m
        return A

    def __call__(self, t, chunk=8192):
        t = np.asarray(t, dtype=np.float64)
        out = np.empty((t.size, 3))
        for lo in range(0, t.size, chunk):
            out[lo : lo + chunk] = self.design(t[lo : lo + chunk]) @ self.coef
        return out

    def amplitudes(self):
        m0 = self.secular_deg + 1
        M = self.omega.size
        a = np.linalg.norm(self.coef[m0 : m0 + M], axis=1)
        b = np.linalg.norm(self.coef[m0 + M : m0 + 2 * M], axis=1)
        return np.hypot(a, b)


def col_index(S):
    """Map (line j, degree p, cos/sin) -> column for the layout of S."""
    idx = {}
    col = S.secular_deg + 1
    for p in range(int(S.deg.max(initial=-1)) + 1):
        lines = np.flatnonzero(S.deg >= p)
        m = lines.size
        for n, j in enumerate(lines):
            idx[(float(S.omega[j]), p, 0)] = col + n
            idx[(float(S.omega[j]), p, 1)] = col + m + n
        col += 2 * m
    return idx


def remap(old, new):
    """Carry the previous model's coefficients into the new basis where they exist."""
    c = np.zeros((new.ncols, 3))
    if old is None or old.coef is None:
        return c
    k = min(old.secular_deg, new.secular_deg) + 1
    c[:k] = old.coef[:k]
    oi, ni = col_index(old), col_index(new)
    for key, col in oi.items():
        if key in ni:
            c[ni[key]] = old.coef[col]
    return c


def solve_sub(S, t, x, fit_ratio, rng, chunk=None, ridge=RIDGE, n_fixed=0, anchor=None):
    """Large-K solver: random subsample + streamed QR of [A | r], anchored.

    Rows: a random subset of size ~fit_ratio * K of the dense grid (random
    epochs cannot alias coherently) plus all n_fixed edge/node samples.
    The previous model (`anchor`) is mapped into the new basis and only the
    correction to its residual is solved, so the QR's cond*eps error acts
    on metres, not on the 1e9 km signal.  R and Q^T r are accumulated chunk
    by chunk from [ridge*I 0; A_1 r_1; A_2 r_2; ...]: memory O(K^2).
    Returns the residual on the full grid.
    """
    K = S.ncols
    m = t.size - n_fixed
    n = min(m, int(fit_ratio * K) + 64)
    idx = np.sort(rng.choice(m, n, replace=False)) if n < m else np.arange(m)
    idx = np.concatenate([idx, np.arange(m, t.size)])
    n = idx.size
    ts, xs = t[idx], x[idx]
    # one blocked LAPACK QR when the stacked system fits, else streamed chunks
    mem = float(os.environ.get("EPI_QR_MEM", 1.5e9))  # peak RSS is ~3x this
    chunk = chunk or (n if (n + K) * (K + 3) * 8 <= mem else max(1024, K // 2))
    c0 = remap(anchor, S)
    d = np.zeros(K)
    for lo in range(0, n, chunk):
        d += (S.design(ts[lo : lo + chunk]) ** 2).sum(0)
    d = np.sqrt(d)
    d[d == 0] = 1
    W = np.zeros((K, K + 3))
    W[:, :K] = ridge * np.eye(K)
    W[:, K:] = -ridge * (c0 * d[:, None])  # ridge acts on the total coefficients
    for lo in range(0, n, chunk):
        A = S.design(ts[lo : lo + chunk])
        m_ = A.shape[0]
        block = np.empty((K + 3 + m_, K + 3))  # one stacked buffer, no temporaries
        block[: K + 3] = W if W.shape[0] == K + 3 else np.vstack([W, np.zeros((K + 3 - W.shape[0], K + 3))])
        block[K + 3 :, K:] = xs[lo : lo + chunk] - A @ c0
        A /= d
        block[K + 3 :, :K] = A
        del A, W
        W = sla.qr(block, mode="r", overwrite_a=True, check_finite=False)[0][: K + 3]
        del block
    dc = sla.solve_triangular(W[:K, :K], W[:K, K:], check_finite=False)
    S.coef = c0 + dc / d[:, None]
    return x - S(t)


def solve_lsqr(S, t, x, fit_ratio, rng, n_fixed=0, anchor=None, iters=400, ridge=RIDGE):
    """Very large K: anchored correction by LSQR on a float32 design.

    With the previous model as anchor the correction only has to shrink an
    already small residual ~100x, so 1e-7 (float32) design precision and an
    iterative solver suffice; the outer discovery loop is the refinement.
    Cost per LSQR step ~ 2 n K flops instead of ~13 K^3 for a QR.
    """
    from scipy.sparse.linalg import LinearOperator, lsqr

    K = S.ncols
    m = t.size - n_fixed
    n = min(m, int(fit_ratio * K) + 64)
    idx = np.sort(rng.choice(m, n, replace=False)) if n < m else np.arange(m)
    idx = np.concatenate([idx, np.arange(m, t.size)])
    ts, xs = t[idx], x[idx]
    c0 = remap(anchor, S)
    A = np.empty((idx.size, K), dtype=np.float32)
    r = np.empty((idx.size, 3))
    for lo in range(0, idx.size, 4096):
        D = S.design(ts[lo : lo + 4096])
        r[lo : lo + 4096] = xs[lo : lo + 4096] - D @ c0
        A[lo : lo + 4096] = D
    d = np.sqrt(np.einsum("ij,ij->j", A, A, dtype=np.float64))
    d[d == 0] = 1
    A /= d.astype(np.float32)
    op = LinearOperator((idx.size, K), dtype=np.float64,
                        matvec=lambda v: A @ v.astype(np.float32),
                        rmatvec=lambda u: A.T @ u.astype(np.float32))
    # independent rows to check that the correction generalises off-sample
    vi = rng.choice(m, min(m, 20000), replace=False)
    base = np.sqrt(((x[vi] - (anchor(t[vi]) if anchor is not None else 0)) ** 2).sum(1)).max()
    for damp in (1e-5, 1e-3, 1e-1):
        dc = np.zeros((K, 3))
        for k in range(3):
            dc[:, k] = lsqr(op, r[:, k], damp=damp, atol=1e-8, btol=1e-8, iter_lim=iters)[0]
        c = c0 + dc / d[:, None]
        if np.sqrt(((x[vi] - _eval(S, t[vi], c)) ** 2).sum(1)).max() < base:
            break
    else:
        c = c0  # no damping helped: keep the anchor
    S.coef = c
    return x - S(t)


def _eval(S, t, c, chunk=8192):
    out = np.empty((t.size, 3))
    for lo in range(0, t.size, chunk):
        out[lo : lo + chunk] = S.design(t[lo : lo + chunk]) @ c
    return out


def correct(S, t, x, rounds=3, n_fixed=0, seed=7, log=None):
    """Anchored refinement of an existing model on (t, x): solve for the
    correction to the residual and add it, a few rounds.  In-memory QR when
    the design fits, LSQR on float32 otherwise."""
    rng = np.random.default_rng(seed)
    for k in range(rounds):
        r = x - S(t)
        if log:
            log(f"  correct round {k}: max {np.sqrt((r**2).sum(1)).max()*1e3:.4f} m")
        T = Series(S.tc, S.h, S.secular_deg, S.omega, S.deg, None)
        if t.size * S.ncols <= 1.5e8:
            solve(T, t, r)
        else:
            solve_sub(T, t, r, 2.5, rng, n_fixed=n_fixed)
        S.coef = S.coef + T.coef
    return x - S(t)


def solve_blocks(S, t, x, anchor, block_cols=900, overlap=0.25, sweeps=6, ridge=RIDGE,
                 n_fixed=0, rng=None, log=None):
    """Frequency-local block Gauss-Seidel (overlapping bands), anchored.

    Epicycles far apart in frequency are nearly orthogonal over thousands
    of samples, so with lines sorted by frequency the normal matrix is
    close to block-banded.  Starting from the previous model, sweep over
    overlapping frequency bands (each band also carries the deferent) and
    solve each band's columns against the current residual by Tikhonov QR.
    Cost per sweep ~ n*K*Kb instead of ~n*K^2 for one monolithic QR.
    Rows: every training row (the anchor keeps the dynamic range small).
    """
    c = remap(anchor, S)
    K = S.ncols
    sec = S.secular_deg + 1
    # column -> line map (deferent columns have line -1)
    line_of = np.full(K, -1)
    col = sec
    for p in range(int(S.deg.max(initial=-1)) + 1):
        lines = np.flatnonzero(S.deg >= p)
        m = lines.size
        line_of[col : col + m] = lines
        line_of[col + m : col + 2 * m] = lines
        col += 2 * m
    width = 2 * (S.deg + 1)
    # contiguous frequency bands of ~block_cols columns, extended by `overlap`
    bands, cur, acc = [], [], 0
    for j in range(S.omega.size):
        cur.append(j)
        acc += width[j]
        if acc >= block_cols:
            bands.append(cur)
            cur, acc = [], 0
    if cur:
        bands.append(cur)
    ext = []
    for i, bnd in enumerate(bands):
        k = max(1, int(overlap * len(bnd)))
        lo = bands[i - 1][-k:] if i > 0 else []
        hi = bands[i + 1][:k] if i + 1 < len(bands) else []
        ext.append(np.array(lo + bnd + hi, dtype=int))
    if not ext:
        ext = [np.zeros(0, dtype=int)]
    blocks = [np.concatenate([np.arange(sec), np.flatnonzero(np.isin(line_of, e))]) for e in ext]
    r = x - _eval(S, t, c)
    best = np.sqrt((r**2).sum(1)).max()
    for sweep in range(sweeps):
        for cols in blocks:
            A = _design_cols(S, t, cols)
            d = np.linalg.norm(A, axis=0)
            d[d == 0] = 1
            A /= d
            Q, R = sla.qr(np.vstack([A, ridge * np.eye(cols.size)]), mode="economic",
                          check_finite=False)
            rhs = Q[: t.size].T @ r - ridge * (Q[t.size :].T @ (c[cols] * d[:, None]))
            dz = sla.solve_triangular(R, rhs, check_finite=False)
            c[cols] += dz / d[:, None]
            r -= A @ dz
        err = np.sqrt((r**2).sum(1)).max()
        if log:
            log(f"    sweep {sweep}: max {err*1e3:.4f} m over {len(blocks)} bands")
        if err > 0.97 * best:
            best = min(best, err)
            break
        best = err
    S.coef = c
    return r


def _design_cols(S, t, cols):
    """Design columns `cols` only (cos/sin built just for the lines involved)."""
    full_sec = S.secular_deg + 1
    s = (t - S.tc) / S.h
    tau = t - S.tc
    pmax = max(S.secular_deg, int(S.deg.max(initial=0)))
    T = C.chebvander(s, pmax)
    out = np.empty((t.size, cols.size))
    # describe each column: (kind, line, p)
    desc = []
    col = full_sec
    meta = {}
    for p in range(int(S.deg.max(initial=-1)) + 1):
        lines = np.flatnonzero(S.deg >= p)
        m = lines.size
        for n_, j in enumerate(lines):
            meta[col + n_] = (0, j, p)
            meta[col + m + n_] = (1, j, p)
        col += 2 * m
    need = sorted({meta[k][1] for k in cols if k >= full_sec})
    pos = {j: i for i, j in enumerate(need)}
    if need:
        ph = tau[:, None] * S.omega[need][None, :]
        cs, sn = np.cos(ph), np.sin(ph)
    for i, k in enumerate(cols):
        if k < full_sec:
            out[:, i] = T[:, k]
        else:
            kind, j, p = meta[k]
            out[:, i] = (cs if kind == 0 else sn)[:, pos[j]] * T[:, p]
        desc.append(k)
    return out


def solve(S, t, x, refine=2, ridge=RIDGE):
    """Column-equilibrated Tikhonov least squares by QR, with residual refinement.

    min |A c - x|^2 + ridge^2 |D c|^2, D = column norms.  The ridge leaves
    every well-determined direction unbiased (relative bias ~ ridge^2) and
    smoothly suppresses near-null directions, so tiny changes in the
    frequencies never switch the model the way rank truncation does, and
    coefficients stay small (cheap to quantize).  Signals span 13 decades
    (1e9 km down to 1e-4 km), so the correction is re-solved from the true
    residual with the same factors.  Returns the training residual.
    """
    A = S.design(t)
    d = np.linalg.norm(A, axis=0)
    d[d == 0] = 1
    A /= d
    K = A.shape[1]
    Q, R = sla.qr(np.vstack([A, ridge * np.eye(K)]), mode="economic", check_finite=False)
    n = A.shape[0]
    c = np.zeros((K, 3))
    r = x.copy()
    for _ in range(refine + 1):
        rhs = Q[:n].T @ r - ridge * (Q[n:].T @ c)
        c += sla.solve_triangular(R, rhs, check_finite=False)
        r = x - A @ c
    S.coef = c / d[:, None]
    S.info["min_rdiag"] = float(np.abs(np.diag(R)).min())
    return r


def _bh(n):
    k = 2 * np.pi * np.arange(n) / (n - 1)
    return 0.35875 - 0.48829 * np.cos(k) + 0.14128 * np.cos(2 * k) - 0.01168 * np.cos(3 * k)


def peaks(r, step, pad=4):
    """Off-grid line estimates (omega, amplitude) from a windowed FFT."""
    n = r.shape[0]
    w = _bh(n)
    nfft = 1 << int(np.ceil(np.log2(pad * n)))
    F = np.fft.rfft(r * w[:, None], n=nfft, axis=0) * (2 / w.sum())
    amp = np.sqrt((np.abs(F) ** 2).sum(axis=1))
    i = np.flatnonzero((amp[1:-1] > amp[:-2]) & (amp[1:-1] >= amp[2:])) + 1
    la, lb, lc = np.log(amp[i - 1] + 1e-300), np.log(amp[i]), np.log(amp[i + 1] + 1e-300)
    den = la - 2 * lb + lc
    delta = np.where(den < 0, 0.5 * (la - lc) / np.where(den < 0, den, -1), 0.0)
    freq = (i + delta) / (nfft * step)
    return 2 * np.pi * freq, amp[i]


def _amplitude_degrees(S, target_km, max_deg, alpha):
    """Slow-modulation degree grows with the epicycle's radius.

    A line of radius A whose elements drift slowly needs roughly
    alpha*log10(A/target) Chebyshev modulation degrees before the
    truncated drift falls below the target.
    """
    amp = S.amplitudes()
    want = np.ceil(alpha * np.log10(np.maximum(amp, 1e-300) / target_km)).astype(int)
    S.deg = np.maximum(S.deg, np.clip(want, 0, max_deg))


BAND = 0.25  # half-band of a degree-p modulation ~ BAND*(p+1) resolution widths
DEF_MARGIN = 24  # deferent degrees beyond its band, for 13-decade convergence


def deferent_edge(secular_deg, res_w):
    """Highest frequency the degree-D deferent represents to full precision.

    T_D oscillates at most at D/h rad/s = D*res/pi; DEF_MARGIN extra degrees
    buy the geometric Chebyshev convergence past the band edge.
    """
    return max(0, secular_deg - DEF_MARGIN) * res_w / np.pi


def deferent_degree(freq, res_w):
    return int(np.ceil(np.pi * freq / res_w)) + DEF_MARGIN


DEF_WEIGHT = 3.0  # bits: a line spreads over ~k*pi Chebyshev coefficients of size A/sqrt(k)


def choose_deferent(omega, want, res_w, current, max_secular, weight=None):
    """Cost-optimal split between the deferent and the epicycles.

    Content below a cutoff F is carried by the deferent (3 coefficients per
    degree, ~3*pi per resolution width); each epicycle above F costs
    6*(deg+1).  Smooth, band-filling motion (outer planets) goes to the
    deferent; sparse fast motion (inner planets, the Moon) stays epicyclic.
    """
    order = np.argsort(omega)
    w = omega[order]
    c_line = 6 * (want[order] + 1)
    tail = np.concatenate([np.cumsum(c_line[::-1])[::-1], [0]])
    weight = DEF_WEIGHT if weight is None else weight
    best_d, best_cost = current, weight * 3 * (current + 1) + tail[np.searchsorted(w, deferent_edge(current, res_w))]
    for k in range(w.size):
        d = deferent_degree(w[k], res_w) + 1
        if d <= current or d > max_secular:
            continue
        cost = weight * 3 * (d + 1) + tail[np.searchsorted(w, deferent_edge(d, res_w))]
        if cost < best_cost:
            best_d, best_cost = d, cost
    return best_d


def own_bands(omega, want, amp, secular_deg, res_w, max_deg, floor=None):
    """Give every frequency band exactly one owner.

    Epicycles are visited by decreasing radius.  A degree-p Chebyshev
    modulation spreads its epicycle over about +-BAND*(p+1) resolution
    widths.  An epicycle lying inside a band already claimed is dropped
    (its owner's slow modulation represents it); otherwise its degree is
    capped so its band fits the free gap.  The lowest band belongs to the
    deferent (secular Chebyshev polynomial).
    """
    lo_edge = deferent_edge(secular_deg, res_w)
    # existing epicycles (floor >= 0) are never dropped and never lose degree,
    # so the previous model maps exactly into the new basis (anchored solves)
    floor = np.full(omega.size, -1) if floor is None else floor
    order = np.lexsort((-amp, floor < 0))
    acc_w, acc_b = [], []
    deg = np.zeros(omega.size, dtype=int)
    keep = np.zeros(omega.size, dtype=bool)
    for j in order:
        w = omega[j]
        old = floor[j] >= 0
        if w < lo_edge and not old:
            continue
        if acc_w:
            aw, ab = np.array(acc_w), np.array(acc_b)
            if (np.abs(aw - w) < ab).any() and not old:
                continue
            room = (np.abs(aw - w) - ab).min()
        else:
            room = np.inf
        room = min(room, w - lo_edge)
        cap = int(np.floor(room / (BAND * res_w))) - 1
        deg[j] = max(int(np.clip(min(want[j], cap), 0, max_deg)), int(floor[j]))
        keep[j] = True
        acc_w.append(w)
        acc_b.append(BAND * (deg[j] + 1) * res_w)
    return omega[keep], deg[keep]


def fit(t, x, *, target_km, secular_deg=16, max_iter=60, dyn=1e-2, max_deg=24,
        alpha=1.0, max_cols=None, verbose=False, log=print, fit_ratio=None,
        max_secular=800, edge=None):
    """Grow the epicycle dictionary until the max training residual < target.

    `edge` = (t_edge, x_edge): extra samples clustered at both span ends.
    High-degree Chebyshev terms vary fastest at the ends (T_p's outermost
    zero lies ~ h*(pi/2p)^2/2 from the boundary), so the solve also uses
    these; discovery uses only the uniform grid.
    """
    t_u, x_u = t, x
    if edge is not None:
        t = np.concatenate([t_u, edge[0]])
        x = np.concatenate([x_u, edge[1]])
    step = float(t_u[1] - t_u[0])
    tc = 0.5 * (t_u[0] + t_u[-1])
    hspan = 0.5 * (t_u[-1] - t_u[0])
    res_w = 2 * np.pi / (2 * hspan)
    nyq = np.pi / step
    S = Series(tc, hspan, secular_deg, np.zeros(0), np.zeros(0, dtype=int))
    rng = np.random.default_rng(12345)
    state = {"prev": None}
    if fit_ratio:
        max_cols = max_cols or 10**9
        n_fixed = t.size - t_u.size
        _solve = lambda: solve_sub(S, t, x, fit_ratio, rng, n_fixed=n_fixed, anchor=state["prev"])  # noqa: E731
    else:
        max_cols = max_cols or t_u.size // 2
        n_fixed = t.size - t_u.size

        def _solve():
            # full QR while the design fits in ~1.2 GB; streamed QR beyond
            if t.size * S.ncols <= 1.5e8:
                return solve(S, t, x)
            return solve_sub(S, t, x, 2.5, rng, n_fixed=n_fixed, anchor=state["prev"])
    r = _solve()
    hist = []
    best = None
    for it in range(max_iter):
        en = np.sqrt((r**2).sum(1))
        err = float(en.max())
        rms = float(np.sqrt((en**2).mean()))
        where = (float(t[int(en.argmax())]) - t_u[0]) / 86400.0
        hist.append((it, S.omega.size, S.ncols, err))
        if verbose:
            log(f"  it {it:2d} lines {S.omega.size:5d} cols {S.ncols:6d} sec {S.secular_deg:2d} "
                f"max {err*1e3:12.4f} m  rms {rms*1e3:10.4f} m  @day {where:9.2f}")
        if best is None or err < best[0]:
            best = (err, Series(S.tc, S.h, S.secular_deg, S.omega.copy(), S.deg.copy(), S.coef.copy()))
        if err < target_km:
            break
        if len(hist) >= 3 and min(h[3] for h in hist[-2:]) > 0.95 * min(h[3] for h in hist[:-2]):
            log("  stalled: keeping the best model")
            break
        old = (S.omega.copy(), S.deg.copy(), S.secular_deg, S.coef)
        state["prev"] = Series(S.tc, S.h, S.secular_deg, S.omega.copy(), S.deg.copy(), S.coef)
        amp_old = S.amplitudes() if S.omega.size else np.zeros(0)
        want = np.minimum(S.deg, max_deg)
        if S.omega.size:
            rule = np.ceil(alpha * np.log10(np.maximum(amp_old, 1e-300) / target_km))
            want = np.maximum(want, rule.astype(int))
        om, amp = peaks(r[: t_u.size], step)
        keep = (om > 0.5 * res_w) & (om < 0.98 * nyq)
        om, amp = om[keep], amp[keep]
        order = np.argsort(-amp)
        om, amp = om[order], amp[order]
        thr = max(amp[0] * dyn, target_km * 0.02)
        lo_edge = deferent_edge(S.secular_deg, res_w)
        bands = BAND * (S.deg + 1) * res_w
        new_om, new_amp = [], []
        raise_sec = False
        for w_, a_ in zip(om[amp >= thr], amp[amp >= thr]):
            if w_ < lo_edge + res_w:
                raise_sec = True  # slow content belongs to the deferent
                continue
            if S.omega.size:
                j = int(np.argmin(np.abs(S.omega - w_)))
                if abs(S.omega[j] - w_) < bands[j] + 0.5 * res_w:
                    want[j] = max(want[j], S.deg[j] + 1)  # shift -> slower epicycle
                    continue
            if new_om and min(abs(w_ - o) for o in new_om) < 1.0 * res_w:
                continue
            new_om.append(w_)
            new_amp.append(a_)
        if raise_sec:
            S.secular_deg = min(S.secular_deg + 4, max_secular)
        all_om = np.concatenate([S.omega, new_om])
        all_amp = np.concatenate([amp_old, new_amp])
        all_want = np.concatenate([want, np.zeros(len(new_om), dtype=int)])
        if all_om.size:
            S.secular_deg = choose_deferent(all_om, all_want, res_w, S.secular_deg, max_secular)
        floor = np.concatenate([S.deg, np.full(len(new_om), -1)])
        S.omega, S.deg = own_bands(all_om, all_want, all_amp, S.secular_deg, res_w, max_deg, floor)
        order = np.argsort(S.omega)
        S.omega, S.deg = S.omega[order], S.deg[order]
        if S.ncols > max_cols:
            S.omega, S.deg, S.secular_deg, S.coef = old
            r = x - S(t)
            log("  column budget reached")
            break
        r = _solve()
    if best is not None and best[0] < float(np.sqrt((r**2).sum(1)).max()):
        S = best[1]
    S.info["history"] = hist
    return S
