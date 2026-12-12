#!/usr/bin/env python3
"""Verify isobar error floors using exact rational arithmetic in MeV."""

import csv
import hashlib
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import sqrt
from pathlib import Path
from statistics import mean, median


DATA = Path(__file__).resolve().parent / "data" / "ame2020-common-a208.csv"
MASS_EXCESS_H_KEV = Fraction("7288.971064")
MASS_EXCESS_N_KEV = Fraction("8071.31806")
MAGIC_NEUTRONS = {8, 20, 28, 50, 82, 126}


def midpoint(group):
    return (min(group) + max(group)) / 2


def check_results(check, label, groups, counts, published, per_nucleon=None):
    size = sum(map(len, groups.values()))
    check(f"{label} sample shape", (size, len(groups), sum(len(g) > 1 for g in groups.values())) == counts)

    absolute = {}
    squared = 0
    for a, group in groups.items():
        center = median(group)
        average = mean(group)
        absolute[a] = sum(abs(y - center) for y in group)
        squared += sum((y - average) ** 2 for y in group)

    def opposite_order_statistic_spread(group):
        values = sorted(group)
        return sum(values[-j - 1] - values[j] for j in range(len(values) // 2))

    check(
        f"{label} median attains the L1 bound",
        all(absolute[a] == opposite_order_statistic_spread(group) for a, group in groups.items()),
    )
    pairwise_squared = sum(
        sum((x - y) ** 2 for x, y in combinations(group, 2)) / len(group)
        for group in groups.values() if len(group) > 1
    )
    check(f"{label} within-isobar sum of squares", squared == pairwise_squared)

    radius, limiting_a = max(((max(g) - min(g)) / 2, a) for a, g in groups.items())
    centers = {a: midpoint(g) for a, g in groups.items()}
    check(
        f"{label} midpoint attains the minimax bound",
        max(abs(y - centers[a]) for a, g in groups.items() for y in g) == radius,
    )
    mae = sum(absolute.values()) / size
    rms = sqrt(squared / size)
    rendered = (f"{float(mae):.9f}", f"{rms:.9f}", f"{float(radius):.9f}", limiting_a)
    check(f"{label} reported MAE, RMS and minimax", rendered == published)
    print(f"     floors in MeV  MAE {rendered[0]}  RMS {rendered[1]}  minimax {rendered[2]} at A={limiting_a}")

    if per_nucleon is not None:
        result = 1000 * sum(absolute[a] / a for a in groups) / size
        check(f"{label} reported MAE in keV/nucleon", f"{float(result):.9f}" == per_nucleon)
        print(f"     MAE in keV/nucleon  {float(result):.9f}")


def neutron_gap(binding, z, n):
    return 2 * binding[z, n] - binding[z, n - 2] - binding[z, n + 2]


def main():
    passed = 0

    def check(label, condition):
        nonlocal passed
        if not condition:
            raise SystemExit(f"FAIL {label}")
        passed += 1
        print(f"PASS {label}")

    check(
        "bundled AME2020 sample SHA-256",
        hashlib.sha256(DATA.read_bytes()).hexdigest()
        == "7e8cc35b870ff962cc802737f0683ac1c1fd042e7e6f38dccb3b020e8b04c57b",
    )
    binding, mass_excess = {}, {}
    broad, selected = defaultdict(list), defaultdict(list)
    with DATA.open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source):
            z, n = int(row["Z"]), int(row["N"])
            mass_excess[z, n] = Fraction(row["mass_excess_keV"])
            y = (z * MASS_EXCESS_H_KEV + n * MASS_EXCESS_N_KEV - mass_excess[z, n]) / 1000
            binding[z, n] = y
            broad[z + n].append(y)
            if row["paper_xiii"] == "1":
                selected[z + n].append(y)
    check("distinct nuclides and cutoff", len(binding) == 2081 and max(broad) == 208)

    check_results(
        check, "common masses", broad, (2081, 193, 192),
        ("9.640003578", "12.432680053", "33.008782480", 172),
        per_nucleon="104.511058373",
    )
    check_results(
        check, "Paper XIII overlap", selected, (75, 73, 2),
        ("0.056324066", "0.247291357", "1.233056498", 98),
        per_nucleon="0.921589565",
    )

    gaps = defaultdict(dict)
    for z, n in binding:
        if z % 2 == 0 and n % 2 == 0 and (z, n - 2) in binding and (z, n + 2) in binding:
            gaps[z + n][z, n] = neutron_gap(binding, z, n)
    mass_gaps = {
        a: {key: -neutron_gap(mass_excess, *key) / 1000 for key in group}
        for a, group in gaps.items()
    }
    check("atomic mass references cancel from every neutron gap", gaps == mass_gaps)

    all_gaps = {a: list(group.values()) for a, group in gaps.items()}
    mixed_gaps = {
        a: list(group.values()) for a, group in gaps.items()
        if {n in MAGIC_NEUTRONS for _, n in group} == {False, True}
    }
    check_results(
        check, "even-even gaps", all_gaps, (456, 95, 94),
        ("0.513333089", "1.145543815", "5.234446840", 20),
    )
    check_results(
        check, "magic and nonmagic gaps", mixed_gaps, (156, 33, 33),
        ("0.975096972", "1.636972000", "4.072356530", 40),
    )

    for label, groups in (("all gaps", all_gaps), ("mixed gaps", mixed_gaps)):
        for center in (mean, median, midpoint):
            # Fill unused centers with zero curvature and integrate each parity.
            curve = {a: Fraction(0) for a in range(min(groups) - 2, min(groups) + 2)}
            for a in range(min(groups), max(groups) + 1):
                target = center(groups[a]) if a in groups else 0
                curve[a + 2] = 2 * curve[a] - curve[a - 2] - target
            check(
                f"{label} {center.__name__} curvature is attainable by a mass-only law",
                all(2 * curve[a] - curve[a - 2] - curve[a + 2] == center(g) for a, g in groups.items()),
            )

    sn, te, xe = (gaps[132][z, 132 - z] for z in (50, 52, 54))
    check(
        "Sn-132, Te-132 and Xe-132 neutron gaps",
        (sn, te, xe) == tuple(map(Fraction, ("6.527132", "0.489682", "0.55164059"))),
    )
    check(
        "Sn-132 and Te-132 contrast and sharp half-spread",
        sn - te == Fraction("6.037450") and (sn - te) / 2 == Fraction("3.018725"),
    )
    print(f"{passed}/{passed} checks passed")


if __name__ == "__main__":
    main()
