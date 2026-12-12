#!/usr/bin/env python3
"""Stationary minima, exact two-frequency flow and static stiffness in Stage VII."""

import argparse
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import block_diag, eigh, null_space
from scipy.optimize import brentq
import sympy as sp

from verify_contrast import ADDRESSES, native, projector


# Orthonormal columns for chamber-even / odd uniform outer and central sites.
SLOTS = np.array([[native.inner[s, i] if i == j else native.outer[s, i, j]
                   for i, j, k in ADDRESSES] for s in (0, 1)])
Q = np.zeros(33)
Q[SLOTS[0]], Q[SLOTS[1]] = -1., 1.
I = Q.copy()
I[list(native.outer.values())] = 0.
IDENTITY = np.eye(33)
SWAP = IDENTITY.copy()
SWAP[SLOTS[0]], SWAP[SLOTS[1]] = IDENTITY[SLOTS[1]], IDENTITY[SLOTS[0]]
OUTER, INNER = abs(Q-I), abs(I)
EVEN = np.column_stack((OUTER/np.sqrt(24), INNER/np.sqrt(8), IDENTITY[native.O]))
ODD = Q[:, None]*EVEN[:, :2]


def certify_crossing():
    """Use rational inertia on the 28D complement and root isolation on the rest."""
    g, w = sp.symbols("g w")
    h0 = sp.Matrix(np.rint(10*native.H0).astype(int))/10
    v = sp.Matrix(np.rint(2*native.V).astype(int))/2
    np.testing.assert_array_equal(np.array(h0, float), native.H0)
    np.testing.assert_array_equal(np.array(v, float), native.V)
    for op in (native.H0, native.V):
        np.testing.assert_array_equal(SWAP @ op, op @ SWAP)
    even = sp.Matrix(np.sign(EVEN).astype(int))
    odd = sp.Matrix(np.sign(ODD).astype(int))
    k = h0+g*v

    def characteristic(basis):
        block = (basis.T*basis).inv()*basis.T*k*basis
        assert k*basis == basis*block
        return block.charpoly(w).as_expr()

    def d(t):
        return (w+2+t/2)*(w+sp.Rational(99, 10)+3*t)-3*(2+t)**2

    fe, fo = characteristic(even), characteristic(odd)
    assert sp.expand(fe-w*d(g)+8*(w+2+g/2)) == sp.expand(fo-d(-g)) == 0
    poly = sp.Poly(sp.resultant(fe, fo, w), g).primitive()[1]
    assert poly.all_coeffs() == [110250, -77175, -1548610, 46417, 9672372, -8790560, -768000]
    left = -sp.Rational(81, 1000)
    assert poly.count_roots(left, 0) == 1
    assert poly.count_roots(-sp.Rational(80285, 10**6), -sp.Rational(80284, 10**6)) == 1

    rest = sp.Matrix.hstack(*even.row_join(odd).T.nullspace())
    assert rest.shape == (33, 28)
    for end in (left, 0):
        shifted = k.subs(g, end)+sp.Rational(57, 5)*sp.eye(33)
        _, diag = (rest.T*shifted*rest).LDLdecomposition(hermitian=False)
        assert all(entry > 0 for entry in diag.diagonal())
    # Compare the lowest simple roots with -11.51 at the bracketing gains.
    for end, counts in ((left, (0, 1)), (-sp.Rational(2, 25), (1, 1))):
        for f, count in zip((fe, fo), counts):
            p = sp.Poly(f.subs(g, end), w)
            assert p.count_roots(-sp.oo, -sp.Rational(1151, 100)) == count
            assert p.count_roots(-sp.oo, -sp.Rational(23, 2)) == 1
    # At zero gain the even root is lower. The crossing is unique.
    assert sp.Poly(fe.subs(g, 0), w).count_roots(-sp.oo, -sp.Rational(23, 2)) == 1
    assert sp.Poly(fo.subs(g, 0), w).count_roots(-sp.oo, -sp.Rational(23, 2)) == 0
    print("Exact scalar blocks, single crossing and full complement lower bound passed.")


def level(g, basis):
    values, vectors = eigh(basis.T @ (native.H0+g*native.V) @ basis)
    x = basis @ vectors[:, 0]
    if vectors[0, 0] < 0:
        x = -x
    return values[0], x @ native.V @ x/2, x


def overlap(g):
    return native.CHI*g/(2+g)  # negative gain


def crossing():
    g = brentq(lambda t: level(t, EVEN)[0]-level(t, ODD)[0], -.081, -.08, xtol=1e-15)
    w, he, x = level(g, EVEN)
    wo, ho, y = level(g, ODD)
    np.testing.assert_allclose(w, wo, atol=3e-14, rtol=0)
    assert he < 0 < ho
    gap = np.linalg.eigvalsh(native.H0+g*native.V-w*IDENTITY)
    assert np.max(abs(gap[:2])) < 4e-14 and gap[2] > .203
    print(f"g*={g:.12f}, omega*={w:.12f}, N*={overlap(g)/he:.12f}, gap={gap[2]:.9f}")
    return g, w, he, ho, x, y


def stable_mix(n, data):
    g, w, he, ho, x, y = data
    b = (overlap(g)-n*he)/(ho-he)
    assert 0 < b < n
    return n-b, b


def signed_read(p):
    return (abs(p[SLOTS[1]])**2-abs(p[SLOTS[0]])**2)/4


def check_family(data, proj, primary):
    g, w, he, ho, x, y = data
    rho = x @ (I*y)/(x @ (Q*y))
    u = overlap(g)
    at_crossing = 4*(abs(u)-native.CHI*np.log1p(abs(u)/native.CHI))
    for t in np.linspace(g, -.0001, 41):
        lam, h, vec = level(t, EVEN)
        n = overlap(t)/h
        p = np.sqrt(n)*vec
        np.testing.assert_allclose(native.rhs(p), -1j*lam*p, atol=2e-14)
        np.testing.assert_allclose(np.linalg.eigvalsh(native.H0+t*native.V)[0], lam,
                                   atol=5e-14, rtol=0)
    for n in (.005, .01, .1, 1., 2.):
        a, b = stable_mix(n, data)
        qmax = 2*np.sqrt(a*b)*(x @ (Q*y))
        for phase in np.linspace(0, 2*np.pi, 65):
            p = np.sqrt(a)*x+np.exp(1j*phase)*np.sqrt(b)*y
            q = qmax*np.cos(phase)
            np.testing.assert_allclose(native.energy(p), w*n+at_crossing-2*g*u,
                                       atol=6e-14, rtol=0)
            np.testing.assert_allclose(native.rhs(p), -1j*w*p, atol=5e-14, rtol=0)
            np.testing.assert_allclose([abs(p)**2 @ Q, abs(p)**2 @ I], [q, rho*q],
                                       atol=4e-15, rtol=0)
            np.testing.assert_allclose(proj @ signed_read(p), (4*rho-1)*q*primary/192,
                                       atol=2e-16, rtol=0)
        if n == 1.:
            p = np.sqrt(a)*x+1j*np.sqrt(b)*y
            assert np.max(abs(native.current(p, g))) > .07
            np.testing.assert_allclose(native.core_moment(p, g), 0, atol=1e-15)
            print(f"Unit norm: even={a:.12f}, odd={b:.12f}, Qmax={qmax:.12f}, "
                  f"rho={rho:.12f}, weight={(4*rho-1)**2/192:.12f}")
    print("41 low-load states and 325 full stationary mixtures passed.")


def detuned(n, b, gstar):
    """At prescribed parity populations the two lowest modes beat exactly."""
    a = n-b
    def equation(g):
        return a*level(g, EVEN)[1]+b*level(g, ODD)[1]-overlap(g)
    g = brentq(equation, -.081, -.00001, xtol=1e-15)
    assert abs(g-gstar) < .015
    we, _, x = level(g, EVEN)
    wo, _, y = level(g, ODD)
    return we, wo, np.sqrt(a)*x, np.sqrt(b)*y


def check_beat(data, inverse_gap):
    g, w, he, ho, x, y = data
    a, b = stable_mix(1., data)
    vx, vy = native.V @ x, native.V @ y
    slope = 2*(ho-he)**2/(2*native.CHI/(2+g)**2
                         + a*vx @ inverse_gap @ vx + b*vy @ inverse_gap @ vy)
    eps = 1e-6
    def frequency(offset):
        le, lo, *_ = detuned(1., b+offset, g)
        return lo-le
    np.testing.assert_allclose((frequency(eps)-frequency(-eps))/(2*eps), slope, rtol=1e-8)
    # A rotating frame removes only a common phase. Integrate the unmodified
    # nonlinear gain on all 33 sites for a complete relative-phase cycle.
    we, wo, even, odd = detuned(1., b+.0004, g)
    delta = wo-we
    times = np.linspace(0, 2*np.pi/abs(delta), 161)
    sol = solve_ivp(lambda _, p: native.rhs(p)+1j*we*p, (0, times[-1]), (even+odd).astype(complex),
                    method="DOP853", t_eval=times, rtol=1e-11, atol=1e-13)
    assert sol.success
    expect = even[:, None]+odd[:, None]*np.exp(-1j*delta*times)
    error = np.max(abs(sol.y-expect))
    assert error < 1e-8
    np.testing.assert_allclose(Q @ abs(sol.y)**2, 2*even @ (Q*odd)*np.cos(delta*times),
                               rtol=0, atol=1e-8)
    np.testing.assert_allclose(np.sum(abs((IDENTITY-SWAP) @ sol.y/2)**2, axis=0),
                               b+.0004, rtol=0, atol=1e-9)
    # In this rotating frame a half-period is exactly the chamber swap.
    np.testing.assert_allclose(sol.y[:, 80:], SWAP @ sol.y[:, :81], atol=1e-8, rtol=0)
    for step in (1e-5, 1e-6, 1e-7, -1e-5, -1e-6, -1e-7):
        le, lo, e, o = detuned(1., b+step, g)
        assert (lo-le)*step > 0
        for phi in np.linspace(0, 2*np.pi, 17):
            start = e+np.exp(1j*phi)*o
            finish = e+np.exp(1j*(phi-np.sign(lo-le)*np.pi))*o
            np.testing.assert_allclose(SWAP @ start, finish, atol=1e-15, rtol=0)
    print("Half-period chamber exchange passed in the full flow and 102 nearby states.")
    print(f"Parity energy curvature={slope:.9f}, detuning={delta:.9f}, "
          f"period={times[-1]:.6f}, max amplitude error={error:.3g}.")


def check_stiffness(data, inverse_gap, proj):
    """Compare the reduced response with a 66-real-variable constrained Hessian."""
    g, w, he, ho, x, y = data
    rho = x @ (I*y)/(x @ (Q*y))
    tx, ty = (I-rho*Q)*x, (I-rho*Q)*y
    gap = native.H0+g*native.V-w*IDENTITY
    for n in (.005, .01, .1, 1., 2.):
        a, b = stable_mix(n, data)
        k = 1/(2*(a*tx @ inverse_gap @ tx + b*ty @ inverse_gap @ ty))
        p = np.sqrt(a)*x+1j*np.sqrt(b)*y
        v = np.r_[p.real, p.imag]
        dv = block_diag(native.V, native.V) @ v
        hess = 2*block_diag(gap, gap)+native.curvature(overlap(g))*np.outer(dv, dv)
        dq = 2*v*np.tile(Q, 2)
        di = 2*v*np.tile(I, 2)
        # Remove common phase and norm. The phase difference is still free.
        basis = null_space(np.vstack((v, np.r_[-p.imag, p.real])))
        ht = basis.T @ hess @ basis
        assert abs(np.linalg.eigvalsh(ht)[0]) < 2e-12
        assert np.linalg.eigvalsh(ht)[1] > .01

        def constrained(matrix, *rows):
            jac = np.vstack(rows) @ basis
            count = len(rows)
            system = np.block([[matrix, -jac.T], [jac, np.zeros((count, count))]])
            rhs = np.vstack([np.zeros((basis.shape[1], count)), np.eye(count)])
            return np.linalg.solve(system, rhs)[-count:]

        np.testing.assert_allclose(constrained(ht, dq), 0, atol=2e-10)
        np.testing.assert_allclose(constrained(ht, dq, di),
                                   k*np.outer([-rho, 1], [-rho, 1]), rtol=3e-12)
        sites = (IDENTITY[SLOTS[1]]-IDENTITY[SLOTS[0]])/4
        read = (proj @ np.hstack([sites, sites])*(2*v)) @ basis
        for cost in (1., 100., 1272.669711, 1e5):
            direct = constrained(ht+2*cost*read.T @ read, dq)[0, 0]
            expected = (rho-.25)**2/(1/k+6/cost)
            np.testing.assert_allclose(direct, expected, atol=2e-10, rtol=5e-12)
        print(f"N={n:g}: central stiffness={k:.9f}, "
              f"large-C limit of imbalance stiffness={k*(rho-.25)**2:.9f}")
    print("30 independent constrained Hessian comparisons passed.")


def check_vortex():
    branch = native.branch(1)
    p = branch["p"]
    d = INNER*p
    np.testing.assert_allclose(p.conj() @ native.V @ d, 2/7, atol=1e-14)
    np.testing.assert_allclose(np.vdot(d, d), 2/77, atol=1e-14)
    np.testing.assert_allclose(native.H @ p, 1.1*p, atol=1e-14)
    np.testing.assert_allclose(INNER*(native.H @ d), -8.9*d, atol=1e-14)
    for step in (.01, .001):
        rotated = p+np.expm1(1j*step)*d
        np.testing.assert_allclose(abs(rotated)**2, abs(p)**2, atol=1e-16)
        curvature = 2*(native.energy(rotated)-native.energy(p))/step**2
        assert abs(curvature+40/77) < .15*step**2
    print("Balanced vortex: phase curvature -40/77 at unchanged site densities passed.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figure", type=Path)
    args = parser.parse_args()
    certify_crossing()
    data = crossing()
    proj, _, primary = projector()
    check_family(data, proj, primary)
    g, w = data[:2]
    inverse_gap = np.linalg.pinv(native.H0+g*native.V-w*IDENTITY, rcond=1e-11)
    check_beat(data, inverse_gap)
    check_stiffness(data, inverse_gap, proj)
    check_vortex()
    if args.figure:
        draw(args.figure, data)


def draw(path, data):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    g, w, he, ho, x, y = data
    a, b = stable_mix(1., data)
    we, wo, even, odd = detuned(1., b+.0004, g)
    period = 2*np.pi/(wo-we)
    time = np.linspace(0, period, 400)
    ink, blue, orange, gray = "#122b41", "#007981", "#c34d2a", "#496076"
    with plt.rc_context({"font.family": "DejaVu Sans", "font.size": 10,
                         "axes.labelcolor": ink, "text.color": ink,
                         "xtick.color": gray, "ytick.color": gray}):
        fig, (cross, beat) = plt.subplots(1, 2, figsize=(11.6, 4.95),
                                         gridspec_kw={"width_ratios": [1, 1.24]})
        fig.subplots_adjust(left=.085, right=.976, top=.705, bottom=.20, wspace=.265)
        fig.text(.035, .904, "One frequency, many chamber imbalances at the same energy",
                 fontsize=18, weight="bold")
        fig.text(.036, .838, "Stage VII   /   33 complex amplitudes   /   Unit occupation   /   Dimensionless variables",
                 color=gray, fontsize=10.5)
        for ax in (cross, beat):
            ax.spines[:].set_visible(False)
            ax.grid(axis="y", color="#dde6eb", lw=.8)
            ax.set_axisbelow(True)
            ax.tick_params(length=0, pad=6)
        cross.set_title("A    Lowest frequencies", loc="left", weight="bold", pad=13)
        gs = np.linspace(-.12, -.04, 250)
        for basis, color in ((EVEN, blue), (ODD, orange)):
            cross.plot(gs, [level(t, basis)[0] for t in gs], color=color, lw=2.5)
        cross.scatter([g], [w], color=ink, s=48, zorder=4, edgecolor="white")
        cross.plot([g, g], [-11.69, w], color=gray, linestyle=":", lw=1.3)
        cross.set(xlim=(gs[0], gs[-1]), ylim=(-11.69, -11.33), xlabel="Overlap gain  g")
        cross.set_yticks([-11.65, -11.55, -11.45, -11.35])
        cross.text(-.115, -11.359, "Even", color=blue, weight="bold")
        cross.text(-.118, -11.61, "Odd", color=orange, weight="bold")
        cross.text(g, w+.05, "−11.51158", ha="center", weight="bold")
        beat.set_title("B    One cycle after a small detuning", loc="left", weight="bold", pad=13)
        beat.plot(time, 2*(even @ (Q*odd))*np.cos((wo-we)*time), color=blue, lw=2.6)
        beat.axhline(b+.0004, color=orange, lw=2, linestyle="--")
        beat.axhline(0, color=gray, lw=.8, zorder=0)
        beat.set(xlim=(0, period), ylim=(-1.1, 1.1), xlabel="Time", yticks=[-1, -.5, 0, .5, 1])
        beat.set_xticks(np.linspace(0, period, 5), labels=["0", "22.95", "45.91", "68.86", "91.82"])
        beat.text(.5*period, .59, "Odd occupation", ha="center", color=orange, weight="bold")
        beat.text(.5*period, -.6, "TetB − TetA", ha="center", color=blue, weight="bold")
        fig.text(.036, .042, "At the match, the imbalance is stationary. Raising the odd occupation by 0.0004 produces the cycle in B.",
                 color=gray, fontsize=10)
        fig.savefig(path, dpi=190, bbox_inches="tight", pad_inches=.20)
        plt.close(fig)


if __name__ == "__main__":
    main()
