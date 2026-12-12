#!/usr/bin/env python3
"""Exact block dynamics and fill symmetry of the existing Stage VII chamber."""
import argparse
import json
from itertools import product
from pathlib import Path

import numpy as np
import sympy as sp

from scipy.integrate import solve_ivp, simpson

from verify_axial_read import (AXIS, BOTTOM, PERIOD, PHASE, R, Z, imbalance,
                              initial, native, solve)
from verify_three_sweeps import walk

FILLS = list(product(range(5), repeat=3))
REPS = sorted(set(tuple(sorted(m)) for m in FILLS))
TIMES = np.linspace(0., PERIOD, 129)
ROT = [0,2,3,1]
H = sp.Matrix(np.rint(10*native.H0).astype(int))/10
V = sp.Matrix(np.rint(2*native.V).astype(int))/2


def blocks():
    """Certify complete invariant subspaces in rational coordinates."""
    raw = []
    basis = []
    ops = []
    def add(b):
        gram = b.T*b
        h, v = [gram.inv()*b.T*k*b for k in (H,V)]
        assert H*b == b*h and V*b == b*v
        raw.append(b)
        q, _ = np.linalg.qr(np.array(b,dtype=float))
        basis.append(q)
        ops.append((q.T@native.H0@q, q.T@native.V@q))

    # Balanced 4x4 arrays, off diagonal with zero row/column sums.
    for parity in [1,-1]:
        uniform = sp.zeros(33, 3 if parity == 1 else 2)
        for (s,i,j), n in native.outer.items():
            uniform[n,0] = parity**s
        for (s,i), n in native.inner.items():
            uniform[n,1] = parity**s
        if parity == 1:
            uniform[native.O,2] = 1
        add(uniform)
        for q in native.S.T.tolist():
            t = sp.zeros(33,3)
            for (s,i,j), n in native.outer.items():
                t[n,0], t[n,1] = parity**s*q[i], parity**s*q[j]
            for (s,i), n in native.inner.items():
                t[n,2] = parity**s*q[i]
            add(t)
        for sign,dim in [(1,2),(-1,3)]:
            pairs = [(i,j) for i in range(4) for j in range(i+1,4)]
            seed = sp.zeros(33,6)
            sums = sp.zeros(4,6)
            for l,(i,j) in enumerate(pairs):
                sums[i,l],sums[j,l] = 1,sign
                for s in [0,1]:
                    seed[native.outer[s,i,j],l] = parity**s
                    seed[native.outer[s,j,i],l] = parity**s*sign
            d = seed*sp.Matrix.hstack(*sums.nullspace())
            assert d.cols == dim and H*d == d and V*d == -parity*sign*d/2
            add(d)
    for i,b in enumerate(raw):
        assert (b.T*b).det() != 0
        for a in raw[:i]:
            assert (a.T*b).is_zero_matrix
    basis = np.column_stack(basis)
    assert basis.shape == (33,33)
    np.testing.assert_allclose(basis.T@basis,np.eye(33),atol=1e-14)
    return basis,ops


def rotation():
    perm = np.arange(33)
    for (s,i,j), k in native.outer.items():
        perm[k] = native.outer[s,ROT[i],ROT[j]]
    for (s,i), k in native.inner.items():
        perm[k] = native.inner[s,ROT[i]]
    a = np.eye(33,dtype=int)[perm]
    for matrix in [H, V]:
        assert sp.Matrix(a)*matrix == matrix*sp.Matrix(a)
    rho = np.exp(2j*np.pi/3)
    p = np.stack([(np.eye(33)+rho**(-m)*a+rho**m*(a@a))/3 for m in range(3)])
    assert [np.linalg.matrix_rank(m) for m in p] == [13,10,10]
    np.testing.assert_allclose(p[1]@Z,Z,atol=1e-14)
    return p


def dynamics(states, basis=None, ops=None):
    """Batched row states. Only the overlap sum couples different blocks."""
    init = states if basis is None else states@basis
    def rhs(_, flat):
        y = flat.reshape(init.shape)
        if basis is None:
            h, v = y@native.H0, y@native.V
        else:
            h,v = np.empty_like(y),np.empty_like(y)
            i = 0
            for h0,v0 in ops:
                j = i+len(h0)
                h[:,i:j] = y[:,i:j]@h0
                v[:,i:j] = y[:,i:j]@v0
                i = j
        gain = native.gain((y.conj()*v).real.sum(axis=1,keepdims=True)/2)
        return (-1j*(h+gain*v)).ravel()
    step = solve_ivp(rhs, (0.,PERIOD), init.ravel(), method="DOP853",
                     t_eval=TIMES, rtol=2e-13, atol=2e-15, max_step=.025)
    assert step.success
    sol = step.y
    records = sol.T.reshape(len(TIMES),len(states),33)
    return records if basis is None else records@basis.T


def moments(m):
    x = np.sqrt(np.array(m)/4)
    d = PHASE@x/3
    c = 1/np.sqrt(1+R**2*(x@x-3))
    return x.mean(), d, c


def reserve(m):
    _,d,c = moments(m)
    return float(3*c*c*R*R*abs(d)**2) if len(set(m)) > 1 else 0.


def compare():
    basis, ops = blocks()
    p = rotation()
    base = np.array([initial(np.array(m)/4) for m in FILLS])
    indices = [FILLS.index(m) for m in REPS]
    reduced = dynamics(base[indices],basis,ops)
    direct = dynamics(base)
    rebuilt = np.empty_like(direct)
    for j,m in enumerate(FILLS):
        rep = tuple(sorted(m))
        d, ref = moments(m)[1], moments(rep)[1]
        phase = d/ref if len(set(m)) > 1 else 1.
        transform = phase*p[0]+p[1]+phase.conjugate()*p[2]
        rebuilt[:,j] = reduced[:,REPS.index(rep)]@transform.T
    err = float(np.max(abs(rebuilt-direct)))
    np.testing.assert_allclose(rebuilt,direct,atol=1e-8,rtol=0)
    random = np.random.default_rng(334)
    arbitrary = random.normal(size=(8,33))+1j*random.normal(size=(8,33))
    arbitrary /= np.linalg.norm(arbitrary,axis=1)[:,None]
    general_err = float(np.max(abs(dynamics(arbitrary)-dynamics(arbitrary,basis,ops))))
    assert general_err < 1e-8
    available = np.array([reserve(m) for m in FILLS])
    weight = np.sum(abs(direct@p[0].T)**2,axis=2)
    residual = float(np.max(abs(weight-available)))
    assert residual < 1e-9
    axial = abs(direct[:,:,AXIS])**2
    assert np.max(axial.sum(axis=2)-available) < 1e-10
    assert np.max(axial[:,:,1]-available/2) < 1e-10
    return dict(representatives=len(REPS), fills=len(FILLS), time_samples=len(TIMES),
                max_amplitude_error=err, arbitrary_state_error=general_err,
                max_weight_drift=residual), axial


def empty_neighbors():
    """First circulation-dependent term when exactly one side is occupied."""
    g = sp.Symbol("g")
    b = BOTTOM.tolist()
    k = H+g*V
    assert k[b,b] == sp.eye(3)-sp.ones(3)
    assert k[b,:]*k[:,b] == (1+5*g**2/4)*sp.eye(3)+5*sp.ones(3)
    # Use the rational collective vector embedding and check its action.
    q = sp.Matrix([0,1,-1,0])
    t = sp.zeros(33,3)
    for (s,i,j),n in native.outer.items():
        t[n,0],t[n,1] = q[i],q[j]
    for (s,i),n in native.inner.items():
        t[n,2] = q[i]
    M = sp.Matrix(np.rint(10*native.M).astype(int))/10
    C = sp.Matrix(np.rint(2*native.C).astype(int))/2
    X = sp.Matrix([sp.Rational(1,3),1,-sp.Rational(4,15)])
    L = M+(g-1)*C
    assert (k*t-t*L).applyfunc(sp.expand).is_zero_matrix
    assert sp.expand((L*X)[1]-1) == g/10
    a = sp.expand((L**2*X)[1]-1-5*g*g/4)
    assert sp.expand(-a-g/2-g*(371-290*g)/150) == 0
    values = {}
    for m in range(1,5):
        f = [m/4,0.,0.]
        x = np.sqrt(m/4)
        c = moments((m,0,0))[2]
        gain = imbalance(f)[1]
        coef = np.sqrt(3)*(c*R)**2*x*gain*(371-290*gain)/150
        assert coef > 0
        for hand in (1,-1):
            z = initial(f,hand)
            z1 = native.rhs(z)
            assert abs(np.vdot(z1,native.V@z).real) < 1e-13
            z2 = -1j*(native.H0+gain*native.V)@z1
            test = (z1.conj()*z2).real[BOTTOM]
            np.testing.assert_allclose(test[1]-test[2],hand*coef,atol=1e-13,rtol=0)
            h = .001
            y = solve(lambda t,y:native.rhs(y),z,h)
            contrast = abs(y[BOTTOM[1]])**2-abs(y[BOTTOM[2]])**2
            np.testing.assert_allclose(contrast/h**3,hand*coef,rtol=2e-5,atol=0)
        values[m] = coef
    return values


def gate_steps(hand):
    """Minimum fixed-sector weight followed by the earliest local rate as a tie-break."""
    count = np.zeros(3,dtype=int)
    choices = []
    for stage in range(12):
        candidates = [j for j in range(3) if count[j] < 4]
        minimum = min(count)
        tied = [j for j in candidates if count[j] == minimum]
        if len(tied) == 1:
            gate,why = tied[0],"unique minimum"
        elif len(tied) == 3:
            gate,why = 0,"external starting label"
        else:
            z = initial(count/4,hand)
            v = native.rhs(z)
            if minimum > 0:
                rate = (z.conj()*v).real[BOTTOM]*2
                why = "first derivative"
            else:
                gain = imbalance(count/4)[1]
                acc = -1j*(native.H0+gain*native.V)@v
                rate = (v.conj()*acc).real[BOTTOM]
                why = "cubic term"
            gate = max(tied,key=lambda j:rate[j])
            assert rate[gate] > 0
        count[gate] += 1
        choices.append(dict(gate=gate+1, reason=why, counts=count.tolist()))
    return choices


def schedule_check(axial):
    # Collapse cyclic and reflected copies after independently testing them.
    top = axial[:,:,-1]
    avg = simpson(top,x=TIMES,axis=0)/PERIOD
    profiles = {}
    for m in REPS:
        i = FILLS.index(m)
        profiles[m] = [reserve(m),float(avg[i]),float(top[-1,i])]
    for j,m in enumerate(FILLS):
        np.testing.assert_allclose([reserve(m),avg[j],top[-1,j]],profiles[tuple(sorted(m))],
                                   atol=1e-10,rtol=0)
    for total in range(13):
        candidates = [m for m in REPS if sum(m)==total]
        for col in (0,1):
            best = min(candidates,key=lambda m:profiles[m][col])
            assert best[-1]-best[0] <= 1

    def get_path(name):
        # First four addresses form the central tile, handled separately.
        order = walk(2,"serial",name)
        assert order[:4] == [0,1,2,3]
        m = np.zeros(3,dtype=int)
        route = []
        for addr in order[4:]:
            m[addr//4-1] += 1
            route.append(tuple(sorted(m.tolist())))
        return np.array([profiles[key] for key in route])

    scores = []
    def visit(m, running):
        if sum(m)==12:
            scores.append(running)
            return
        for i,x in enumerate(m):
            if x < 4:
                after = list(m)
                after[i] += 1
                cost = profiles[tuple(sorted(after))]
                visit(after,running+cost)
    visit([0,0,0],np.zeros(3))
    scores = np.array(scores)
    serial, turning = get_path("serial"),get_path("forward")
    assert len(scores)==34650
    nmin = np.sum(np.abs(scores-scores.min(axis=0))<1e-12,axis=0)
    nmax = np.sum(np.abs(scores-scores.max(axis=0))<1e-12,axis=0)
    assert nmin[0]==6**4 and nmax[0]==6
    np.testing.assert_allclose(turning.sum(axis=0)[:2],scores.min(axis=0)[:2],atol=1e-12)
    np.testing.assert_allclose(serial[:,0].sum(),scores[:,0].max(),atol=1e-12)
    return dict(number_of_orders=len(scores),count_min=nmin.tolist(),count_max=nmax.tolist(),
                serial=serial.tolist(), turning=turning.tolist(),
                serial_mean=serial.mean(axis=0).tolist(), turning_mean=turning.mean(axis=0).tolist(),
                ratios=(serial.sum(axis=0)/turning.sum(axis=0)).tolist(),
                columns=["invariant_weight","one_period_mean_top","end_top"],
                groups={"".join(map(str,k)):v for k,v in profiles.items()})


def draw(path,results,axial):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    navy, teal, orange, gray = "#15324B", "#00776E", "#B44929", "#52667A"
    with plt.rc_context({"font.size": 10, "text.color": navy, "axes.labelcolor":gray,
                         "xtick.color":gray, "ytick.color":gray}):
        fig,(a,b) = plt.subplots(1,2,figsize=(12.6,5.8))
        fig.subplots_adjust(top=.714,bottom=.237,left=.072,right=.965,wspace=.30)
        fig.text(.034,.899,"Three gates, four slots each. What changes with filling order?",
                 weight="bold",fontsize=18)
        fig.text(.035,.82,"Stage VII   /   Independent preparations at each count   /   125 fills reduced to 35 groups",
                 color=gray,fontsize=11)
        for ax in [a,b]:
            ax.spines[:].set_visible(False)
            ax.tick_params(length=0, pad=6)
            ax.set_axisbelow(True)
            ax.grid(axis="y",lw=.7,color="#D7E0EA")
        a.set_title("A   How much can reach the axis?",loc="left",weight="bold",pad=14)
        for mode,label,col in [("serial","Finish one gate first",orange),
                               ("turning","Rotate among gates",teal)]:
            v = np.array(results["orders"][mode])[:,0]
            a.plot(range(13),np.r_[0,v]*100,lw=2.1,marker="o",ms=5,color=col,label=label)
        a.set(xlim=(-.2,12.2),ylim=(-.11,2.75),xticks=range(13),
              xlabel="Occupied lateral slots",ylabel="Upper bound on axial occupation (%)")
        a.legend(frameon=False,ncol=2,loc="upper center",fontsize=9)
        b.set_title("B   Same nine slots, different upper signals",loc="left",weight="bold",pad=14)
        for m,color in [((1,4,4),orange),((2,3,4),teal),((3,3,3),navy)]:
            b.plot(TIMES/PERIOD,axial[:,FILLS.index(m),2]*100,lw=1.9,
                   label=" · ".join(map(str,m[::-1])),color=color)
        b.legend(frameon=False,ncol=3,loc="upper left",fontsize=9)
        b.set(ylim=(-.002,.076),xlim=(0.,1.),xlabel="Time / reference period",
              ylabel="Upper-center occupation (%)")
        fig.text(.035,.09,"A   After every third entry, a balanced fill leaves the axis dark. The bound is conserved during each free evolution.",
                 fontsize=9.6,color=gray)
        fig.text(.035,.045,"B   Each triple gives the occupied slots on the three gates. The signal at a given time also depends on phase.",
                 fontsize=9.6,color=gray)
        fig.savefig(path,dpi=180)
        plt.close(fig)


def run(figure=None):
    checks,axial = compare()
    results = dict(checks=checks,cubic_coefficients=empty_neighbors(),
                   orders=schedule_check(axial),forward=gate_steps(1),reverse=gate_steps(-1))
    if figure:
        draw(figure,results,axial)
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json",type=Path)
    parser.add_argument("--figure",type=Path)
    args = parser.parse_args()
    result = run(args.figure)
    if args.json:
        args.json.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(result["checks"])
    for name,data in result["orders"].items():
        if name not in ("serial","turning","groups"):
            print(name,data)
    for name in ("forward","reverse"):
        print(name,[step["gate"] for step in result[name]])
