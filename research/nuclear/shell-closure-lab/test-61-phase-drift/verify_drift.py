"""Nonlinear two-frequency solutions and nonlinear time integration."""
from pathlib import Path
import sys
import argparse

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"test-60-return-window"))
from verify_window import K, KAPPA, CHI, TRIAL, target, rates
from verify_boundary import G, A, P, B, Y0, C, L, sv, save, Y, face

RET = np.array(P*B*B.T*P.T*G/2, float)
LEFT = [k for i in range(4) for k in face(i, 0)]
EMB = [sv.embed(sv.Z, odd) for odd in (False, True)]


def proof():
    r = sp.Symbol("r")
    q = -(B.T*L.inv()*B)[0]
    c = Y0.dot(G*C*Y0)
    assert c == -sp.Rational(1, 6)
    qm = -(B.T*(L+r*B*B.T/2).inv()*B)[0]
    assert sp.simplify(qm-q/(1-q*r/2)) == 0
    denom = sp.factor(1-(q+qm)/CHI)
    assert sp.solve(denom, r) == [KAPPA]
    assert sp.solve(1/denom, r) == [sp.Rational(1863, 229)]
    return sp.lambdify(r, 2*c**2/(CHI*denom), "numpy")


def channel(g, rho, odd):
    m = sv.A+(-g if odd else g)*sv.C+(rho*RET if odd else 0.)
    omega, vec = eigh(sv.R@m@sv.Ri)
    x = sv.Ri@vec
    i = np.argmax(abs(Y@sv.G@x))
    y = x[:, i]*np.sign(Y@sv.G@x[:, i])
    assert Y@sv.G@y > .96
    return omega[i], y, y@sv.G@sv.C@y/2


def orbit(rho, eps):
    n = np.array([1+eps, 1-eps])/2
    def residual(g):
        u = n[0]*channel(g, rho, False)[2]-n[1]*channel(g, rho, True)[2]
        return g-sv.gain(u)
    gain = brentq(residual, -.02, .02, xtol=1e-15)
    assert abs(residual(gain)) < 2e-14
    freq, amp = [], []
    for j in range(2):
        f, x, _ = channel(gain, rho, bool(j))
        freq.append(f)
        amp.append(np.exp((1-2*j)*1j*np.pi/4)*np.sqrt(n[j])*(EMB[j]@x))
    a, b = amp
    delta = freq[0]-freq[1]
    swing = 2*abs(np.vdot(a[LEFT], b[LEFT]))
    def path(time):
        return np.exp(-1j*freq[0]*time)*a+np.exp(-1j*freq[1]*time)*b
    for time in [0., .9, 2.7, np.pi/(2*delta)]:
        p = path(time)
        rhs = sv.rhs(p)-1j*rho*(K@p)
        direct = -1j*sum(f*np.exp(-1j*f*time)*v for f, v in zip(freq, amp))
        assert np.linalg.norm(rhs-direct) < 3e-13
        assert abs(np.linalg.norm(p[LEFT])**2-(.5+swing*np.sin(delta*time))) < 1e-12
    return gain, delta, swing, path


def integrate(rho, path):
    # Full original graph plus the registered mismatch, no modal reduction.
    def rhs(t, p):
        return sv.rhs(p)-1j*rho*(K@p)
    solution = solve_ivp(rhs, (0., 12.), path(0.), method="DOP853", rtol=1e-11,
                         atol=1e-13, t_eval=np.linspace(0., 12., 121))
    assert solution.success
    error = max(np.linalg.norm(p-path(t)) for p, t in zip(solution.y.T, solution.t))
    assert error < 1e-8
    return error


def projection_control():
    # Same-frequency vertex on both chambers, evaluated on the exact Y carrier.
    c = -1/6
    u = abs(c)/2
    f = 4*(u-sv.CHI*np.log1p(u/sv.CHI))
    assert f > 0
    for eps in (.001, .01):
        g = sv.gain(c*eps/2)
        assert abs(2*c*g/eps-2*c*c/(sv.CHI+u*abs(eps))) < 1e-13
    print("Projected comparison in trial keV", -1000*TRIAL*f,
          "projected phase slope", 2*c*c/sv.CHI)
    print("Required MeV per model unit from target alone",
          target()/(1-sv.energy(sv.B@np.array([5., 15., -4.])/np.sqrt(616))))


def main():
    slope = proof()
    rows = []
    for rho in (17, 21, 30, 40):
        assert max(rates(rho).real) < 1e-10
        for eps in (1e-5, 1e-4, 1e-3, -1e-5, -1e-4, -1e-3):
            g, d, swing, path = orbit(rho, eps)
            if abs(eps) == 1e-5:
                assert abs(d/eps/slope(rho)-1) < .005
            assert d*eps > 0
            assert swing > .499
            rows.append(dict(rho=rho, parity_imbalance=eps, gain=float(g),
                             slope_limit=slope(rho), frequency_split=float(d),
                             split_per_imbalance=float(d/eps), left_peak=float(.5+swing),
                             time_to_peak=float((1 if d > 0 else 3)*np.pi/(2*abs(d)))))
            if eps == 1e-3:
                print(rho, "integration error", integrate(rho, path))
    save(HERE/"drift.csv", rows)
    projection_control()
    return rows


def plot(rows):
    import matplotlib.pyplot as plt
    from matplotlib.ticker import PercentFormatter
    ink, blue, green, red = "#142D47", "#2455A5", "#007C70", "#B14727"
    plt.rcParams.update({"text.color": ink, "axes.labelcolor": ink, "xtick.color": ink,
                         "ytick.color": ink, "font.size": 10, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.spines.left": False,
                         "axes.spines.bottom": False})
    fig = plt.figure(figsize=(10, 9))
    fig.text(.07, .947, "FIELD DYNAMICS    /    NUCLEAR SHELL CLOSURE LAB                                 TESTS 59 – 61",
             color=green, weight="bold")
    fig.text(.07, .889, "The quarter turn can still drift", size=24, weight="bold")
    fig.text(.07, .849, "Filtered feedback can remove exponential growth while slow exchange between chambers remains.", size=11)
    ax = fig.add_axes([.116, .562, .806, .195])
    ax.set_title("1    Growth disappears over a finite range", loc="left", pad=13, weight="bold")
    ax.axvspan(16.8185036015, 44.9802679588, color="#E0F3EE")
    x = np.linspace(0., 55., 1801)
    ax.plot(x, [max(rates(r).real) for r in x], color=blue, lw=2.5)
    for r in (1, 13, 17, 21, 54):
        y = max(rates(r).real)
        ax.scatter(r, y, color=red if y else green, zorder=3)
        ax.text(r, y+1., str(r), ha="center", weight="bold")
    ax.text(31, 10, "No exponential growth\n16.8185  <  ρ  <  44.9803", color=green,
            ha="center", va="center", weight="bold")
    ax.set(xlim=(-1, 56), ylim=(-.7, 17), yticks=[0, 5, 10, 15],
           ylabel="Growth / model time", xlabel="Assumed return strength  ρ")
    a = fig.add_axes([.116, .226, .806, .19])
    a.set_title("2    A 50.05% / 49.95% split in exchange weights permits a large beat", loc="left", pad=12, weight="bold")
    ts = np.linspace(0, 12000, 1500)
    for r, color in [(17, blue), (21, green)]:
        row = next(m for m in rows if m["rho"] == r and m["parity_imbalance"] == .001)
        sig = .5+(row["left_peak"]-.5)*np.sin(ts*row["frequency_split"])
        a.plot(ts, sig, lw=2.4, color=color, label=f"ρ = {r}")
    a.axhline(.5, lw=1.4, color=red, ls="--", label="Exact balance")
    a.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
    a.set(xlim=(0, 12000), ylim=(-.04, 1.04), yticks=[0, .25, .5, .75, 1],
          ylabel="Chamber A norm share", xlabel="Time in model units")
    a.legend(loc="upper center", bbox_to_anchor=(.5, -.265), ncol=3, frameon=False)
    for ax in (a, ax):
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#DCE6EA")
        ax.tick_params(length=0, pad=6)
    fig.text(.07, .085, "The return contributes zero energy to both reference states at every strength.", weight="bold", size=11)
    fig.text(.07, .048, "Unit norm, t = 1. Curves use exact two-frequency solutions. The time and energy units lack physical calibration.", size=10)
    for ext in ("pdf", "png"):
        fig.savefig(HERE/f"return-drift.{ext}", dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--plot", action="store_true")
    if parser.parse_args().plot:
        plot(main())
    else:
        main()
