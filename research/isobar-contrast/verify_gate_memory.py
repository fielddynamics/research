#!/usr/bin/env python3
"""Rank all lateral pulse orders using the axial response with chamber history."""
import argparse
import json
from pathlib import Path

import numpy as np

from verify_axial_read import AXIS, BOTTOM, PHASE, STEP, W, Z, native, solve
from verify_chamber_reduction import rotation

Q = rotation()[0].real
b = Q[:,BOTTOM[0]]
E, U = np.linalg.eigh(native.H-W*np.eye(33))
TESTS = ["113322113322","123123123123","132132132132","111122223333"]


def routes(prefix=(), left=(4,4,4)):
    if not any(left):
        yield prefix
    for j in range(3):
        if left[j]:
            remaining = list(left)
            remaining[j] -= 1
            yield from routes(prefix+(j,),tuple(remaining))


def label(row):
    return "".join(str(int(j)+1) for j in row)


def rank(orders, factor):
    delays = np.arange(12)*factor*STEP
    memory = (U.T@b)**2@np.exp(-1j*np.outer(E,delays))
    p = PHASE[orders]
    changes = np.full(orders.shape,1./3)
    for j in range(1,12):
        changes[:,j] += 2*(p[:,j].conj()*(p[:,:j]@memory[j:0:-1])).real
    histories = np.cumsum(changes,axis=1)
    assert histories.min() > -1e-11
    means = histories.mean(axis=1)
    first = np.flatnonzero(orders[:,0]==0)
    best = first[np.argmin(means[first])]
    ties = np.flatnonzero(means<means[best]+1e-11)
    assert abs(means[best]-means.min())<1e-11
    if factor:
        assert len(ties)==3
        assert {tuple(orders[j]) for j in ties}=={tuple((orders[best]+i)%3) for i in range(3)}
    else:
        assert len(ties)==1296
    chosen = first
    for n in range(1,12):
        chosen = chosen[histories[chosen,n] < histories[chosen,n].min()+1e-11]
    # At exact ties use the first available label in ascending order.
    greedy = chosen[0]
    sample = {}
    for seq in set(TESTS+[label(orders[best]),label(orders[greedy])]):
        target = np.array(list(map(int,seq)))-1
        j, = np.flatnonzero((orders==target).all(axis=1))
        sample[seq] = dict(mean=means[j],history=histories[j].tolist())
    return dict(first_label_fixed=1, minimum=means[best], tied_orders=len(ties),
                first_minimizer=label(orders[best]),greedy=label(orders[greedy]),
                kernel_real=memory.real.tolist(), kernel_imag=memory.imag.tolist(),
                examples=dict(sorted(sample.items())))


def observed_scores(orders, sites):
    """Mean occupation over each delay and sampled just before the next pulse."""
    paths = PHASE[orders]
    modes = (U.T@b)[:,None]*np.exp(-1j*np.outer(E,np.arange(12)*STEP))
    delta = (E[:,None]-E[None,:])*STEP
    select = U[sites].T@U[sites]
    scores = {}
    for name, weights in [("continuous", np.sinc(delta/(2*np.pi))*np.exp(.5j*delta)),
                          ("sampled", np.exp(1j*delta))]:
        gram = modes.conj().T@(select*weights)@modes
        score = np.zeros(len(paths))
        for j in range(1,13):
            p = paths[:,:j]
            score += ((p.conj()@gram[j-1::-1,j-1::-1])*p).sum(axis=1).real/12
        wins = np.flatnonzero(score<score.min()+1e-11)
        values = {seq:score[(orders==np.array(list(map(int,seq)))-1).all(axis=1)].item()
                  for seq in TESTS}
        scores[name] = dict(minimum=score.min(), winners=[label(orders[i]) for i in wins],
                            examples=values)
        assert len(wins)==3 and TESTS[0] in scores[name]["winners"]
    return scores


def nonlinear(seq, factor, eps, hand=1):
    """Independent full nonlinear integration with small nonzero pulses."""
    z = Z.copy() if hand==1 else Z.conj()
    weights = []
    for i,s in enumerate(seq):
        k = int(s)-1
        z[BOTTOM[k]] += eps*PHASE[k]**hand
        z /= np.linalg.norm(z)
        weights.append(float(np.linalg.norm(Q@z)**2/eps**2))
        if i < 11 and factor:
            z = solve(lambda t,y:native.rhs(y)+1j*W*y,z,factor*STEP)
    return np.array(weights)


def run():
    orders = np.array(list(routes()))
    assert orders.shape==(34650,12)
    np.testing.assert_allclose(Q@Z,0,atol=1e-14)
    np.testing.assert_allclose(Q[:,BOTTOM],np.tile(b[:,None],(1,3)),atol=1e-15)
    results = {str(f):rank(orders,f) for f in [0.,.5,.95,1.,1.05]}
    detail = results["1.0"]
    assert detail["first_minimizer"]==TESTS[0]
    actual = {}
    for seq in TESTS:
        ref = np.array(detail["examples"][seq]["history"])
        positive = nonlinear(seq,1.,1e-5)
        negative = nonlinear(seq,1.,-1e-5)
        np.testing.assert_allclose((positive+negative)/2,ref,rtol=2e-6,atol=1e-7)
        actual[seq] = dict(positive=positive.mean(),negative=negative.mean(),
                           mean_at_0_01=nonlinear(seq,1.,.01).mean())
    for f in [.95,1.05]:
        winner = results[str(f)]["first_minimizer"]
        value = nonlinear(winner,f,1e-5).mean()
        np.testing.assert_allclose(value,results[str(f)]["minimum"],atol=1e-4)
    reverse = TESTS[0].translate(str.maketrans("23","32"))
    np.testing.assert_allclose(nonlinear(reverse,1.,1e-5,-1).mean(),
                               actual[TESTS[0]]["positive"],atol=1e-7)
    return dict(orders=len(orders),step=STEP,delays=results,nonlinear=actual,
                upper=observed_scores(orders,AXIS[-1:]), axis=observed_scores(orders,AXIS))


def draw(result, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch
    navy,teal,orange,gray = "#142F4C","#047770","#BF562C","#53677C"
    with plt.rc_context({"font.size":10,"text.color":navy,"axes.labelcolor":gray,
                         "xtick.color":gray,"ytick.color":gray}):
        fig,(a,bx) = plt.subplots(1,2,figsize=(13,5.85),gridspec_kw={"width_ratios":[1.23,1]})
        fig.subplots_adjust(left=.04,right=.97,bottom=.235,top=.715,wspace=.26)
        fig.text(.037,.90,"Filling the same twelve slots in different orders",fontsize=19,weight="bold")
        fig.text(.038,.823,"Stage VII   /   34,650 pulse orders   /   Equal weak pulses spaced by one third of the reference period",
                 fontsize=11,color=gray)
        a.set_title("A   One pulse per step, four per gate",loc="left",weight="bold",pad=15)
        a.axis("off")
        a.set_xlim(-.15,13.85)
        a.set_ylim(-.12,4.12)
        details = result["delays"]["1.0"]["examples"]
        chosen = [TESTS[0],TESTS[1],TESTS[3],TESTS[2]]
        colors = [navy,teal,orange]
        for row,seq in enumerate(chosen):
            y=3.31-row
            for j,k in enumerate(seq):
                a.add_patch(FancyBboxPatch((j,y),.85,.56,boxstyle="round,pad=0.01,rounding_size=.09",
                                           facecolor=colors[int(k)-1],edgecolor="none"))
                a.text(j+.425,y+.28,k,ha="center",va="center",color="white",weight="bold")
            a.text(12.28,y+.28,f"{details[seq]['mean']:.3f}",va="center",weight="bold")
        a.text(0,-.09,"Gate labels in time order",color=gray)
        a.text(12.24,-.09,"Mean",color=gray)
        bx.set_title("B   Axial weight after each pulse",loc="left",weight="bold",pad=15)
        bx.spines[:].set_visible(False)
        bx.tick_params(length=0,pad=5)
        bx.grid(axis="y",lw=.65,color="#DFE7ED")
        bx.set_axisbelow(True)
        for seq,col,style,title in zip(chosen[:3],[navy,teal,orange],["-","--",":"],
                                       ["Pairs","Single turns","Full gates"]):
            bx.plot(range(1,13),details[seq]["history"],ls=style,marker="o",color=col,
                    markersize=4.5,lw=2,label=title)
        bx.set(xlim=(.75,12.25),xticks=range(1,13),xlabel="Pulse number",
               ylabel="Weight / squared pulse amplitude")
        bx.legend(frameon=False,ncol=3,loc="upper left",fontsize=9)
        bx.set_ylim(0,bx.get_ylim()[1]*1.25)
        fig.text(.038,.091,"A   The first row minimizes the mean weight that can reach the axis at this timing. Cyclic relabelings give the same score.",
                 color=gray,fontsize=9.7)
        fig.text(.038,.044,"B   The chamber evolves between pulses. The plot compares the first three rows. A 5% longer delay changes the winning order.",
                 color=gray,fontsize=9.7)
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
    for delay, record in report["delays"].items():
        print(delay,record["first_minimizer"],record["minimum"],record["greedy"])
    print(report["nonlinear"])
