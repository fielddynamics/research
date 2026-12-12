#!/usr/bin/env python3
"""Initial three-side competition and subsequent full Stage VII pulse response."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import block_diag
from scipy.optimize import brentq

from verify_side_competition import native, stack, IDENTITY

CYCLE = np.sqrt(3)/2*np.array([[0.,-1,1],[1,0,-1],[-1,1,0]])
TIMES = np.linspace(0, 3, 601)


def vortex(face, hand):
    labels = [j for j in range(4) if j != face]
    q = np.zeros(4, dtype=complex)
    q[labels] = 2/np.sqrt(3)*np.exp(hand*2j*np.pi*np.arange(3)/3)
    axis = native.S.T@q/4
    np.testing.assert_allclose(native.S@axis, q, atol=1e-14)
    assert abs(axis@axis) < 1e-14 and abs(native.S[face]@axis) < 1e-14
    x = native.X/np.sqrt(native.X@native.G@native.X)
    z = native.embed(axis)@x
    np.testing.assert_allclose(np.vdot(z,z), 1, atol=1e-14)
    np.testing.assert_allclose(native.rhs(z), -1.1j*z, atol=1e-14)
    return z, labels


def load(z, ix, increments):
    r = abs(z[ix])
    target = r+increments
    assert min(target) > 0 and target@target < 1
    y = z*np.sqrt((1-target@target)/(1-r@r))
    y[ix] = z[ix]*target/r
    return y


def audit():
    cycle = np.roll(np.eye(3, dtype=int), 1, axis=0)
    skew = cycle-cycle.T
    np.testing.assert_array_equal(skew.T@skew, 3*np.eye(3, dtype=int)-1)
    np.testing.assert_array_equal(np.ones((3,3), dtype=int)@skew, 0)
    np.testing.assert_allclose(CYCLE, np.sqrt(3)/2*skew)
    rng = np.random.default_rng(6416)
    cases = 0
    for face in range(4):
        for hand in (-1,1):
            z, labels = vortex(face, hand)
            for chamber in (0,1):
                ix = np.array([native.outer[chamber,face,j] for j in labels])
                assert abs(z[native.inner[chamber,face]]) < 1e-14
                np.testing.assert_allclose((native.V@z)[ix], .1*z[ix], atol=1e-14)
                increments = np.vstack((.01*np.eye(3),rng.uniform(-.16,.16,(50,3))))
                for s in increments:
                    y = load(z, ix, s)
                    rate = (y[ix].conj()*native.rhs(y)[ix]).real/abs(y[ix])
                    np.testing.assert_allclose(rate, hand*CYCLE@s, atol=2e-14, rtol=0)
                    cases += 1
    return cases


def flow(hand):
    z, labels = vortex(0, hand)
    ix = np.array([native.outer[0,0,j] for j in labels])
    r, phase = abs(z[ix]), z[ix]/abs(z[ix])
    rest = z.copy()
    rest[ix] = 0
    tangent = -rest*r[0]/(1-r@r)
    tangent[ix[0]] = phase[0]
    v = stack(native.V@z)
    u = np.vdot(z,native.V@z).real/2
    L = native.H-1.1*IDENTITY
    H = 2*block_diag(L,L)+native.curvature(u)*np.outer(v,v)
    generator = np.vstack((H[33:], -H[:33]))/2
    readout = np.c_[phase.real[:,None]*IDENTITY[ix],phase.imag[:,None]*IDENTITY[ix]]
    np.testing.assert_allclose(readout@generator@stack(tangent),hand*CYCLE[:,0], atol=1e-13)
    def solve(rhs, start):
        sol = solve_ivp(rhs, (0, TIMES[-1]), start, method="DOP853", dense_output=True,
                        rtol=1e-12, atol=1e-14, max_step=.015)
        assert sol.success
        return sol.sol
    linear = solve(lambda t,p: generator@p, stack(tangent))
    response = readout@linear(TIMES)
    def nonlinear(h):
        y = load(z, ix, np.array([h,0.,0.]))
        trajectory = solve(lambda t,p: native.rhs(p)+1.1j*p, y)(TIMES)
        np.testing.assert_allclose(np.sum(abs(trajectory)**2,axis=0), 1, atol=1e-11, rtol=0)
        return abs(trajectory[ix])
    eps = 1e-5
    finite = (nonlinear(eps)-nonlinear(-eps))/(2*eps)
    np.testing.assert_allclose(finite, response, atol=1e-7, rtol=0)
    def first_zero(row):
        a = row@response
        j = np.where(a[1:-1]*a[2:] < 0)[0][0]+1
        return brentq(lambda t: row@readout@linear(t), TIMES[j], TIMES[j+1])
    suppressed = 2 if hand == 1 else 1
    times = [first_zero(np.eye(3)[suppressed]), first_zero(np.array([0.,1.,-1.]))]
    return response, times


def plot(path, response, times):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    navy, teal, orange, gray = "#15324B", "#00766E", "#BB4927", "#53677C"
    with plt.rc_context({"font.size": 10, "text.color": navy, "axes.labelcolor": gray,
                         "xtick.color": gray, "ytick.color": gray}):
        fig, (ax, bx) = plt.subplots(1,2,figsize=(12,5.7),gridspec_kw={"width_ratios":[.95,1.45]})
        fig.subplots_adjust(left=.035, right=.963, bottom=.24, top=.72, wspace=.22)
        fig.text(.034,.896,"A circulating face sends the two neighbors in opposite directions",
                 fontsize=17,weight="bold")
        fig.text(.035,.812,"Stage VII   /   Face-normal circulation   /   One small pulse on side 1",color=gray,fontsize=11)
        ax.set_title("A   Initial amplitude rates",loc="left",weight="bold",pad=13)
        ax.set_aspect("equal")
        ax.axis("off")
        x = np.array([[0,np.sqrt(3)],[-1,0],[1,0]])
        for i,(col,title,val) in enumerate(zip([navy,teal,orange],
                ["1   Pulse","2   Grows","3   Shrinks"],["0","+0.866","−0.866"])):
            tri = (x[i]+x)/2
            ax.fill(*tri.T, color=col)
            m = tri.mean(axis=0)
            ax.text(m[0],m[1]+.034,title,ha="center",color="white",weight="bold",fontsize=9)
            ax.text(m[0],m[1]-.105,val,ha="center",color="white",fontsize=9)
        ax.text(0,.49,"Center",ha="center",color=gray)
        bx.set_title("B   Response in the full 33-amplitude cell",loc="left",weight="bold",pad=13)
        bx.spines[:].set_visible(False)
        bx.tick_params(length=0,pad=6)
        bx.set_axisbelow(True)
        bx.grid(axis="y",lw=.7,color="#DFE7ED")
        bx.axhline(0,color=gray,lw=1)
        bx.axvspan(0,times[0],color="#edf5f6")
        for i,col in [(1,teal),(2,orange)]:
            bx.plot(TIMES,response[i],color=col,lw=2.4,label=f"Side {i+1}")
        bx.axvline(times[1],ls=":",color=navy,lw=1)
        bx.text(times[1]+.04,.425,"Sides cross",color=navy)
        bx.legend(frameon=False,ncol=2,loc="lower left")
        bx.set(xlim=(0,3),ylim=(-.32,.50),xlabel="Model time",ylabel="Amplitude change per unit pulse")
        fig.text(.035,.087,"A   The outer tiles start at equal amplitude and phases 120° apart. Reversing circulation exchanges sides 2 and 3.",
                 color=gray,fontsize=9.7)
        fig.text(.035,.042,"B   Shading marks the first interval with opposite responses. The initial rates alone do not determine the later motion.",
                 color=gray,fontsize=9.7)
        fig.savefig(path,dpi=180)
        plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json",type=Path)
    parser.add_argument("--figure",type=Path)
    args = parser.parse_args()
    count = audit()
    plus,times = flow(1)
    minus,other = flow(-1)
    np.testing.assert_allclose(minus,plus[[0,2,1]],atol=2e-11)
    np.testing.assert_allclose(times,other,atol=2e-11)
    result = dict(initial_rate_checks=count, initial_matrix=CYCLE.tolist(),
                  first_suppression_end=times[0], first_neighbor_crossing=times[1],
                  forward_samples={str(t):plus[:,int(t*200)].tolist() for t in (.1,.5,1,1.5,2,3)})
    content = json.dumps(result,indent=2,allow_nan=False)
    print(content)
    if args.json:
        args.json.write_text(content+"\n")
    if args.figure:
        plot(args.figure,plus,times)


if __name__ == "__main__":
    main()
