#!/usr/bin/env python3
"""Score the three invariant grades on the 456 even-even gaps of Proof 28."""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
from scipy.linalg import hadamard

from verify_alpha_isobars import (SCALE, TIN, TELLURIUM, data, energies, gaps,
                                  grade_matrices, isobar_pairs, occupancy_vector_b,
                                  prefix, sample)

ROT = [0, 2, 3, 1]
MODES = ("serial", "parallel", "forward", "backward")
RULES = ("post_alpha", "flat")
SETS = ["none", "1", "2", "3", "12", "13", "23", "123"]


def rotate(a):
    return sum(s*ROT[(a//s) % 4] for s in (1, 4, 16))


def walk(depth, outer, inner, chunk=1):
    """Finish child zero, then fill children 1,2,3 in series or in turns."""
    if depth == 1:
        return list(range(4))
    size = 4**(depth-1)
    tail = walk(depth-1, outer, inner, chunk)
    mode = outer if depth == 3 else inner
    if mode == "serial":
        return [i*size+j for i in range(4) for j in tail]
    step = {"parallel": 0, "forward": 1, "backward": -1}[mode]
    order = tail.copy()
    for start in range(0, size, chunk):
        for i in (1, 2, 3):
            for j in tail[start:start+chunk]:
                for _ in range((step*(i-1)) % 3):
                    j = rotate(j)
                order.append(i*size+j)
    assert sorted(order) == list(range(4*size))
    return order


def local_grades():
    # Each parent independently selects child zero against the three others.
    c = np.array([3, -1, -1, -1])
    return np.stack([np.kron(np.eye(16//s, dtype=int),
                            np.kron(np.outer(c, c), np.ones((s, s), dtype=int)))*(16//s)
                     for s in (16, 4, 1)])


def audit(nums):
    perm = [rotate(i) for i in range(64)]
    np.testing.assert_array_equal(nums[:, :, perm], nums)
    w = hadamard(4, dtype=int)
    np.testing.assert_array_equal(np.kron(np.kron(w, w), w), hadamard(64))
    local = local_grades()
    for m in (nums, local):
        np.testing.assert_array_equal(m @ m, 192*m)
        np.testing.assert_array_equal(m.sum(axis=-1), 0)
        assert np.trace(m, axis1=1, axis2=2).tolist() == [192, 4*192, 16*192]
    np.testing.assert_array_equal(local[0], nums[0])
    assert all(not np.array_equal(a, b) for a, b in zip(local[1:], nums[1:]))
    for start in range(0, 64, 4):
        for i in range(4):
            for j in range(i+1, 4):
                b = np.zeros(64, dtype=int)
                b[[start+i, start+j]] = 1
                assert energies(nums, b)[2] == 64
    for z in range(0, 64, 2):
        for n in range(0, 64, 2):
            e = energies(nums, prefix(n)-prefix(z))[2]
            assert e == 64*((z % 4 == 2)+(n % 4 == 2))*(z != n)
    # Full co-rotation visits a singleton followed by 21 whole orbits.
    order = walk(3, "forward", "forward")
    for d in range(65):
        f = energies(nums, prefix(d)[np.argsort(order)]).sum()
        mixed = int(d > 0 and d % 3 != 1)
        assert f == 192*d-3*d*d-128*mixed


def bound(rule):
    # Integer numerator of the target matrix in units of SCALE/64**2.
    def outer(z, n):
        v = occupancy_vector_b(z, n, rule)
        c = 64*v-v.sum()
        return (z+n)*np.outer(c, c)

    def gap(z, n):
        return 2*outer(z, n)-outer(z, n-2)-outer(z, n+2)

    m = gap(*TIN)-gap(*TELLURIUM)
    units = SCALE/4096
    trace = int(np.trace(m))
    square = sum(int(i)**2 for i in m.flat)
    # Six inputs have at most five independent centered directions:
    # the post-alpha ledger repeats d=30, the flat ledger has a rectangle
    # identity b(50,80)+b(52,82)=b(50,82)+b(52,80).
    eigen = np.linalg.eigvalsh(m*units)
    assert np.count_nonzero(abs(eigen) > 1e-10) <= 5
    ceiling = units*(trace+np.sqrt(5*square))/2
    positive = float(eigen.clip(min=0).sum())
    assert positive <= ceiling < 2
    return dict(trace_numerator=trace, square_numerator=square,
                conservative_upper_MeV=ceiling, spectral_upper_MeV=positive,
                spectral_lower_MeV=float(eigen.clip(max=0).sum()))


def compute(binding, nums, rule, order):
    ledger = {k: occupancy_vector_b(*k, rule) for k in binding if not (k[0]%2 or k[1]%2)}
    raw = np.stack(list(ledger.values()))[:, np.argsort(order)]
    e = np.einsum("ni,gij,nj->ng", raw, nums, raw, optimize=True)
    h = {k: SCALE*sum(k)*v/192 for k, v in zip(ledger, e)}
    return gaps(h)


def metric_setup(g):
    keys = sorted(g, key=lambda k: (sum(k), k))
    idx = {k: i for i, k in enumerate(keys)}
    mass = np.array(list(map(sum, keys)))
    groups = [np.flatnonzero(mass == a) for a in np.unique(mass)]
    magic = np.array([n in sample.MAGIC_NEUTRONS for z, n in keys])
    mixed = [row for row in groups if magic[row].any() and not magic[row].all()]
    pairs = isobar_pairs(g)
    assert (len(keys), len(groups), sum(map(len, mixed)), len(pairs)) == (456, 95, 156, 933)
    i, j = np.array([(idx[a], idx[b]) for a, b in pairs]).T
    target = np.array([g[k] for k in keys])

    def evaluate(h):
        values = np.array([h[k] for k in keys])
        masks = np.array([[str(m) in name for m in (1, 2, 3)] for name in SETS])
        estimates = values @ masks.T
        residual = target[:, None]-estimates
        error = residual[i]-residual[j]

        def floors(grouping):
            return np.mean(np.vstack([abs(residual[r]-np.median(residual[r], axis=0))
                                      for r in grouping]), axis=0)

        columns = dict(floor=floors(groups), mixed_floor=floors(mixed),
                       pair_mae=np.mean(abs(error), axis=0),
                       pair_rmse=np.sqrt(np.mean(error**2, axis=0)),
                       contrast=estimates[idx[TIN]]-estimates[idx[TELLURIUM]])
        return {name: {k: float(v[t]) for k, v in columns.items()}
                for t, name in enumerate(SETS)}

    return evaluate


def run():
    _, binding = data()
    nums = grade_matrices()
    audit(nums)
    observed = gaps(binding)
    evaluate = metric_setup(observed)
    checks, serial = {}, {}
    for rule in RULES:
        tests = {}
        for outer in MODES:
            for inner in MODES:
                name = outer+"_"+inner
                h = compute(binding, nums, rule, walk(3, outer, inner))
                if name == "serial_serial":
                    serial[rule] = h
                tests[name] = evaluate(h)
                np.testing.assert_allclose([v[0] for v in h.values()],
                                           [v[0] for v in serial[rule].values()], atol=1e-12)
        for mode in MODES[1:]:
            h = compute(binding, nums, rule, walk(3, mode, "serial", chunk=4))
            tests["block_"+mode] = evaluate(h)
            if rule == "post_alpha":
                np.testing.assert_allclose([v[2] for v in h.values()],
                                               [v[2] for v in serial[rule].values()], atol=1e-12)
        tests["local_serial"] = evaluate(compute(binding, local_grades(), rule, range(64)))
        base = tests["serial_serial"]
        np.testing.assert_allclose(base["none"]["floor"], .513333089, atol=1e-9, rtol=0)
        np.testing.assert_allclose(base["none"]["mixed_floor"], .975096972, atol=1e-9, rtol=0)
        checks[rule] = tests
        print(rule, "floor, mixed, pair MAE, pair RMS, Sn-Te")
        for name in SETS:
            print(name, *(f"{v:.6f}" for v in base[name].values()))
        print("Smallest pair MAE", min((t[m]["pair_mae"], w, m)
              for w,t in tests.items() for m in SETS[1:]))
    for k, v in serial["post_alpha"].items():
        expected = SCALE*sum(k)*2/3*(1 if sum(k) % 4 == 2 else -1)
        assert abs(v[2]-expected) < 1e-12
    bounds = {rule: bound(rule) for rule in RULES}
    print("Bounds", bounds)
    return observed, serial, dict(units="MeV", centers=len(observed),
                                  measured_contrast=observed[TIN]-observed[TELLURIUM],
                                  bounds=bounds, scores=checks)


def figure(report, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    navy, teal, orange, gray = "#15324B", "#00766E", "#B24927", "#52677C"
    with plt.rc_context({"font.size": 10, "text.color": navy, "axes.labelcolor": gray,
                         "xtick.color": gray, "ytick.color": gray}):
        fig, (ax, bx) = plt.subplots(1, 2, figsize=(12, 5.45))
        fig.subplots_adjust(left=.105, right=.97, top=.71, bottom=.235, wspace=.35)
        fig.text(.045, .9, "What changes when each sweep is scored separately?",
                 fontsize=18, weight="bold")
        fig.text(.046, .83, "AME2020   /   456 even-even neutron gaps   /   933 same-mass comparisons",
                 color=gray, fontsize=11)
        for panel in (ax, bx):
            panel.spines[:].set_visible(False)
            panel.tick_params(length=0, pad=6)
            panel.set_axisbelow(True)
            panel.grid(axis="x", color="#DFE7ED", lw=.8)
            panel.axvline(0, color=navy, lw=1)
        ax.set_title("A   Change in mean absolute error", loc="left", pad=14, weight="bold")
        bx.set_title("B   Sn-132 minus Te-132 gap", loc="left", pad=14, weight="bold")
        keys = ["1", "2", "3", "23", "123"]
        for rule, name, color, off in [("post_alpha", "Post-alpha", teal, .16),
                                        ("flat", "Flat", orange, -.16)]:
            test = report["scores"][rule]["serial_serial"]
            shift = [(test[k]["pair_mae"]-test["none"]["pair_mae"])*1000 for k in keys]
            ax.barh(np.arange(4,-1,-1)+off, shift, .27, color=color, label=name)
        ax.scatter(0, 2.16, color=teal, zorder=4)
        ax.set(yticks=range(4,-1,-1), yticklabels=["Grade 1","Grade 2","Grade 3","2 + 3","All three"],
               xlabel="Extra error over mass alone (keV)", xlim=(-.6,29))
        ax.legend(frameon=False, loc="lower right", bbox_to_anchor=(1.01,-.40), ncol=2)
        vals = [report["bounds"][r]["spectral_upper_MeV"] for r in RULES]+[report["measured_contrast"]]
        bx.barh([2,1,0], vals, .45, color=[teal, orange, navy])
        for j,v in enumerate(vals):
            bx.text(v+.10, 2-j, f"{v:.3f}", va="center", weight="bold")
        bx.set(yticks=[2,1,0], yticklabels=["Post-alpha\nceiling","Flat\nceiling","Measured"],
               xlim=(0,7.2), xlabel="Gap difference (MeV)")
        fig.text(.532,.055,"Ceilings allow any fixed positive contrast operator",color=gray,fontsize=9)
        fig.text(.532,.023,"with eigenvalues at most one, at the original energy scale.",color=gray,fontsize=9)
        fig.savefig(path, dpi=180)
        plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path)
    parser.add_argument("--csv", type=Path)
    parser.add_argument("--figure", type=Path)
    args = parser.parse_args()
    measured, columns, results = run()
    if args.json:
        args.json.write_text(json.dumps(results, indent=2, allow_nan=False)+"\n")
    if args.csv:
        with args.csv.open("w", newline="") as out:
            writer = csv.writer(out, lineterminator="\n")
            writer.writerow(["Z", "N", "A", "measured_MeV"]+
                            [f"{r}_grade{g}_MeV" for r in RULES for g in (1,2,3)])
            for k in sorted(measured, key=lambda p: (sum(p), p)):
                writer.writerow([*k, sum(k), measured[k]]+[v for r in RULES for v in columns[r][k]])
    if args.figure:
        figure(results, args.figure)
