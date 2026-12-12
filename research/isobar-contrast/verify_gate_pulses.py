"""Synchronized subgate pulses, transverse stability and fourth-face response."""
import argparse
import json
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"hadamard-null-cone-vortex-flywheel"/"closure-audit"))
import stage_vii as cell


def basis(chamber):
    q = np.r_[np.exp(2j*np.pi*np.arange(3)/3), 0]/np.sqrt(3)
    b = np.zeros((33, 3), complex)
    for i in range(4):
        b[cell.inner[chamber, i], 1] = q[i]
        for j in range(4):
            if i != j:
                b[cell.outer[chamber, i, j], 0] = q[i]/np.sqrt(3)
                b[cell.outer[chamber, i, j], 2] = (q[j]+q[i]/3)/np.sqrt(8/3)
    return b


A, B = basis(0), basis(1)
M = np.array([[-2, -2*np.sqrt(3), 0], [-2*np.sqrt(3), -9.9, 0], [0, 0, 1]])
K = np.array([[1/6, 1/np.sqrt(3), -np.sqrt(2)/3],
              [1/np.sqrt(3), 1, -np.sqrt(8/3)],
              [-np.sqrt(2)/3, -np.sqrt(8/3), -1/6]])
E, U = np.linalg.eigh(M)
GAP = E[1]-E[0]
T = 2*np.pi/GAP
DEPTH = 4800/11041
J = np.kron([[0., 1.], [-1., 0.]], np.eye(3))
L = J @ np.kron(np.eye(2), M-E[0]*np.eye(3))
FACES = [[cell.inner[k, 3]]+[cell.outer[k, 3, j] for j in range(3)] for k in (0, 1)]


def check_blocks():
    for b, other, face in ((A, B, FACES[0]), (B, A, FACES[1])):
        np.testing.assert_allclose(b.conj().T @ b, np.eye(3), atol=1e-14)
        np.testing.assert_allclose(cell.H0 @ b, b @ M, atol=1e-14)
        np.testing.assert_allclose(cell.V @ b, other @ K, atol=1e-14)
        np.testing.assert_allclose(b[face].conj().T @ b[face], np.diag([0, 0, 3/8]), atol=1e-14)
    np.testing.assert_allclose(GAP, np.sqrt(11041)/10)
    for t in np.linspace(0, T, 37):
        z = U @ (np.exp(-1j*E*t)*U[0])
        np.testing.assert_allclose(abs(z[1])**2, DEPTH*np.sin(np.pi*t/T)**2, atol=1e-14)
        x = A @ z
        np.testing.assert_allclose(cell.rhs(x), -1j*A @ M @ z, atol=1e-14)


def corner_checks():
    corners = [[cell.outer[0, i, j] for j in range(4) if i != j] for i in range(3)]
    local = [cell.inner[0, i] for i in range(3)]
    injected = np.eye(33)[:, np.ravel(corners)]
    for k in (0, 1, 2, 3):
        y = np.linalg.matrix_power(cell.H0, k) @ injected
        if k == 1:
            np.testing.assert_array_equal(y[local], -2*np.repeat(np.eye(3), 3, axis=1))
        if k < 3:
            np.testing.assert_array_equal(y[FACES[0]+FACES[1]], 0.)
        else:
            np.testing.assert_array_equal(y[[FACES[0][0], FACES[1][0]]], -2*np.ones((2, 9)))
    rng = np.random.default_rng(208)
    w = rng.standard_normal(9)+1j*rng.standard_normal(9)
    def sample(values, t):
        sol = solve_ivp(lambda time, x: cell.rhs(x), [0, t], injected @ values,
                        method="DOP853", rtol=1e-12, atol=1e-15)
        assert sol.success
        return sol.y[:, -1]
    z = sample(w-w.mean(), T/3)
    assert np.linalg.norm(z[FACES[0]+FACES[1]]) < 1e-12
    expected = DEPTH*np.sin(np.pi/3)**2*abs(w.reshape(3, 3).sum(axis=1)-3*w.mean())**2/3
    np.testing.assert_allclose(abs(z[local])**2, expected, atol=1e-11)
    t = 1e-5
    y = sample(w, t)
    np.testing.assert_allclose(y[[FACES[0][0], FACES[1][0]]]/t**3, -1j*w.sum()/3, rtol=.0001)


def monodromy(loads, tol=2e-11):
    """One pulse in a co-rotating frame. Each column is a tangent solution."""
    loads = np.atleast_1d(loads)
    scales = (2/cell.CHI)*loads[:, None, None]
    a, b = (K @ U * U[0]).T[:2]
    def rhs(t, flat):
        v = np.r_[a+np.cos(GAP*t)*b, -np.sin(GAP*t)*b]
        y = flat.reshape(-1, 6, 6)
        return ((L + scales*np.outer(J @ v, v)) @ y).ravel()
    y0 = np.tile(np.eye(6).ravel(), len(loads))
    sol = solve_ivp(rhs, (0, T), y0, method="DOP853", rtol=tol, atol=tol/100)
    assert sol.success
    return sol.y[:, -1].reshape(-1, 6, 6)


def criteria(f):
    # With a unit pair removed, the four roots give two reciprocal pairs.
    p = (np.trace(f, axis1=-2, axis2=-1)-2)/2
    q = (np.trace(f @ f, axis1=-2, axis2=-1)+2)/4
    r = (p*p-q)/2
    return np.stack((1+p+r, 2*q-p*p, 1-p+r), axis=-1)


def scan():
    loads = np.linspace(0, 8, 801)
    fs = monodromy(loads)
    errors = np.max(abs(fs.transpose(0, 2, 1) @ J @ fs-J))
    assert errors < 2e-8
    np.testing.assert_allclose(fs[:, :, 3], np.tile(np.eye(6)[3], (len(fs), 1)), atol=1e-9)
    radii = np.max(abs(np.linalg.eigvals(fs)), axis=1)
    tests = criteria(fs)
    brackets = np.where(tests[:-1]*tests[1:] < 0)
    boundaries = []
    for i, j in zip(*brackets):
        if i == 0:
            continue
        def test(n, tol):
            return criteria(monodromy(n, tol)[0])[j]
        roots = [brentq(test, loads[i], loads[i+1], args=(tol,)) for tol in (2e-11, 2e-13)]
        boundaries.append((roots[1], int(j), abs(roots[1]-roots[0])))
    assert len(boundaries) == 6
    bands = []
    for (lo, j, e1), (hi, j2, e2) in zip(boundaries[::2], boundaries[1::2]):
        assert j == j2
        def neg_radius(n):
            return -max(abs(np.linalg.eigvals(monodromy(n)[0])))
        peak = minimize_scalar(neg_radius, method="bounded", bounds=(lo, hi))
        assert peak.success and -peak.fun > 1.001
        bands.append(dict(low=lo, high=hi, edge=["minus_one", "complex_pair", "plus_one"][j],
                          tolerance_shift=max(e1, e2), peak_load=peak.x, multiplier=-peak.fun))
    assert all((r > 1.0001) == any(b["low"] < n < b["high"] for b in bands)
               for n, r in zip(loads, radii))
    return bands, loads, radii, float(errors)



def full_run(load, seed, cycles, tol=1e-11, samples=12, tau=1):
    # Fixed total norm. Put a generic real seed in B's symmetric corner block.
    times = np.linspace(0, cycles*T, samples*cycles+1)
    x0 = np.sqrt(load)*(np.sqrt(1-seed**2)*A[:, 0] + seed*B[:, 0])
    sol = solve_ivp(lambda t, x: cell.rhs(x, tau), (0, times[-1]), x0, t_eval=times,
                    method="DOP853", rtol=tol, atol=tol*1e-3)
    assert sol.success
    norm = (abs(sol.y)**2).sum(axis=0)
    drift = np.max(abs(norm/load-1))
    assert drift < 1e-8
    gates = np.array([(abs(sol.y[f])**2).sum(axis=0)/load for f in FACES])
    local = abs(sol.y[[cell.inner[0, i] for i in range(3)]])**2/load
    assert np.max(np.ptp(local, axis=0)) < 1e-8
    if seed == 0:
        np.testing.assert_allclose(local.sum(axis=0), DEPTH*np.sin(np.pi*times/T)**2, atol=1e-8)
        assert np.max(gates) < 1e-18
    return times/T, gates, local.sum(axis=0), drift


def validation():
    trials = []
    for n in (1., 2.13, 5.77, 6.57, 7.):
        seed = 1e-7
        times, gates, local, drift = full_run(n, seed, 40)
        f = monodromy(n)[0]
        y = np.eye(6)[0]
        predicted = []
        for j in range(41):
            predicted.append(3/8*(y[2]**2+y[5]**2))
            y = f @ y
        ratio = np.linalg.norm(gates[1, ::12]/seed**2-predicted)/np.linalg.norm(predicted)
        trials.append(dict(load=n, seed=seed, norm_error=drift, relative_error_40=float(ratio),
                           peak_B_share=float(gates[1].max())))
    return trials



def stage_ix_check():
    import sympy as sp
    from verify_arm_resonance import stage_ix
    h = sp.Matrix(stage_ix()[1].astype(int))
    g = [0, 5, 10]
    t_a, t_b = list(range(12, 16)), list(range(28, 32))
    cols = [j for j in range(12) if j not in g]
    inject = sp.eye(36)[:, cols]
    m = h*inject
    p = inject[[3, 7, 11], :]
    r = -m[t_a[:3], :]
    common = sp.ones(1, 3)
    assert m[t_b, :] == -p.col_join(common*p)
    assert m[15, :].is_zero_matrix and common*(m[g, :]+r+p) == sp.zeros(1, 9)
    # Equality case of the sharp lower bound D >= (4/5) L.
    x = sp.Matrix([1 if i in (3, 7, 11) else 2 for i in cols])
    assert 5*(m[t_a+t_b, :]*x).dot(m[t_a+t_b, :]*x) == 4*(common*m[g, :]*x)[0]**2/3
    quiet = sp.Matrix.hstack(*m[t_a+t_b, :].nullspace())
    first = m*quiet
    second = h*first
    assert quiet.cols == 3 and first[g, :].rank() == 2
    assert second[t_a, :].is_zero_matrix and second[31, :].is_zero_matrix
    assert second[t_b[:3], :] == -2*first[g, :]
    # Equal corners within each face.
    uniform = sp.zeros(36, 3)
    for i in cols:
        uniform[i, i//4] = 1
    y = h*uniform
    assert y[g, :] == -3*sp.eye(3)
    assert y[t_a+t_b, :].T*y[t_a+t_b, :] == 2*(sp.eye(3)+sp.ones(3))
    return dict(first_order_quiet_dimension=quiet.cols, local_rank=first[g, :].rank(),
                second_order_map="H^2_B_corners = -2 H_local", coherent_bound="4/5")


def nonlinear_examples():
    runs = []
    traces = {}
    for n, eps in [(1., 1e-5), (5.77, 1e-5), (5.77, 1e-4), (5.77, 1e-6)]:
        t, gates, local, drift = full_run(n, eps, 100, samples=24)
        peak = gates[1].argmax()
        runs.append(dict(load=n, seed=eps, peak_B_share=float(gates[1, peak]),
                         peak_cycle=float(t[peak]), norm_error=float(drift)))
        traces[n, eps] = (t, gates[1])
    t, gate, local, _ = full_run(5.77, 0., 3, samples=100)
    # In quadrature, the two copies have zero real registered overlap for all t.
    for theta in (.01, .2, np.pi/4):
        for s in np.linspace(0, T, 25):
            y = U @ (np.exp(-1j*E*s)*U[0])
            x = np.sqrt(5.77)*(np.cos(theta)*A+1j*np.sin(theta)*B) @ y
            np.testing.assert_allclose(cell.rhs(x), -1j*cell.H0@x, atol=3e-13)
    return runs, traces, (t, local)


def draw(loads, radii, bands, traces, pulse):
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import pyplot as plt
    from matplotlib.ticker import PercentFormatter
    ink, teal, orange, purple = "#152E44", "#00796F", "#BB461D", "#604890"
    plt.rcParams.update({"text.color":ink, "axes.labelcolor":ink, "axes.edgecolor":"#BFCED4",
                         "xtick.color":"#456072", "ytick.color":"#456072",
                         "axes.spines.top":False, "axes.spines.right":False})
    fig, axes = plt.subplots(1, 3, figsize=(14.3, 5.4))
    fig.subplots_adjust(left=.065, right=.975, bottom=.225, top=.73, wspace=.34)
    fig.text(.038, .905, "Three synchronized gates and a disturbance in the other chamber",
             fontsize=20, weight="bold")
    fig.text(.04, .81, "Stage VII   /   dimensionless load and time   /   the three inputs begin 120° apart",
             fontsize=12, color="#456072")
    ax = axes[0]
    ax.plot(pulse[0], pulse[1], color=teal, lw=2.6)
    ax.axhline(0, color=orange, lw=2)
    ax.set(xlim=(0, 3), ylim=(-.02, .5), yticks=np.arange(0, .51, .1),
           xticks=[0, 1, 2, 3], xlabel="Pulse cycles")
    ax.yaxis.set_major_formatter(PercentFormatter(1, 0))
    ax.text(1.5, .462, "Local gates combined", ha="center", color=teal, weight="bold")
    ax.text(1.5, .024, "Fourth faces stay empty", ha="center", color=orange,
            bbox=dict(facecolor="white", edgecolor="none", pad=.5))
    ax = axes[1]
    for b in bands:
        ax.axvspan(b["low"], b["high"], color=orange, alpha=.14)
    ax.plot(loads, radii, color=orange, lw=2.1)
    ax.set(xlim=(0,8), ylim=(.994,1.174), xlabel="Initial squared norm N",
           xticks=range(0,9,2), yticks=[1,1.05,1.1,1.15])
    ax.text(.35, 1.13, "Above 1 means\nexponential growth", color=orange, weight="bold")
    ax = axes[2]
    for n, color in ((1., purple), (5.77, teal)):
        t, y = traces[n, 1e-5]
        ax.semilogy(np.arange(100)+.5, y[1:].reshape(100, 24).max(axis=1), color=color,
                    lw=2.1, label=f"N = {n:g}")
    ax.set(xlim=(0,100), ylim=(1e-14, .001), xlabel="Pulse cycles",
           yticks=[1e-13, 1e-10, 1e-7, 1e-4])
    ax.legend(loc="upper left", frameon=False)
    for ax, name in zip(axes, ["Unperturbed occupation", "Amplitude factor per cycle",
                               "TetB fourth-face norm fraction"]):
        ax.set_title(name, loc="left", pad=14, weight="bold", fontsize=12)
        ax.grid(axis="y", color="#e5ecf0", lw=.8)
        ax.set_axisbelow(True)
    fig.text(.041,.06,"Left and right use fractions of total squared norm. Right shows the largest sampled value per cycle after a 10⁻⁵ amplitude seed.",
             size=10.5, color="#40576B")
    fig.savefig(HERE/"gate-pulses.png", dpi=170)
    fig.savefig(HERE/"gate-pulses.pdf")
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    check_blocks()
    corner_checks()
    ix = stage_ix_check()
    bands, loads, radii, error = scan()
    trials = validation()
    assert max(v["relative_error_40"] for v in trials) < .002
    runs, traces, pulse = nonlinear_examples()
    result = dict(period=T, peak_local_fraction=DEPTH, bands=bands, symplectic_error=error,
                  full_checks=trials, simulations=runs, stage_ix=ix)
    (HERE/"gate-pulses.json").write_text(json.dumps(result, indent=2)+"\n")
    if args.plot:
        draw(loads, radii, bands, traces, pulse)
    print("Verified pulse, band scan, nonlinear response and Stage IX onset identities.")
