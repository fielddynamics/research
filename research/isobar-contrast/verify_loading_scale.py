"""Cross-check the XI/XIII scale against the unchanged Stage VII monodromy."""
import argparse
from collections import defaultdict
import csv
from fractions import Fraction
import hashlib
from itertools import combinations
import json
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import brentq

from verify_gate_pulses import A, E, J, T, U, cell, criteria, monodromy

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]/"proofs/isobar-error-floor"))
import verify_isobar_error_floor as ame

C = 17*0.51099895069/4  # MeV, CODATA 2022 electron mass energy
BETA = 8.756  # Paper XIII convention
CUTOFF = 1.00001  # growth multiplier, above numerical splitting of the unit pair
MAGIC = tuple(sorted({2} | ame.MAGIC_NEUTRONS))
K = np.arange(1, 257)


def binding_data():
    out = {}
    for path, digest in [
        (ame.DATA, "7e8cc35b870ff962cc802737f0683ac1c1fd042e7e6f38dccb3b020e8b04c57b"),
        (HERE/"ame2020-extra.csv", "6fd2a5ade10b958fb0ac5d9e7716b424de2463fe533d941db91f486cd27491f4")
    ]:
        assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
        with path.open(newline="") as f:
            for row in csv.DictReader(f):
                z, n = int(row["Z"]), int(row["N"])
                assert (z, n) not in out
                out[z,n] = (z*ame.MASS_EXCESS_H_KEV + n*ame.MASS_EXCESS_N_KEV
                            - Fraction(row["mass_excess_keV"]))/1000
    assert len(out) == 2548
    return out


def walk():
    mu = 1-2/(1+np.sqrt(1+4*K*K))
    np.testing.assert_allclose(K*K*(1-mu)**2, mu, atol=1e-12)
    cumulative = mu.cumsum()
    mean = cumulative/K
    w = mean/mean[63]
    signed = C*(13+8*mu-17)
    np.testing.assert_allclose((4*C+signed.cumsum()/K)/(4*C+signed[:64].mean()), w)
    d = w[127]-1
    reflected = np.minimum(w, 2-w)
    reflected[64:] = np.minimum(reflected[64:], 2-1.5*d-w[:-64])
    reflected[128:] = np.minimum(reflected[128:], 2-2.25*d-w[:-128])
    total = BETA*reflected*K
    np.testing.assert_allclose(total[:64], 64*BETA*cumulative[:64]/cumulative[63])
    assert np.all(np.diff(total)>0)
    return cumulative, total


def energy_check():
    # The initial corner triangle is an eigenvector of its internal adjacency.
    # The exact pulse continues to have zero cross-chamber overlap.
    for norm in (.01, 1., 5.77, 400.):
        for t in np.linspace(0, T, 31):
            x = np.sqrt(norm)*A @ (U @ (np.exp(-1j*E*t)*U[0]))
            np.testing.assert_allclose(cell.energy(x), -2*norm, rtol=1e-13)
            np.testing.assert_allclose(np.vdot(x, cell.V@x), 0., atol=1e-12)


def radii(load, tol=2e-11):
    # Integrate at the actual requested loads, even far beyond the original 0..8 grid.
    out = []
    for batch in np.array_split(load, int(np.ceil(len(load)/256))):
        f = monodromy(batch, tol)
        assert np.max(abs(f.transpose(0,2,1)@J@f-J)) < 2e-8
        out.extend(np.max(abs(np.linalg.eigvals(f)), axis=1))
    return np.array(out)


def scale_limit(values, bands):
    # The set of positive scaling factors placing k in a known band is a
    # union of intervals. Its membership is constant between all endpoints.
    intervals = {i: [(b['low']/values[i-1], b['high']/values[i-1]) for b in bands]
                 for i in MAGIC}
    ends = sorted(v for seg in intervals.values() for pair in seg for v in pair)
    hits = set()
    for lo, hi in zip(ends, ends[1:]):
        mid = (lo+hi)/2
        hits.add(tuple(i for i, seg in intervals.items() if any(a<mid<b for a,b in seg)))
    best = max(map(len, hits))
    return dict(maximum=best, sets=sorted(k for k in hits if len(k)==best))


def gaps(db, pred, flags):
    observed = {key: ame.neutron_gap(db, *key) for key in db
                if all(v%2==0 for v in key) and (key[0],key[1]-2) in db and (key[0],key[1]+2) in db}
    assert len(observed) == 551
    groups = defaultdict(list)
    for (z,n), v in observed.items():
        groups[z+n].append((n,v))
    pairs = []
    for a, group in groups.items():
        for (n,v), (m,u) in combinations(group, 2):
            if (n in MAGIC) != (m in MAGIC):
                pairs.append((a,n,m,v-u) if n in MAGIC else (a,m,n,u-v))
    assert len(pairs) == 146
    comparisons = {}
    for name, flag in flags.items():
        differences = [int(flag[n-1])-int(flag[m-1]) for _,n,m,_ in pairs]
        comparisons[name] = dict(magic_only=differences.count(1), neither_or_both=differences.count(0),
                                 nonmagic_only=differences.count(-1))
    errors = []
    with (HERE/"loading-gaps.csv").open("w", newline="") as f:
        out = csv.writer(f,lineterminator="\n")
        out.writerow(["Z","N","A","AME2020_gap_MeV","XIII_gap_MeV","XIII_minus_AME_MeV"])
        for (z,n), v in sorted(observed.items()):
            a = z+n
            est = 2*pred[a-1]-pred[a-3]-pred[a+1]
            errors.append(abs(est-float(v)))
            out.writerow([z,n,a, f"{float(v):.9f}",f"{est:.9f}",f"{est-float(v):.9f}"])
    def pair_summary(items):
        xs = [float(x[-1]) for x in items]
        return dict(pairs=len(xs), masses=len(set(x[0] for x in items)),
                    larger_on_magic_side=sum(x>0 for x in xs), median_MeV=float(np.median(xs)))
    return dict(gaps=len(errors), mean_absolute_error_MeV=float(np.mean(errors)),
                isobar_pairs=pair_summary(pairs), heavy=pair_summary([x for x in pairs if 65<=x[0]<=208]),
                separate_neutron_flags=comparisons), groups


def calculate():
    db = binding_data()
    energy_check()
    s, b = walk()
    zinc = float(db[30,34]/64)
    bands = json.loads((HERE/"gate-pulses.json").read_text())["bands"]
    models = dict(total_C=b/(2*C), per_particle_C=b/(2*C*K), raw_sum=s,
                  unit_sum_64=s/s[63], unit_binding_64=b/(64*BETA),
                  total_C_AME_anchor=b*zinc/(2*C*BETA), total_C_XI_limit=b*4*C/(2*C*BETA))
    multipliers = {key:radii(val) for key,val in models.items()}
    flags = {k:v>CUTOFF for k,v in multipliers.items()}
    for k, values in models.items():
        assert np.array_equal(radii(values, 2e-12)>CUTOFF, flags[k])
    with (HERE/"loading-scan.csv").open("w", newline="") as stream:
        out = csv.writer(stream,lineterminator="\n")
        out.writerow(["k","Sigma_k","XIII_total_MeV"] + [key+suffix for key in models
                                                         for suffix in ("_load","_multiplier")])
        for j, count in enumerate(K):
            out.writerow([count, f"{s[j]:.10f}", f"{b[j]:.10f}"] +
                         [f"{x:.10f}" for k in models for x in (models[k][j],multipliers[k][j])])
    checks, groups = gaps(db, b, flags)
    keys = sorted(db)
    empirical = np.array([float(db[k])/(2*C) for k in keys])
    ratios = radii(empirical)
    examples = []
    for j, (z,n) in enumerate(keys):
        if ratios[j] > CUTOFF or (z,n) in ((1,1),(2,2),(8,8),(50,82),(82,126)):
            verify = radii([empirical[j]], 2e-13)[0]
            assert abs(ratios[j]-verify) < 1e-6
            examples.append(dict(Z=z,N=n,load=empirical[j],multiplier=verify))
    # Resolve the high-load interval containing Mg-33 with the same discriminant.
    def disc(v):
        return criteria(monodromy(v, 2e-13)[0])[1]
    high_interval = [brentq(disc,57.8,58), brentq(disc,58,58.2)]
    results = dict(C_MeV=C, BETA=BETA, Zn_AME=zinc, Sigma64=s[63],
                   minimum_beta_for_4=BETA*bands[1]["low"]/models["total_C"][3],
                   flags={k:K[v].tolist() for k,v in flags.items()},
                   first_three_band_limits={"XIII_total":scale_limit(b,bands),"raw_sum":scale_limit(s,bands)},
                   gap_comparison=checks, AME_energy_diagnostic=dict(sample=len(keys),
                   high_interval=high_interval, flagged=int(sum(ratios>CUTOFF)), examples=examples))
    return results, groups, models, bands



def between_counts(energy):
    # A sensitivity check only. The walk is discrete. See the note about
    # interpolation and small or narrow growth features.
    grid = np.arange(0, energy[-1]+.1, .1)
    y = np.vstack([criteria(monodromy(batch)) for batch in np.array_split(grid, 11)])
    i, j = np.where((y[1:-1]<y[:-2]) & (y[1:-1]<y[2:]))
    loc = grid[i+1]
    for step in (.05, .01, .001, .0001):
        trial = np.concatenate([loc-step, loc, loc+step])
        test = criteria(monodromy(trial, 1e-13))
        left, mid, right = test[np.arange(len(test)),np.tile(j,3)].reshape(3,-1)
        loc += step*(left-right)/(2*(left+right-2*mid))
    f = monodromy(loc, 1e-13)
    diag = criteria(f)[np.arange(len(j)), j]
    amp = np.max(abs(np.linalg.eigvals(f)),axis=1)
    pts = [dict(load=float(x), count=float(np.interp(x,energy,K)), multiplier=float(r))
           for x,r,d in zip(loc,amp,diag) if r>CUTOFF and d<0]
    return pts


def draw(groups, models, bands):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ink, red, teal, gray = "#122F45", "#AE431D", "#00766D", "#617A8D"
    plt.rcParams.update({"text.color":ink,"axes.labelcolor":ink,"axes.edgecolor":"#BFCED4",
                         "xtick.color":"#456072","ytick.color":"#456072",
                         "axes.spines.top":False,"axes.spines.right":False})
    fig, (left, right) = plt.subplots(1, 2, figsize=(13.6,5.55),width_ratios=[1,1.25])
    fig.subplots_adjust(left=.069, right=.976, bottom=.255, top=.745, wspace=.23)
    fig.text(.041,.916,"Do the pulse instabilities pick out nuclear shells?",weight="bold",size=20)
    fig.text(.042,.828,"Trial conversion using Paper XI’s energy unit and Paper XIII’s total binding energy",color=gray,size=12.5)
    for band in bands:
        left.axhspan(band["low"],band["high"],color="#F6B890",alpha=.60)
    k = np.arange(1,6)
    left.plot(k,models["total_C"][:5],color=teal,lw=1.4,marker='o',ms=7)
    for idx in [2,4]:
        at = models["total_C"][idx-1]
        left.text(idx-.10,at+.45,f"{at:.4f}",color=teal,weight="bold",ha="right")
    left.set(xlim=(.8,5.25),ylim=(0,7.5),xticks=k,xlabel="Mass number A",ylabel="Dimensionless load")
    left.set_title("First two hits under the trial conversion",loc="left",weight="bold",pad=13)
    left.text(1.04,5.64,"Growth band",color=red,weight="bold")
    right.set_title("Different gaps at the same mass",loc="left",weight="bold",pad=13)
    for i,(a,labels) in enumerate([(132,["Sn","Te","Xe","Ba","Ce","Nd"]),(208,["Pb","Po","Rn","Ra"])]):
        rows=sorted(groups[a],reverse=True)
        xs=np.arange(len(rows))+(7 if i else 0)
        right.bar(xs,[float(v) for n,v in rows],color=[teal if n in MAGIC else "#B7CAD4" for n,v in rows],width=.75)
        est=models["total_C"]*2*C
        value=2*est[a-1]-est[a-3]-est[a+1]
        right.hlines(value,xs[0]-.48,xs[-1]+.48,color=red,lw=2.2,zorder=3)
        for x,(n,v),s in zip(xs,rows,labels):
            right.text(x,float(v)+.12,f"{float(v):.2f}",ha="center",size=9,weight="bold")
        right.text(xs.mean(),6.9,f"A = {a}",ha="center",weight="bold")
    right.set(xticks=[0,1,2,3,4,5,7,8,9,10],xticklabels="Sn Te Xe Ba Ce Nd Pb Po Rn Ra".split(),
              ylabel="Two-neutron gap (MeV)",ylim=(-.32,7.55),yticks=np.arange(0,8,2))
    right.axvline(6,color="#CBD8DF",lw=1)
    for ax in (left,right):
        ax.grid(axis="y", color="#E6ECEF",lw=.75)
        ax.set_axisbelow(True)
    fig.text(.069,.082,"Shaded bands indicate growth. The count-4 point sits only\n0.00126 load units above the lower edge of its band.",size=10.5,color=gray)
    fig.text(.524,.082,"AME2020 bars highlight neutron shells in teal. The orange line\nshows the common prediction from the mass-only walk.",size=10.5,color=gray)
    fig.savefig(HERE/"loading-scale.png",dpi=170)
    fig.savefig(HERE/"loading-scale.pdf")
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    results, groups, models, bands = calculate()
    points = between_counts(models["total_C"])
    results["interpolated_diagnostics"] = points
    (HERE/"loading-scale.json").write_text(json.dumps(results, indent=2)+"\n")
    if args.plot:
        draw(groups, models, bands)
    print("Checked energy and normalization, integer loads, local minima, AME isobars and neutron gaps.")
