"""Ground energy bounds and a conditional overlap test for the five-cell receiver."""
import argparse
import csv
from fractions import Fraction
from itertools import permutations
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh

from verify_four_reads import WIDTH, port, quantities, shape

HERE = Path(__file__).resolve().parent
C_XI = 17*0.51099895069/4
COMMON = HERE.parents[1]/"proofs/isobar-error-floor/data/ame2020-common-a208.csv"


def reference():
    """AME2020 neutral atom mass convention. Positive Q means additional binding."""
    excess = {}
    for source in (HERE/"ame2020-extra.csv", COMMON):
        with source.open(newline="") as stream:
            for row in csv.DictReader(stream):
                z, n = int(row["Z"]), int(row["N"])
                if n == z and z in (2, 4, 6, 8):
                    assert z//2 not in excess
                    excess[z//2] = Fraction(row["mass_excess_keV"])
    alpha = (2*(Fraction("7288.971064")+Fraction("8071.31806"))-excess[1])/1000
    return float(alpha), {n:float((n*excess[1]-excess[n])/1000) for n in range(1,5)}


def native_matrices():
    native = port.load_geometry()
    F, _ = port.port_geometry(native)
    h = native["H"].astype(float)
    bonds = {name:[F[i] @ w @ F[i+4].T for i in range(4)]
               for name, w in (("full",port.FULL),("filtered",port.FILTERED))}


    # All label permutations act on the same native graph, including its polar Origin.
    for p in permutations(range(4)):
        rot = native["A"][list(p)].T @ native["A"] // 4
        perm = [native["lookup"][k,frozenset(tuple(rot @ v) for v in points)]
                for k, points in native["tiles"]]
        u = np.zeros_like(h, dtype=int)
        u[perm, np.arange(33)] = 1
        u[33:,33:] = rot
        np.testing.assert_array_equal(u @ h @ u.T, h)
        for links in bonds.values():
            for i in range(4):
                np.testing.assert_array_equal(u @ links[i] @ u.T, links[p[i]])
    return h, bonds


def star(h, links):
    n, d = len(links), len(h)
    a = np.kron(np.eye(n+1),h)
    a[:d, d:] = -np.hstack(links)
    a[d:, :d] = a[:d, d:].T
    return a


def ground(a):
    return float(eigh(a, subset_by_index=[0,0], eigvals_only=True, check_finite=False)[0])


def gram_graph(h, links, s):
    """Receiver tensor span of the spatial packets and one frozen packet per leaf."""
    n, d = len(links),len(h)
    vals, u = np.linalg.eigh(s)
    assert vals[0] > -1e-12
    phi = np.sqrt(np.maximum(vals, 0.))[:, None]*u.T
    between = np.hstack([np.kron(phi[:,i,None],k) for i,k in enumerate(links)])
    free = np.kron(np.eye(n), h)
    return np.block([[free, -between], [-between.T, free]])


def check_elimination(h, links, s):
    # Evaluate the exact receiver Schur complement independently of the eigensolver.
    a = gram_graph(h, links, s)
    d = len(h)
    val, vec = eigh(a, subset_by_index=[0,0])
    z = float(val[0])
    assert z < ground(h)
    r = np.linalg.inv(h - z*np.eye(d))
    j = np.block([[s[i,l]*(k.T @ r @ b) for l,b in enumerate(links)]
                  for i,k in enumerate(links)])
    equation = np.kron(np.eye(len(links)), h-z*np.eye(d))-j
    err = np.linalg.norm(equation @ vec[len(links)*d:,0])
    assert err < 1e-10
    assert abs(ground(equation)) < 1e-10
    return z


def configurations():
    return {"regular":shape(), "flattened":shape(flat=.7), "apex_displaced":shape(1.5)}


def audit(h, links, alpha, q, rng):
    lam = [ground(h)]+[ground(star(h, links[:n])) for n in range(1,5)]
    assert all(left>right for left,right in zip(lam,lam[1:]))
    scale = alpha/abs(lam[1])  # trial: one normalized alpha with its isolated receiver
    drop = {n:n*(lam[1]-lam[n]) for n in range(2,5)}
    for n in range(1,5):
        np.testing.assert_allclose(check_elimination(h,links[:n],np.eye(n)),lam[1],atol=2e-11,rtol=0)
        np.testing.assert_allclose(check_elimination(h,links[:n],np.ones((n,n))),lam[n],atol=2e-11,rtol=0)
    # Ratio-only carbon normalization, distinct from the helium-only conversion.
    calibrated = {n:q[3]*drop[n]/drop[3] for n in drop}
    # Bare-cell convention for comparison: never add both energy differences.
    bare = {n:n*(lam[0]-lam[n])*alpha/abs(lam[0]) for n in drop}
    weights = {}
    for label, pos in configurations().items():
        _, kinetic, s = quantities(2*pos)
        val = check_elimination(h, links, s)
        permutations_checked = [ground(gram_graph(h, links, s[np.ix_(p,p)]))
                                for p in permutations(range(4))]
        np.testing.assert_allclose(permutations_checked, val, rtol=0, atol=1e-11)
        weights[label] = dict(kinetic_exchange_MeV=float(kinetic), eigenvalue=val,
                              lowering_model_units=4*(lam[1]-val),
                              lowering_MeV=4*(lam[1]-val)*scale)
    for _ in range(100):
        # Includes overlap matrices with negative off-diagonal elements.
        x = rng.normal(size=(4,4))
        x /= np.linalg.norm(x,axis=0)
        val = ground(gram_graph(h,links,x.T@x))
        assert lam[4]-1e-11 <= val <= lam[1]+1e-11
    # Compare random configurations to the regular tetrahedron at the same RMS radius.
    for _ in range(100):
        pos = rng.normal(size=(4,3))
        pos -= pos.mean(axis=0)
        radius = rng.uniform(.25,4)
        pos *= radius/np.sqrt(np.mean(np.sum(pos**2,axis=1)))
        s = np.exp(-np.sum((pos[:,None]-pos[None,:])**2,axis=2)/(4*WIDTH**2))
        regular = quantities(radius*shape())[2]
        avg = (s.sum()-4)/12
        sym = (1-avg)*np.eye(4)+avg
        vals = [lam[4]]+[ground(gram_graph(h,links,x)) for x in (s,sym,regular)]+[lam[1]]
        assert min(np.diff(vals)) >= -1e-11
    # Native ground-mode projection of each leaf at the four-link eigenvalue.
    probe = eigh(h,subset_by_index=[0,0])[1][:,0]
    b = np.column_stack([link@probe for link in links])
    j = b.T@np.linalg.solve(h-lam[4]*np.eye(len(h)),b)
    diag, off = float(j[0,0]), float(j[0,1])
    np.testing.assert_allclose(j,(diag-off)*np.eye(4)+off,atol=1e-13,rtol=0)
    assert off>0
    return dict(eigenvalues=lam, trial_MeV_per_unit=scale, max_lowering_model_units=drop,
                max_lowering_MeV={n:drop[n]*scale for n in drop},
                max_lowering_XI_MeV={n:drop[n]*C_XI for n in drop},
                bare_cell_MeV=bare, carbon_transfer_MeV=calibrated,
                required_scale_for_oxygen_MeV=q[4]/drop[4],
                projected_kernel=dict(diagonal=diag, off_diagonal=off,
                                      common=diag+3*off, contrast=diag-off),
                shape_control_at_2fm=weights)


def calculate():
    alpha,q = reference()
    h, bonds = native_matrices()
    rng = np.random.default_rng(416)
    result = {"alpha_binding_MeV":alpha, "observed_extra_binding_MeV":q}
    for name,links in bonds.items():
        result[name] = audit(h,links,alpha,q,rng)
    return result



def draw(result):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ink, teal, red, gray = "#132F45", "#04786E", "#AF461F", "#496278"
    plt.rcParams.update({"text.color":ink, "axes.labelcolor":ink, "xtick.color":gray,
                         "ytick.color":gray, "axes.edgecolor":"#BDCCD3",
                         "axes.spines.right":False, "axes.spines.top":False})
    fig,(a,b) = plt.subplots(1,2,figsize=(13.4,5.95))
    fig.subplots_adjust(left=.07,right=.969,bottom=.236,top=.744,wspace=.27)
    fig.text(.044,.91,"Can one shared field supply oxygen’s extra binding?",size=20,weight="bold")
    fig.text(.045,.83,"Stage IX cell with full Flower ports   /   trial scale set by helium-4 binding alone",
             color=gray,size=12.5)
    r = result["full"]
    for offset,vals,color,label in [(-.18,result["observed_extra_binding_MeV"],ink,"AME2020"),
                                    (.18,r["max_lowering_MeV"],teal,"Model upper bound")]:
        xs = np.arange(3)+offset
        ys = [vals[i] for i in (2,3,4)]
        a.bar(xs,ys,width=.34,color=color,label=label)
        for x,y in zip(xs,ys):
            a.text(x,y+(.32 if y>=0 else -.8),f"{y:.2f}",ha="center",color=color,weight="bold")
    a.axhline(0,color=ink,lw=.8)
    a.set(xticks=[0,1,2],xticklabels=["Be-8","C-12","O-16"],ylabel="Extra binding relative to separated alphas (MeV)",
          ylim=(-1.3,16), yticks=np.arange(0,16,3))
    a.set_title("Binding relative to separated alphas",loc="left",weight="bold",pad=12)
    a.legend(frameon=False,loc="upper left")
    h, bonds = native_matrices()
    radius = np.linspace(0,4,61)
    def delta(pos):
        s = np.exp(-np.sum((pos[:,None]-pos[None,:])**2,axis=2)/(4*WIDTH**2))
        return 4*r["trial_MeV_per_unit"]*(r["eigenvalues"][1]-ground(gram_graph(h,bonds["full"],s)))
    b.axhline(r["max_lowering_MeV"][4],ls=":",color=gray,lw=1.2)
    b.axvline(2,ls="--",color="#9DAEB9",lw=1.1)
    for points, color, label, style in [(shape(1.5),red,"Displaced apex","-"),(shape(),teal,"Regular tetrahedron","--")]:
        ys = [delta(x*points) for x in radius]
        b.plot(radius,ys,color=color,label=label,ls=style,lw=2.4)
        b.plot(2.,ys[30],'o',color=color,ms=5)
    b.set(xlabel="RMS radius of cluster centers (fm)",ylabel="Model energy lowering (MeV)",
          xlim=(0,4),ylim=(-.04,1.83))
    b.set_title("Effect of changing the arrangement",loc="left",weight="bold",pad=12)
    b.legend(frameon=False,loc="upper right",bbox_to_anchor=(1,.9))
    for ax in a,b:
        ax.set_axisbelow(True)
        ax.grid(axis="y",color="#e4ebee")
    fig.text(.047,.067,"Negative binding means breakup is energetically allowed. The Gaussian overlap model omits nuclear forces and the kinetic cost of compression.",
             color=gray,size=10.5)
    fig.savefig(HERE/"receiver-energy.png",dpi=170)
    fig.savefig(HERE/"receiver-energy.pdf")
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    result = calculate()
    (HERE/"receiver-energy.json").write_text(json.dumps(result,indent=2)+"\n")
    if args.plot:
        draw(result)
    print("Verified receiver reduction, symmetry, endpoints and shape comparisons for both kernels.")
