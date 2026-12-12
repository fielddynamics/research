#!/usr/bin/env python3
"""Compare the sequential four-child landmarks with the gated shell inventory."""

import argparse
import json
from itertools import product
from pathlib import Path
from statistics import median

import sympy as sp

from verify_alpha_isobars import data, gaps, isobar_pairs


def f(k, s):
    return 1+s*k+k*k


def shell_pairs(n, k=4):
    return n*(n+1)*(n+2)//6 - (n*(n-1)//2 if n >= k else 0)


def increment(n, k=4):
    if n < k:
        return f(n, 1)-1
    if n == k:
        return f(k, 1)-f(k, -1)
    return f(n, -1)+1


def verify_identities():
    n = sp.symbols("n", integer=True, positive=True)
    raw = n*(n+1)*(n+2)/3
    gated = raw-n*(n-1)
    assert sp.expand(gated-n*(n*n+5)/3) == 0
    assert sp.expand(raw-raw.subs(n, n-1)-f(n, 1)+1) == 0
    assert sp.expand(gated-raw.subs(n, n-1)-f(n, 1)+f(n, -1)) == 0
    assert sp.expand(gated-gated.subs(n, n-1)-f(n, -1)-1) == 0
    for k in range(2, 11):
        for i in range(1, 33):
            assert increment(i, k) == 2*(shell_pairs(i, k)-shell_pairs(i-1, k))
    assert [2*shell_pairs(i) for i in range(1, 10)] == [2, 8, 20, 28, 50, 82, 126, 184, 258]
    print("Gated shell differences passed symbolically and for 288 (k,n) choices.")


def landmarks(count):
    # The original HTML scores the number of NONEMPTY children at each node.
    # Every partially filled level has at most one parent with an odd count.
    return tuple(total-(((count+width-1)//width) % 2)
                 for total, width in ((1, 16), (4, 4), (16, 1)))


def enumerate_tree(count):
    occupied = set(list(product(range(4), repeat=3))[:(count-1) % 64+1])
    result = []
    for depth in range(3):
        children = {addr[:depth+1] for addr in occupied}
        result.append(sum(sum(parent+(c,) in children for c in range(4)) in (0, 2, 4)
                          for parent in product(range(4), repeat=depth)))
    return tuple(result)


def joint(z, n):
    return tuple(x+y for x, y in zip(landmarks(z), landmarks(n)))


def check_walk(reference):
    for count in range(1, 257):
        assert landmarks(count) == enumerate_tree(count) == landmarks(count+32)
    if reference:
        rows = json.loads(reference.read_text())
        assert len(rows) == 256
        for i, row in enumerate(rows, 1):
            assert tuple(row) == landmarks(i)
        print("All 256 records match the original HTML walk.")
    assert landmarks(28) == (1, 3, 16) and landmarks(32) == (1, 4, 16)
    assert joint(50, 82) == joint(82, 114) == (2, 6, 32)
    assert joint(52, 80) == joint(84, 112) == (1, 7, 32)
    print("Sequential landmark counts and their 32-step repetition passed.")


def pair_inventory(z, n):
    """Exact number of possible even-even pairs above the shared inventory."""
    assert z % 2 == n % 2 == 0
    m = min(z, n)//2
    d = (n-z)//2
    return m+max(-d, 0), m+max(d, 0)


def check_ame():
    full, _ = data()
    gap = gaps(full)
    boundaries = {shell_pairs(i) for i in range(1, 9)}
    even = [key for key in full if not any(v % 2 for v in key)]
    for z, n in even:
        p, q = pair_inventory(z, n)
        assert (2*p, 2*q) == (z, n)
    print(f"Reconstructed both species for all {len(even)} even-even entries.")
    double, neutron, differences = [], [], {}
    for a in range(128, 209, 4):
        first, second = [((a-d)//2, (a+d)//2) for d in (32, 28)]
        for key in (first, second):
            assert key in full
            p, q = pair_inventory(*key)
            if p in boundaries and q in boundaries:
                double.append(key)
            if q in boundaries:
                neutron.append(key)
        if first in gap and second in gap:
            differences[a] = gap[first]-gap[second]
    assert double == [(50, 82)]
    assert neutron == [(50, 82), (54, 82)]
    print("Double closures among 42 entries:", double, "neutron closures:", neutron)
    print(f"{len(differences)} pairs have both measured gaps.")
    for a in sorted(differences, key=lambda m: -abs(differences[m])):
        print(f"A={a}, gap(32)-gap(28)={differences[a]:+.9f} MeV")
    assert sorted(differences, key=lambda m: -abs(differences[m]))[:2] == [132, 136]
    mixed = []
    pairs = isobar_pairs(gap)
    for left, right in pairs:
        if left[1]//2 not in boundaries:
            left, right = right, left
        if left[1]//2 in boundaries and right[1]//2 not in boundaries:
            mixed.append((left, right, gap[left]-gap[right]))
    assert len(pairs) == 1048 and len({sum(x) for x, _, _ in mixed}) == 42
    for subset, expected in [(mixed, (137, 146)),
                             ([r for r in mixed if abs(r[0][0]-r[1][0]) == 2], (60, 65))]:
        diff = [value for _, _, value in subset]
        wins = sum(v > 0 for v in diff)
        assert (wins, len(diff)) == expected
        print(f"Closed neutron side larger in {wins}/{len(diff)} pairs, median {median(diff):+.7f} MeV.")
    for count in sorted(boundaries):
        diff = [value for key, _, value in mixed if key[1] == 2*count]
        if diff:
            print(f"N={2*count}: {sum(v > 0 for v in diff)}/{len(diff)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html-counts", type=Path, help="Optional 256 rows from computeClosure.")
    verify_identities()
    check_walk(parser.parse_args().html_counts)
    check_ame()
