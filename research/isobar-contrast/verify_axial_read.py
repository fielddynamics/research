#!/usr/bin/env python3
"""Axial response to incomplete gate filling in the 33-coordinate Stage VII cell."""
import argparse
import json
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

from verify_circulating_face import native, vortex

W = 1.1
PERIOD = 2*np.pi/W
STEP = PERIOD/3
ORDERS = [(0,1,2), (0,2,1)]
Z, LABELS = vortex(0, 1)
BOTTOM = np.array([native.outer[0,0,j] for j in LABELS])
AXIS = np.array([native.inner[0,0], native.O, native.inner[1,0]])
R = abs(Z[BOTTOM[0]])
PHASE = Z[BOTTOM]/R
LAYERS = [(0,0)]+[(1,j) for j in LABELS]+[(0,j) for j in LABELS]+[(1,0)]


def paths():
    """Exact symbolic shortest-path coefficients for all axes and both ends."""
    g = sp.Symbol("g")
    H = sp.Matrix(np.rint(native.H0*10).astype(int))/10
    V = sp.Matrix(np.rint(native.V*2).astype(int))/2
    np.testing.assert_array_equal(np.array(H,float), native.H0)
    np.testing.assert_array_equal(np.array(V,float), native.V)
    K = H+g*V
    K2 = K*K
    K3 = K2*K
    for s in range(2):
        for i in range(4):
            a, b = native.inner[s,i], native.inner[1-s,i]
            for j in range(4):
                if j == i:
                    continue
                t = native.outer[s,i,j]
                assert K[a,t] == -2 and K[native.O,t] == K[b,t] == K2[b,t] == 0
                assert K2[native.O,t] == 2+g
                assert sp.expand(K3[b,t]) == -2-g-2*g**3
                middle = [k for k in range(4) if k not in (i,j)]
                assert K[native.inner[1-s,j],t] == -g
                assert all(K2[native.inner[s,k],t] == g*g for k in middle)
    np.testing.assert_allclose(R*R, 75/1232, atol=1e-15)
    np.testing.assert_allclose((native.V@Z)[BOTTOM], Z[BOTTOM]/10, atol=1e-14)
    # Face centers in the Stage VII sign convention, projected on -S_0.
    heights = [(-1)**s*native.S[i]@(-native.S[0])/3 for s,i in LAYERS]
    np.testing.assert_allclose(heights, [-1]+[-1/3]*3+[1/3]*3+[1])


def initial(fill, hand=1, slots=BOTTOM):
    """Occupation fractions before common normalization, other sites untouched."""
    y = (Z if hand == 1 else Z.conj()).copy()
    y[slots] *= np.sqrt(fill)
    return y/np.linalg.norm(y)


def imbalance(fill):
    x = np.sqrt(fill)
    norm2 = 1+R**2*(sum(fill)-3)
    d = R*(PHASE@x)/np.sqrt(norm2)
    u = (native.CHI+R**2*(x-1).sum()/10)/norm2
    state = initial(fill)
    np.testing.assert_allclose(np.vdot(state,native.V@state).real/2, u, atol=1e-14)
    np.testing.assert_allclose(abs(d)**2, R**2*np.sum((x-np.roll(x,1))**2)/(2*norm2), atol=1e-14)
    g = native.gain(u)
    return d, g, np.array([2j, -(2+g)/2, -1j*(2+g+2*g**3)/6])*d


def solve(rhs, start, end, times=None):
    sol = solve_ivp(rhs, (0,end), start, method="DOP853", t_eval=times,
                    rtol=3e-12, atol=3e-14)
    assert sol.success
    return sol.y if times is not None else sol.y[:,-1]


def static():
    times = np.unique(np.r_[.0001,.0002,.001,.1,1.,STEP, np.linspace(0,PERIOD,160)])
    results = {}
    for name, fill in (("full",[1.]*3), ("even_loss",[5/6]*3), ("one_half",[.5,1.,1.]),
                       ("nine_balanced",[.75]*3), ("nine_uneven",[1.,.75,.5]),
                       ("one_empty",[0.,1.,1.]), ("unequal",[.1,.6,.83])):
        d,g,lead = imbalance(fill)
        a = solve(lambda t,y:native.rhs(y),initial(fill),PERIOD,times)
        np.testing.assert_allclose(np.sum(abs(a)**2,axis=0),1,atol=2e-10,rtol=0)
        if abs(d) < 1e-12:
            assert np.max(abs(a[AXIS])) < 1e-9
        else:
            # Compare the complex amplitudes, including signs, to the Taylor terms.
            t = .001
            at = a[AXIS, np.searchsorted(times,t)]
            np.testing.assert_allclose(at/(lead*t**np.arange(1,4)),1,rtol=.016,atol=0)
        results[name] = dict(fill=fill, imbalance2=abs(d)**2, gain=g,
                             peak_sampled_top=float(np.max(abs(a[AXIS[2]])**2)),
                             populations_at_1=(abs(a[AXIS,np.searchsorted(times,1.)])**2).tolist())
    return results


def kernel(delays):
    """Full symmetric reference. The gain variation lives in a nontrivial C3 sector."""
    energies, basis = np.linalg.eigh(native.H)
    def transfer(t):
        return (basis[AXIS[-1]]*basis[BOTTOM[0]])@np.exp(-1j*np.outer(energies-W,t))
    return np.array([abs(sum(PHASE[k]*transfer((3-j)*delays)
                             for j,k in enumerate(order)))**2 for order in ORDERS])


def sweep(fills, delay, hand=1, finite=True, slots=BOTTOM):
    """Propagate a background, the derivative and two nonlinear controls together.

    Collinear strokes in the rotating frame are normalized to fixed total norm.
    Rows are simultaneous independent experiments, each with one fill and order.
    """
    y = np.repeat([initial(fill,hand,slots) for fill in fills],2,axis=0)
    size = len(y)
    eps = 1e-5
    base = native.H0-W*np.eye(33)
    state = np.zeros((5 if finite else 3,size,33),complex)
    state[0] = y
    if finite:
        state[3:] = y
    def proj(a,b):
        return np.sum(a.conj()*b, axis=-1,keepdims=True).real

    def rhs(_,flat):
        batch = flat.reshape(state.shape)
        v = batch@native.V
        h = batch@base
        u = proj(batch,v)/2
        g = native.gain(u)
        out = h+g*v
        out[1:3] = h[1:3]+g[0]*v[1:3]
        # Row 1 includes d(gain). Row 2 follows the same background with d(gain)=0.
        out[1] += native.curvature(u[0])/2*proj(batch[1],v[0])*v[0]
        return -1j*out.ravel()

    for step in range(3):
        drive = np.zeros_like(y)
        for i in range(size):
            k = ORDERS[i%2][step]
            drive[i,BOTTOM[k]] = PHASE[k]**hand
        state[1:3] += drive-proj(y,drive)*y
        if finite:
            for row,sign in [(3,1),(4,-1)]:
                state[row] += sign*eps*drive
                state[row] /= np.linalg.norm(state[row],axis=1,keepdims=True)
        state = solve(rhs,state.ravel(),delay).reshape(state.shape)
        y = state[0]
        np.testing.assert_allclose(proj(y,y),1,rtol=0,atol=1e-9)
    if finite:
        fd = (state[3]-state[4])/(2*eps)
        np.testing.assert_allclose(state[1],fd,atol=3e-6,rtol=3e-6)
    top = state[:,:,AXIS[-1]]
    return np.stack([abs(top[1])**2,abs(top[2])**2,
                     2*(top[0].conj()*top[1]).real,abs(top[0])**2]).reshape(4,-1,2)


def check_bridge():
    rng = np.random.default_rng(6419)
    for hand in (1,-1):
        for f in rng.uniform(.001,1,(64,3)):
            y = initial(f, hand)
            velocity = native.rhs(y)
            speed = (y[BOTTOM].conj()*velocity[BOTTOM]).real/abs(y[BOTTOM])
            np.testing.assert_allclose(abs(velocity[AXIS[0]])**2, 8*(speed@speed)/3,
                                       rtol=0,atol=1e-13)


def run():
    paths()
    check_bridge()
    fixed = static()
    names = ["full","even_loss","half_2","quarter_2","tenth_2","percent_2",
             "empty_1","empty_2","empty_3"]
    fills = [[1.]*3,[5/6]*3,[1,.5,1],[1,.25,1],[1,.1,1],[1,.01,1],
             [0,1,1],[1,0,1],[1,1,0]]
    stats = {}
    for ratio in [.95,1.,1.05]:
        result = sweep(fills,ratio*STEP)
        np.testing.assert_allclose(result[0,0],kernel(np.array([ratio*STEP]))[:,0],atol=2e-10)
        stats[str(ratio)] = {name: dict(zip(("sensitivity","fixed_gain_perturbation",
                            "occupation_derivative","unperturbed_occupation"),result[:,j].tolist()))
                            for j,name in enumerate(names)}
    rev = sweep([fills[0],fills[-1]],STEP,hand=-1)
    for j,name in enumerate(("full","empty_2")):
        np.testing.assert_allclose(rev[0,j,::-1],stats["1.0"][name]["sensitivity"],atol=1e-9)
    intermediate = {}
    for chamber in [1,0]:
        slots = np.array([native.inner[chamber,j] for j in LABELS])
        response = sweep(fills[-3:],STEP,slots=slots)
        intermediate["B" if chamber else "A"] = response[0].tolist()
    return dict(period=PERIOD, assumed_delay=STEP, static=fixed, sweeps=stats,
                intermediate_vacancies=intermediate, reversed_hand=rev[0].tolist())


def draw(report,path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyArrowPatch
    navy, teal, orange, gray = "#152F4C", "#00786D", "#BC4F29", "#53677C"
    with plt.rc_context({"font.size": 10, "text.color": navy, "axes.labelcolor": gray,
                         "xtick.color": gray, "ytick.color": gray}):
        fig = plt.figure(figsize=(12.8,6.55))
        fig.text(.036,.914,"How a partly filled lower face changes the upper signal",
                 fontsize=19,weight="bold")
        fig.text(.037,.856,"Stage VII   /   Face-normal vortex   /   A driven test in model units",
                 fontsize=11,color=gray)
        ax = fig.add_axes([.04,.19,.39,.535])
        bx = fig.add_axes([.57,.235,.392,.468])
        ax.set_title("A   Paths from bottom to top",loc="left",pad=16,weight="bold")
        ax.axis("off")
        ax.set(xlim=(-1.5,3.05),ylim=(-1.27,1.24))
        def arrow(x,y,u,v,style="-",color="#98AABB"):
            ax.add_patch(FancyArrowPatch((x,y),(u,v),arrowstyle="-|>",mutation_scale=12,
                                         ls=style,lw=1.55,color=color,shrinkA=12,shrinkB=14))
        for x in [-1,0,1]:
            ax.plot([0,x],[-1,-1/3],color="#D2DFE6",zorder=-1)
            ax.plot([x,0],[1/3,1],color="#D2DFE6",zorder=-1)
            for u in [-1,0,1]:
                if u!=x:
                    ax.plot([x,u],[-1/3,1/3],color="#D2DFE6",zorder=-1)
        for x in (0,1):
            arrow(-1,-1/3,x,1/3,color=teal)
            arrow(x,1/3,0,1,color=teal)
        arrow(0,-1,.53,0,"--",orange)
        arrow(.53,0,0,1,"--",orange)
        arrow(-1,-1/3,.53,0,"--",orange)
        arrow(-1,-1,-1,-1/3,color=teal)
        arrow(-1,-1,0,-1,color=teal)
        for i,(s,j) in enumerate(LAYERS):
            x = 0 if i in (0,7) else (i-1)%3-1
            height = [-1,-1/3,1/3,1][0 if i==0 else 3 if i==7 else 1 if i<4 else 2]
            ax.scatter(x,height,s=780,color=navy if s==0 else teal,zorder=3)
            ax.text(x,height,"AB"[s]+str(j),ha="center",va="center",
                    color="white",weight="bold",zorder=4)
        ax.scatter(.53,0,s=485,color=orange,zorder=3)
        ax.text(.53,0,"O",ha="center",va="center",color="white",weight="bold",zorder=4)
        ax.scatter(-1,-1,s=270,marker="D",color=orange,zorder=3)
        for y,label in [(-1,"Lower face"),(-1/3,"Lower ring"),(0,"Shared Origin"),
                        (1/3,"Upper ring"),(1,"Upper face")]:
            ax.text(1.43,y,label,va="center",color=gray)
        ax.text(-1,-1.22,"Gate 1",ha="center",color=orange,weight="bold")
        bx.set_title("B   Upper amplitude sensitivity, squared",loc="left",pad=22,weight="bold")
        bx.spines[:].set_visible(False)
        bx.tick_params(length=0,pad=6)
        bx.set_axisbelow(True)
        bx.grid(axis="y",lw=.7,color="#DFE7ED")
        bx.set(ylim=(0,.215),ylabel="Squared response per unit pulse",
               xlabel="Initial occupation of gate 2 relative to the reference")
        names = ["full","half_2","percent_2","empty_2"]
        for i, (label,col) in enumerate([("1 → 2 → 3",teal),("1 → 3 → 2",orange)]):
            vals = [report["sweeps"]["1.0"][k]["sensitivity"][i] for k in names]
            bars = bx.bar(np.arange(4)+.34*(i-.5),vals,.32,color=col,label=label)
            bx.bar_label(bars,fmt="%.3f",padding=4,color=col,fontsize=9)
        bx.set_xticks(np.arange(4),["100%","50%","1%","0%"])
        bx.legend(frameon=False,loc="upper right",ncol=1)
        fig.text(.04,.10,"A   Face centers are arranged by height. Selected paths run through the Origin (dashes) or across chamber links (solid arrows).",
                 fontsize=9.6,color=gray)
        fig.text(.04,.055,"B   Each gate receives one weak pulse, spaced by a third of the reference period. The preferred order changes with fill and timing.",
                 fontsize=9.6,color=gray)
        fig.savefig(path,dpi=180)
        plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json",type=Path)
    parser.add_argument("--figure",type=Path)
    args = parser.parse_args()
    report = run()
    if args.json:
        args.json.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    if args.figure:
        draw(report,args.figure)
    print("All path, imbalance, finite-pulse and sweep checks passed.")
    for name,row in report["sweeps"]["1.0"].items():
        print(name, row["sensitivity"])
    print(report["intermediate_vacancies"])
