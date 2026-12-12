#!/usr/bin/env python3
"""Three outer tiles of one Stage VII face at a matched chamber frequency."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import block_diag, null_space
from scipy.optimize import brentq

from verify_parity_response import crossing, stable_mix, native, overlap, IDENTITY
from verify_three_sweeps import (data, gaps, occupancy_vector_b, metric_setup,
                                 walk, RULES, SCALE)

FACE = np.array([native.outer[0, 0, j] for j in (1, 2, 3)])
READ = np.r_[FACE, native.outer[0, 1, 0]]
AVG = np.ones((3, 3))/3
DIFF = np.eye(3)-AVG


def stack(v):
    return np.r_[v.real, v.imag]


class Chamber:
    def __init__(self):
        match = crossing()
        g, w, _, _, x, y = match
        a, b = stable_mix(1., match)
        self.x, self.y = np.sqrt(a)*x, np.sqrt(b)*y
        self.w, self.u = w, overlap(g)
        self.L = native.H0+g*native.V-w*IDENTITY
        self.f = native.curvature(self.u)
        self.kd = 2*(1-w)
        d = (IDENTITY[FACE[0]]-IDENTITY[FACE[1]])/np.sqrt(2)
        self.relaxed_kd = 2/(d@np.linalg.pinv(self.L, rcond=1e-11)@d)
        np.testing.assert_allclose(self.L[np.ix_(FACE, FACE)],
                                   (1-w)*np.eye(3)-np.ones((3, 3)))

    def state(self, degrees):
        return self.x+np.exp(1j*np.deg2rad(degrees))*self.y

    def response(self, degrees):
        z = self.state(degrees)
        r = abs(z[FACE[0]])
        phase = z[FACE[0]]/r
        v = (native.V@z)[FACE[0]]*phase.conjugate()
        p = v.real-2*self.u*r
        ks = (2*(-2-self.w)+3*self.f*p*p)/(1-3*r*r)**2
        velocity = self.f*p*v.imag/(2*(1-3*r*r))
        return ks, (ks-self.kd)/3, velocity

    def roots(self):
        # Clear positive denominators in the frozen mixed derivative.
        # R=|z_1|^2 and P=Re(conj(z_1)*(Vz)_1)-2uR are affine in cos(phi).
        def rp(angle):
            z = self.state(angle)
            r = abs(z[FACE[0]])**2
            return np.array([r, (z[FACE[0]].conj()*(native.V@z)[FACE[0]]).real-2*self.u*r])
        lo, hi = rp(180), rp(0)
        r, p = [np.polynomial.Polynomial(c) for c in
                np.column_stack(((hi+lo)/2, (hi-lo)/2))]
        poly = (2*(-2-self.w)-self.kd*(1-3*r)**2)*r+3*self.f*p**2
        roots = [np.rad2deg(np.arccos(v.real)) for v in poly.roots()
                 if abs(v.imag) < 1e-10 and -1 < v.real < 1]
        assert len(roots) == 1
        root = brentq(lambda t: self.response(t)[1], 0, 180)
        np.testing.assert_allclose(roots, [root], rtol=1e-8)
        return root

    @staticmethod
    def load(z, change):
        # Fix the three tile phases and rescale the rest as one profile.
        r = abs(z[FACE])
        final = r+change
        assert min(final) > 0 and final@final < 1
        out = z*np.sqrt((1-final@final)/(1-r@r))
        out[FACE] = final*z[FACE]/r
        return out

    def matrices(self, degrees):
        z = self.state(degrees)
        r = abs(z[FACE[0]])
        phase = z[FACE[0]]/r
        rest = z.copy()
        rest[FACE] = 0
        tangent = stack(phase*IDENTITY[FACE].T-r*rest[:, None]/(1-3*r*r))
        readout = np.c_[phase.real*IDENTITY[READ], phase.imag*IDENTITY[READ]]
        v = stack(native.V@z)
        hessian = 2*block_diag(self.L, self.L)+self.f*np.outer(v, v)
        ks, cross, velocity = self.response(degrees)
        np.testing.assert_allclose(tangent.T@hessian@tangent, ks*AVG+self.kd*DIFF, atol=1e-11)
        np.testing.assert_allclose(readout[:3]@tangent, np.eye(3), atol=1e-12)
        generator = np.vstack((hessian[33:], -hessian[:33]))/2
        np.testing.assert_allclose((readout@generator@tangent)[1:, 0], velocity, atol=1e-12)
        return tangent, readout, hessian, generator

    def verify_static(self, degrees):
        z = self.state(degrees)
        tangent, readout, hessian, _ = self.matrices(degrees)
        # Impose unit norm and prescribed changes in the three radial coordinates.
        free = null_space(np.vstack([stack(z), readout[:3]]))
        opt = tangent-free@np.linalg.pinv(free.T@hessian@free, rcond=1e-11)@(free.T@hessian@tangent)
        np.testing.assert_allclose(free.T@hessian@opt, 0, atol=2e-9)
        if 0 < abs(degrees) < 180:
            np.testing.assert_allclose(opt.T@hessian@opt, self.relaxed_kd*DIFF, atol=2e-8)
        # Differentiate the original nonlinear energy independently of the Hessian.
        h = 2e-5
        fd = sum(i*j*native.energy(self.load(z, h*np.array([i,j,0])))
                 for i in (-1,1) for j in (-1,1))/(4*h*h)
        np.testing.assert_allclose(fd, self.response(degrees)[1], atol=3e-5)

    def flow(self, degrees, times):
        z = self.state(degrees)
        tangent, out, _, generator = self.matrices(degrees)

        def evolve(rhs, start):
            sol = solve_ivp(rhs, (0., times[-1]), start, method="DOP853",
                            t_eval=times, max_step=.01, rtol=2e-12, atol=2e-14)
            assert sol.success
            return sol.y

        response = out@evolve(lambda t, p: generator@p, tangent[:, 0])
        h = 1e-6
        def probe(sign):
            initial = self.load(z, np.array([sign*h,0,0]))
            solution = evolve(lambda t, p: native.rhs(p)+1j*self.w*p, initial)
            np.testing.assert_allclose(np.sum(abs(solution)**2, axis=0), 1., atol=1e-11, rtol=0)
            return abs(solution[READ])
        finite = (probe(1)-probe(-1))/(2*h)
        np.testing.assert_allclose(finite, response, atol=2e-7, rtol=0)
        np.testing.assert_allclose(response[1], response[2], atol=1e-12)
        # Nonuniform differences remove the scalar gain drive exactly to linear order.
        r2 = abs(z[FACE[0]])**2
        source = IDENTITY[FACE[0]]+r2/(1-3*r2)*IDENTITY[FACE].sum(axis=0)
        eig, basis = np.linalg.eigh(self.L)
        contrast = (basis[READ[1]]-basis[READ[3]])*(basis.T@source)
        np.testing.assert_allclose(response[1]-response[3],
                                   contrast@np.cos(eig[:, None]*times), atol=1e-10)
        return response


def nuclear_check(c):
    """Conditional transfer of dimensionless shape only, no fitted MeV coefficient."""
    _, binding = data()
    target = gaps(binding)
    evaluate = metric_setup(target)
    labels = ["relaxed", "held_0", "held_90"]
    ratios = np.array([0., c.response(0)[0]/c.kd, c.response(90)[0]/c.kd])
    out = {}
    for rule in RULES:
        for mode in ("serial", "forward"):
            inverse = np.argsort(walk(3, mode, mode))
            h = {}
            for k in binding:
                if k[0] % 2 or k[1] % 2:
                    continue
                q = occupancy_vector_b(*k, rule)[inverse].reshape(4,4,4).sum(axis=2)/2
                q = q-q.mean(axis=1, keepdims=True)
                lateral = q[~np.eye(4, dtype=bool)].reshape(4,3)
                e = np.sum((lateral@DIFF)**2)+ratios*np.sum((lateral@AVG)**2)
                assert np.all(e <= np.sum(q*q)+1e-12)
                h[k] = SCALE*sum(k)*e
            stats = evaluate(gaps(h))
            out[rule+"_"+mode] = {label: stats[str(j+1)] for j, label in enumerate(labels)}
    return dict(baseline=stats["none"], measured_contrast=target[50,82]-target[52,80],
                ratios=dict(zip(labels, ratios)), trials=out)


def figure(c, root, times, series, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    navy, teal, orange, gray = "#15324B", "#00766E", "#BB4927", "#53677C"
    with plt.rc_context({"font.size": 10, "text.color": navy, "axes.labelcolor": gray,
                         "xtick.color": gray, "ytick.color": gray}):
        fig, (ax, bx) = plt.subplots(1, 2, figsize=(12, 5.65))
        fig.subplots_adjust(left=.075, right=.97, bottom=.24, top=.70, wspace=.31)
        fig.text(.033, .89, "When does one side make the next harder to fill?",
                 fontsize=19, weight="bold")
        fig.text(.034, .812, "Stage VII   /   One face of TetA   /   Fixed total occupation   /   Dimensionless response",
                 fontsize=11, color=gray)
        for panel in (ax, bx):
            panel.spines[:].set_visible(False)
            panel.tick_params(length=0, pad=6)
            panel.set_axisbelow(True)
            panel.grid(axis="y", color="#DFE7ED", lw=.8)
            panel.axhline(0, color=gray, lw=1)
        ax.set_title("A   Extra cost on side 2 when side 1 grows", loc="left", weight="bold", pad=15)
        angles = np.linspace(-16,16,501)
        ax.axvspan(-root, root, color="#fce9de")
        ax.plot(angles, [c.response(k)[1] for k in angles], color=navy, lw=2.1)
        ax.set(xlabel="Relative phase of the two matched modes (degrees)",
               ylabel="Mixed energy derivative", xlim=(-16,16), ylim=(-2,3.55))
        ax.text(5.7, 2.42, "Positive inside\n±4.95°", color=orange, weight="bold")
        ax.text(-15.7, .22, "Competition", color=orange)
        ax.text(0, -1.58, "Cooperation", ha="center", color=teal)
        bx.set_title("B   Side 2 after a small pulse on side 1", loc="left", weight="bold", pad=15)
        for phase, color in [(3, orange), (-3, teal)]:
            bx.plot(times, series[phase][1], color=color, lw=2.2, label=f"{phase:+d}°")
            bx.plot(times, series[phase][3], color=color, ls="--", lw=1.4)
        bx.legend(ncol=2, frameon=False, loc="upper left")
        bx.set(xlabel="Model time", ylabel="Amplitude change per unit pulse", xlim=(0,times[-1]),
               ylim=(-.202,.213))
        fig.text(.035,.088,"A   The other tiles keep their relative amplitudes during loading. Allowing redistribution removes the positive mixed cost.",
                 color=gray,fontsize=9.6)
        fig.text(.035,.04,"B   Solid lines follow the neighboring side. Dashed lines follow a control tile on a different face of the same chamber.",
                 color=gray,fontsize=9.6)
        fig.savefig(path, dpi=180)
        plt.close(fig)


def run(path=None):
    c = Chamber()
    root = c.roots()
    times = np.linspace(0, .2, 161)
    series, results = {}, {}
    for t in (0, 3, -3, 5, 30, 90, 177, 180):
        c.verify_static(t)
        ks, cost, velocity = c.response(t)
        series[t] = c.flow(t, times)
        results[t] = dict(common_stiffness=ks, mixed=cost, initial_rate=velocity,
                          at_time_0_1=series[t][:, 80].tolist())
    np.testing.assert_allclose(series[3][1]-series[3][3], series[-3][1]-series[-3][3],
                               atol=1e-11)
    if path:
        figure(c, root, times, series, path)
    return dict(phase_threshold_degrees=root, held_difference=c.kd,
                relaxed_difference=c.relaxed_kd, interior_relaxed_cross=-c.relaxed_kd/3,
                phase_tests=results, nuclear=nuclear_check(c))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path)
    parser.add_argument("--figure", type=Path)
    args = parser.parse_args()
    report = run(args.figure)
    content = json.dumps(report, allow_nan=False, indent=2)
    if args.json:
        args.json.write_text(content+"\n")
    print(content)
