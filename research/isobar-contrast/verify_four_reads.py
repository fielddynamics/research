"""Four incoming fields and one receiver, plus a separate Gaussian alpha control."""
from itertools import permutations
from pathlib import Path
import argparse
import json
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"hadamard-null-cone-vortex-flywheel"/"closure-audit"/"flower-pair"))
import solve_flower_pair as port

ORDERS = list(permutations(range(4)))
SIGNS = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
WIDTH = 1.393  # fm, fixed helium Gaussian width used in the earlier transfer check
KINETIC = 20.735 / WIDTH**2  # MeV, hbar^2/(2 m_N) in MeV fm^2


def receiver(native, matrix):
    # Central cell, plus four separate neighbors on matched antipodal ports.
    faces, _ = port.port_geometry(native)
    oi = native["O"]
    inputs = 36*np.arange(1, 5)+oi[0]
    W = np.vstack([np.ones(4, dtype=int), native["S"][:4].T])
    np.testing.assert_array_equal(W.T @ W, 4*np.eye(4))
    h = np.kron(np.eye(5, dtype=int), native["H"])*54
    weights = np.rint(matrix*54).astype(int)
    np.testing.assert_allclose(weights/54, matrix)
    for i in range(4):
        block = slice(36*i+36,36*i+72)
        h[:36,block] = -(faces[i] @ weights @ faces[i+4].T).astype(int)
        h[block,:36] = h[:36,block].T
    # Exact moments after clearing the common denominator.
    y = np.eye(180, dtype=np.int64)[:, inputs]
    for k in range(1, 5):
        y = h @ y
        if k <= 2:
            np.testing.assert_array_equal(y[oi], 0)
        if k == 3:
            np.testing.assert_array_equal(y[oi], -36*54**2*W)
        if k == 4:
            np.testing.assert_array_equal(y[oi], np.diag([48, 34, 34, 34]) @ W*(54**4//9))
    # Nonzero transport means a local cell occupation need not be conserved.
    for k in range(5):
        projector = np.repeat(np.eye(5, dtype=int)[k],36)
        assert np.any(h*(projector[None,:]-projector[:,None]))
    h = h/54
    energy, modes = np.linalg.eigh(h)
    source = modes[inputs].T
    for t in np.linspace(0, 12, 121):
        gain = (modes[oi] * np.exp(-1j*energy*t)) @ source @ W.T/4
        np.testing.assert_allclose(gain, np.diag([gain[0,0]]+[gain[1,1]]*3), atol=1e-12)
    # Four identical external pulses at fixed times. Only their port order changes.
    scores = []
    for delay in (0., .25, .5, 1.):
        values = []
        for p in ORDERS:
            z = np.sum(source[:, p]*np.exp(-1j*energy[:,None]*delay*np.arange(3,-1,-1)), axis=1)/2
            norm = np.vdot(z,z).real
            work = np.vdot(z,energy*z).real
            x = modes @ (z*np.exp(-1j*energy))  # one model time after last injection
            values.append([norm, work, np.vdot(x[:36],x[:36]).real/norm,
                           sum(abs(x[oi])**2)/norm, abs(x[oi[0]])**2/norm])
        np.testing.assert_allclose(values, np.tile(values[0],(24,1)), atol=1e-12)
        scores.append(dict(delay=delay,norm=values[0][0],energy=values[0][1],
                           receiver_share=values[0][2],origin_share=values[0][3],
                           scalar_share=values[0][4],
                           permutation_spread=float(np.ptp(values,axis=0).max())))
    # Control: weaken one link, keeping the instantaneous pulse amplitudes fixed.
    # The external source can now do different work at different arrival times.
    changed = h.copy()
    changed[:36,36:72] *= .5
    changed[36:72,:36] *= .5
    vals, eigen = np.linalg.eigh(changed)
    drives = eigen[inputs].T
    broken = []
    for slot in range(4):
        records = []
        for p in ORDERS:
            if p[slot]!=0:
                continue
            z = np.sum(
                drives[:,p]*np.exp(-1j*vals[:,None]*np.arange(3,-1,-1)),axis=1)/2
            x = eigen @ (np.exp(-1j*vals)*z)
            records.append([np.vdot(z,vals*z).real, np.linalg.norm(x[:36])**2/np.linalg.norm(x)**2])
        assert len(records) == 6 and np.max(np.ptp(records,axis=0))<1e-12
        broken.append(dict(weak_port_arrival=slot+1,energy=records[0][0],receiver_share=records[0][1]))
    assert np.ptp([r["receiver_share"] for r in broken])>1e-5
    return dict(symmetric=scores,halved_one_link=broken)


def shape(factor=1., flat=1.):
    r = SIGNS.astype(float)
    r[0] *= factor
    r[:,2] *= flat
    r -= r.mean(axis=0)
    return r / np.sqrt(np.mean(np.sum(r*r,axis=1)))


def quantities(centers):
    # Per-species determinant, total exchange kinetic increment over four species.
    x = ((centers[:,None]-centers[None,:])**2).sum(axis=2)/(4*WIDTH**2)
    s = np.exp(-x)
    logdet = np.linalg.slogdet(s)[1]
    energy = -4*KINETIC*np.trace(np.linalg.solve(s,x*s))
    return logdet, energy, s


def analyze(r):
    logdet, energy, s = quantities(r)
    independent = 1/np.diag(np.linalg.inv(s))
    last_cost = np.array([energy-quantities(np.delete(r,i,axis=0))[1] for i in range(4)])
    # Independently check the dilation derivative at fixed shape.
    step = 1e-5
    def jacobian(t):
        _, _, g = quantities(r*np.exp(t/2))
        return -np.log(np.diag(np.linalg.inv(g)))
    slope = (jacobian(step)-jacobian(-step))/(2*step)
    np.testing.assert_allclose(4*KINETIC*slope, last_cost, atol=2e-7)
    histories = []
    for p in ORDERS:
        factors, increments = [], []
        previous = 0.
        for j in range(1,5):
            _, value, gram = quantities(r[list(p[:j])])
            factors.append(1/np.linalg.inv(gram)[-1,-1])
            increments.append(value-previous)
            previous = value
        np.testing.assert_allclose(np.prod(factors),np.exp(logdet),atol=1e-13)
        np.testing.assert_allclose(increments[-1],last_cost[p[-1]],atol=1e-11)
        histories.append(increments)
    totals = np.sum(histories,axis=1)
    np.testing.assert_allclose(totals,energy,atol=1e-11)
    return dict(gram_determinant=np.exp(logdet),independent_fraction=independent.tolist(),
                last_step_MeV=last_cost.tolist(),exchange_MeV=energy,
                permutation_spread_MeV=float(np.ptp(totals)),
                first_apex_MeV=histories[0],last_apex_MeV=histories[9])


def plot(results):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import PercentFormatter
    ink, teal, red, gray = "#162F42","#00776E","#B04B20","#51697B"
    plt.rcParams.update({"text.color":ink,"axes.labelcolor":ink,"xtick.color":gray,"ytick.color":gray,
                         "axes.spines.top":False,"axes.spines.right":False,"axes.edgecolor":"#BACBD4"})
    fig,(a,b) = plt.subplots(1,2,figsize=(12.4,5.7))
    fig.subplots_adjust(left=.08,right=.97,bottom=.25,top=.735,wspace=.23)
    fig.text(.045,.91,"Four overlapping helium clusters",size=21,weight="bold")
    fig.text(.046,.837,"Gaussian model of oxygen-16   /   fixed orbital width 1.393 fm   /   kinetic exchange only",size=12,color=gray)
    r = np.linspace(.1,4,250)
    for s,c,name in [(shape(),ink,"Regular tetrahedron"),(shape(1.5),teal,"Displaced apex"),(shape(1.5),red,"Each base site")]:
        ix = 1 if c==red else 0
        read = [1/np.linalg.inv(quantities(t*s)[2])[ix,ix] for t in r]
        a.plot(r,read,c=c,label=name,lw=2.4)
    a.set(xlabel="RMS distance of cluster centers from the origin (fm)",xlim=(0,4),ylim=(0,1.04))
    a.yaxis.set_major_formatter(PercentFormatter(1))
    a.axvline(2,ls="--",color=gray,lw=1)
    a.legend(frameon=False,loc="lower right",fontsize=9)
    a.set_title("Fraction of one orbital outside the other three",loc="left",weight="bold",pad=14)
    case = results["apex_displaced"]
    for key,c,name in [("first_apex_MeV",teal,"Apex included first"),("last_apex_MeV",red,"Apex included last")]:
        b.plot(np.arange(1,5),np.cumsum(case[key]),lw=2.3,marker="o",c=c,label=name)
    b.set(xticks=[1,2,3,4],xlabel="Number of clusters included",ylabel="Kinetic exchange (MeV)",ylim=(-2,44),xlim=(.9,4.25))
    b.text(4,40,f"{case['exchange_MeV']:.2f}",ha="center",weight="bold")
    b.legend(frameon=False,loc="upper left",fontsize=10)
    b.set_title("Same final shape, different partial sums",loc="left",weight="bold",pad=14)
    for ax in (a,b):
        ax.set_axisbelow(True)
        ax.grid(axis="y",color="#DFE7EA")
    fig.text(.05,.073,"Right panel uses a displaced apex and a fixed final center radius of 2 fm. The curves show subset calculations, not fusion trajectories.",color=gray,size=10.5)
    fig.savefig(HERE/"four-reads.png",dpi=170)
    fig.savefig(HERE/"four-reads.pdf")
    plt.close(fig)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", action="store_true")
    args=parser.parse_args()
    native=port.load_geometry()
    scores={name:receiver(native,w) for name,w in [("full",port.FULL),("filtered",port.FILTERED)]}
    results={name:analyze(2*s) for name,s in [("regular",shape()),("flattened",shape(flat=.7)),
                                              ("apex_displaced",shape(1.5))]}
    assert ORDERS[9][-1] == 0
    for radius in np.linspace(.3,4,41):
        q=np.exp(-2*radius**2/(3*WIDTH**2))
        _,val,s=quantities(radius*shape())
        np.testing.assert_allclose(1/np.diag(np.linalg.inv(s)),(1-q)*(1+3*q)/(1+2*q))
        np.testing.assert_allclose(val,48*KINETIC*(-np.log(q))*q*q/((1-q)*(1+3*q)))
    (HERE/"four-reads.json").write_text(json.dumps(dict(ports=scores,clusters=results),indent=2)+"\n")
    if args.plot:
        plot(results)
    print("Verified the four input channels and all 24 orderings for each case.")
