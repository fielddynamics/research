#!/usr/bin/env python3
"""Fixed-scale isobar differences on the full AME2020 and Proof 28 samples."""

import argparse
import csv
import hashlib
import json
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from pathlib import Path

import numpy as np

from verify_contrast import (SCALE, TELLURIUM, TIN, binding_data, floor, gaps,
                             projector, sample)


HERE = Path(__file__).resolve().parent
ADDRESS = np.arange(64)
BASE_SHA = "7e8cc35b870ff962cc802737f0683ac1c1fd042e7e6f38dccb3b020e8b04c57b"
EXTRA_SHA = "6fd2a5ade10b958fb0ac5d9e7716b424de2463fe533d941db91f486cd27491f4"


def data():
    extra = HERE / "ame2020-extra.csv"
    assert hashlib.sha256(sample.DATA.read_bytes()).hexdigest() == BASE_SHA
    assert hashlib.sha256(extra.read_bytes()).hexdigest() == EXTRA_SHA
    common = binding_data()
    full = common.copy()
    with extra.open(newline="") as stream:
        for row in csv.DictReader(stream):
            z, n = int(row["Z"]), int(row["N"])
            assert (z, n) not in full and z+n > 1
            m = Fraction(row["mass_excess_keV"])
            full[z, n] = float((z*sample.MASS_EXCESS_H_KEV+n*sample.MASS_EXCESS_N_KEV-m)/1000)
    assert len(full) == 2548 and len(gaps(full)) == 551
    return full, common


def prefix(size):
    if not 0 <= size <= 64:
        raise ValueError("single ledger capacity exceeded")
    return (ADDRESS < size).astype(int)


def occupancy_vector_b(Z, N, rule="post_alpha"):
    """Neutrons positive. An odd residual n,p pair occupies two distinct slots."""
    if min(Z, N) < 0:
        raise ValueError("negative nucleon count")
    if rule == "flat":
        return prefix(N % 64)-prefix(Z % 64)
    cores = min(Z, N)//2
    z, n = Z-2*cores, N-2*cores
    d, paired = abs(n-z), min(z, n)
    assert paired in (0, 1) and 4*cores+d+2*paired == Z+N
    sign = 1 if n >= z else -1
    if rule == "shared":
        return prefix(n)-prefix(z)
    if rule not in ("post_alpha", "reversed_pair", "excess"):
        raise ValueError(rule)
    ledger = sign*prefix(d)
    if rule != "excess" and paired:
        if d+2 > 64:
            raise ValueError("residual pair exceeds single ledger")
        order = 1 if rule == "post_alpha" else -1
        ledger[d:d+2] = [sign*order, -sign*order]
    return ledger


def grade_matrices():
    projection, c, _ = projector()

    def average(size):
        return np.kron(np.eye(64//size), np.ones((size, size))/size)

    matrices = [projection @ (average(s)-average(4*s)) for s in (16, 4, 1)]
    assert [np.linalg.matrix_rank(m) for m in matrices] == [1, 4, 16]
    # Clear the denominator and check every matrix identity with integers.
    nums = np.rint(192*np.stack(matrices)).astype(int)
    np.testing.assert_allclose(nums, 192*np.stack(matrices), atol=1e-12)
    np.testing.assert_array_equal(nums.sum(axis=0), np.rint(192*projection))
    np.testing.assert_array_equal(nums[0], np.outer(c, c))
    for j, left in enumerate(nums):
        for k, right in enumerate(nums):
            np.testing.assert_array_equal(left @ right, 192*left if j == k else 0)
    for size, first_zero in [(4, 2), (16, 1), (64, 0)]:
        for start in range(0, 64, size):
            block = prefix(start+size)-prefix(start)
            np.testing.assert_array_equal(nums[first_zero:] @ block, 0)
    return nums


def energies(nums, b):
    return (nums @ b) @ b  # integer numerators over 192


def isobar_pairs(values):
    groups = defaultdict(list)
    for key in sorted(values):
        groups[sum(key)].append(key)
    return [pair for group in groups.values() for pair in combinations(group, 2)]


def scores(observed, model, pairs):
    target = np.array([observed[j]-observed[i] for i, j in pairs])
    estimate = np.array([model[j]-model[i] for i, j in pairs])
    errors = estimate-target
    return dict(count=len(pairs), mae=float(np.abs(errors).mean()),
                rmse=float(np.sqrt(np.mean(errors**2))),
                rms_signal_ratio=float(np.linalg.norm(estimate)/np.linalg.norm(target)))


def benchmark(values, inventory):
    gap = gaps(values)
    pairs, gap_pairs = isobar_pairs(values), isobar_pairs(gap)
    adjacent = [(i, j) for i, j in pairs if j[0]-i[0] == 1]
    even = [(i, j) for i, j in pairs if not any(v % 2 for v in (*i, *j)) and j[0]-i[0] == 2]
    out = {}
    for name, field in inventory.items():
        model = {k: field[k] for k in values}
        gap_model = gaps(model)
        out[name] = {
            "binding": scores(values, model, pairs),
            "adjacent": scores(values, model, adjacent),
            "even_step_two": scores(values, model, even),
            "gap": scores(gap, gap_model, gap_pairs),
            "floor": floor({k: values[k]-model[k] for k in values}),
            "gap_floor": floor({k: gap[k]-gap_model[k] for k in gap}),
            "te_minus_sn": model[TELLURIUM]-model[TIN],
            "sn_minus_te_gap": gap_model[TIN]-gap_model[TELLURIUM],
        }
    return out


def inventory_for(full, nums):
    inventory = {"zero": dict.fromkeys(full, 0.)}
    fractions = {}
    for rule in ("flat", "post_alpha", "reversed_pair", "shared", "excess"):
        weights = {}
        for z, n in full:
            ledger = occupancy_vector_b(z, n, rule)
            if rule != "flat":
                assert ledger.sum() == n-z
            if rule == "post_alpha":
                assert abs(ledger).sum() == z+n-4*(min(z, n)//2)
                if min(z, n) % 2 == 0:
                    np.testing.assert_array_equal(ledger, occupancy_vector_b(z, n, "excess"))
                if z == n and z % 2 == 0:
                    assert not ledger.any()
            weights[z, n] = energies(nums, ledger)
        totals = np.sum(list(weights.values()), axis=0)
        fractions[rule] = (totals/totals.sum()).tolist()

        def correction(grades):
            return {k: SCALE*sum(k)*sum(int(v[j]) for j in grades)/192 for k, v in weights.items()}

        inventory[rule] = correction((0, 1, 2))
        if rule in ("flat", "post_alpha"):
            inventory[rule+"_fine"] = correction((1, 2))
            inventory[rule+"_grade1"] = correction((0,))
            inventory[rule+"_raw1"] = {k: 192*v for k, v in inventory[rule+"_grade1"].items()}
    for k in ((2, 2), (6, 6), (8, 8), (10, 10), (20, 20)):
        assert inventory["post_alpha"][k] == inventory["flat"][k] == 0.
    return inventory, fractions


def liquid_drop(z, n, sqrt_pair=False):
    # Same-A comparisons cancel all terms that depend only on A.
    a = z+n
    asym = 21+13/4-1
    charge = .0304*asym
    pairing = 12*(1-z%2-n%2)/(np.sqrt(a) if sqrt_pair else 1.)
    return -charge*z*(z-1)/a**(1/3)-asym*(n-z)**2/a+pairing


def controls(full, inventory, nums):
    # For any common ordering, each additional bit affects at most one mixed orbit.
    # Check the analytic extremum on the sequential order and shuffled ledgers.
    assert list(energies(nums, prefix(28))) == [1296, 192, 0]
    assert list(energies(nums, prefix(32))) == [1024, 0, 0]
    for size in (4, 16, 28, 32, 64):
        print("prefix", size, [str(Fraction(int(v), 192)) for v in energies(nums, prefix(size))])
    for size in range(65):
        b = prefix(size)
        assert energies(nums, b).sum() <= 192*size - 3*size**2
    upper = 29*16  # 192*(29/12)
    assert int(energies(nums, prefix(28)).sum()-energies(nums, prefix(32)).sum()) == upper
    rng = np.random.default_rng(132)
    for _ in range(1024):
        order = rng.permutation(64)
        diff = energies(nums, prefix(28)[order]).sum()-energies(nums, prefix(32)[order]).sum()
        assert -35*16 <= diff <= upper
    np.testing.assert_allclose(inventory["flat"][TELLURIUM]-inventory["flat"][TIN],
                               .150332552, rtol=0, atol=1e-9)
    # Fixed residual counts 32 and 28 with even-even parents.
    repeats = {}
    for z, n in sorted(full):
        other = (z+2, n-2)
        if z % 2 or n-z != 32 or other not in full:
            continue
        a = z+n
        estimate = inventory["post_alpha"][other]-inventory["post_alpha"][z, n]
        np.testing.assert_allclose(estimate/a, SCALE*29/12, atol=1e-15, rtol=0)
        bw = liquid_drop(*other)-liquid_drop(z, n)
        np.testing.assert_allclose(bw, 23.25*(240/a-.0304*(2*a-62)/a**(1/3)), atol=1e-12)
        repeats[a] = dict(Z=z, target=full[other]-full[z, n], predicted=estimate, bw=bw)
    assert len(repeats) == 21
    assert all(row["bw"]*row["target"] > 0 for row in repeats.values())
    # A four-mass step on either rail adds exactly (2p, 2n).
    def alpha_curvature(a, excess):
        z, n = (a-excess)//2, (a+excess)//2
        separation = full[z, n]-full[z-2, n-2]-full[2, 2]
        following = full[z+2, n+2]-full[z, n]-full[2, 2]
        return (separation-following)/2

    for a in range(132, 208, 4):
        row = repeats[a]
        for k in ("target", "predicted", "bw"):
            row[k+"_local"] = row[k]-(repeats[a-4][k]+repeats[a+4][k])/2
        assert abs(row["predicted_local"]) < 1e-14
        np.testing.assert_allclose(row["target_local"], alpha_curvature(a, 28)-alpha_curvature(a, 32),
                                   rtol=0, atol=1e-11)
    assert max(range(132, 208, 4), key=lambda a: abs(repeats[a]["target_local"])) == 132
    assert repeats[132]["target"] > 0 > repeats[164]["target"]
    return repeats


def figure(path, repeats):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    mass = np.array(sorted(repeats))
    def series(name):
        return np.array([repeats[a].get(name, np.nan) for a in mass])

    ink, blue, red, gray = "#152d44", "#007d78", "#be4d2a", "#496276"
    with plt.rc_context({"font.size": 10, "text.color": ink, "axes.labelcolor": gray,
                         "xtick.color": gray, "ytick.color": gray}):
        fig, (top, bottom) = plt.subplots(2, 1, sharex=True, figsize=(10, 6.7),
                                         gridspec_kw={"height_ratios": [2, 1]})
        fig.subplots_adjust(left=.10, right=.97, top=.80, bottom=.14, hspace=.28)
        fig.text(.055, .932, "The same neutron excess gives different binding contrasts",
                 fontsize=17, weight="bold")
        fig.text(.056, .88, "21 even-even isobar pairs    /    Binding at N − Z = 28 minus binding at N − Z = 32",
                 fontsize=11, color=gray)
        for ax in (top, bottom):
            ax.spines[:].set_visible(False)
            ax.tick_params(length=0, pad=5)
            ax.grid(axis="y", color="#e3eaee")
            ax.set_axisbelow(True)
            ax.set_xlim(126, 210)
            ax.axvspan(130.6, 133.4, color="#f9e9e2", zorder=0)
        top.plot(mass, series("target"), "o", ms=5.0, color=ink, label="AME2020", zorder=3)
        top.plot(mass, series("bw"), lw=2, color=blue, label="GFD liquid drop")
        top.plot(mass, series("predicted"), color=red, lw=2, label="Post-alpha Walsh")
        top.set_ylabel("Binding difference (MeV)")
        top.set_yticks([-16, -8, 0, 8, 16])
        top.legend(loc="upper right", frameon=False)
        top.annotate("Te-132 minus Sn-132", xy=(132, 7.077), xytext=(136, -5.3),
                     arrowprops={"arrowstyle": "-", "color": gray}, fontsize=9.5)
        bottom.bar(mass, series("target_local"), width=2.15, color=ink)
        bottom.plot(mass, series("predicted_local"), color=red, lw=1.75)
        bottom.set_ylabel("Local offset (MeV)")
        bottom.set_xticks([128, 132, 144, 156, 168, 180, 192, 204, 208])
        bottom.set_xlabel("Mass number A")
        bottom.text(135, -4.9, "−5.422 MeV", weight="bold")
        bottom.text(208, -4.9, "Post-alpha prediction = 0 at every interior mass", ha="right", color=red)
        fig.text(.055, .035, "Local offset subtracts the mean of the contrasts at A − 4 and A + 4. Each step adds two protons and two neutrons.", fontsize=9, color=gray)
        fig.savefig(path, dpi=190)
        plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path)
    parser.add_argument("--figure", type=Path)
    args = parser.parse_args()
    full, common = data()
    nums = grade_matrices()
    inventory, fractions = inventory_for(full, nums)
    repeats = controls(full, inventory, nums)
    print("Grade fractions", fractions)
    print("Repeated 32 vs 28: mass, AME, contrast, liquid drop")
    for a, row in repeats.items():
        print(a, *(round(float(row[k]), 5) for k in ("target", "predicted", "bw")))
    for label, root in (("bw", False), ("bw_sqrt", True)):
        bw = {key: liquid_drop(*key, sqrt_pair=root) for key in full}
        inventory[label] = bw
        inventory[label+"_post_alpha"] = {key: bw[key]+inventory["post_alpha"][key] for key in full}
    outputs = dict(grade_fractions=fractions, repeated_excess=repeats)
    for label, values in (("full", full), ("common", common)):
        result = benchmark(values, inventory)
        outputs[label] = result
        print(label, "binding MAE, RMS, adjacent MAE, even-step MAE, gap MAE, Te-Sn, gap Sn-Te")
        for name, r in result.items():
            print(f"{name:20}", " ".join(f"{v:11.6f}" for v in (
                r["binding"]["mae"], r["binding"]["rmse"], r["adjacent"]["mae"],
                r["even_step_two"]["mae"], r["gap"]["mae"], r["te_minus_sn"], r["sn_minus_te_gap"])))
    assert abs(outputs["common"]["flat"]["floor"]-9.604019237) < 1e-9
    assert outputs["full"]["zero"]["binding"]["count"] == 12262
    assert outputs["full"]["zero"]["gap"]["count"] == 1048
    assert abs(outputs["full"]["post_alpha"]["binding"]["mae"]-13.997136898) < 1e-9
    if args.json:
        args.json.write_text(json.dumps(outputs, indent=2, allow_nan=False)+"\n")
    if args.figure:
        figure(args.figure, repeats)


if __name__ == "__main__":
    main()
