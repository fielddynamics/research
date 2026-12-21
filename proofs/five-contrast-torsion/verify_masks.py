"""Exhaust all binary A4-invariant 24-slot masks using rational arithmetic."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product

X = tuple(product(range(4), repeat=3))
rotations = [p for p in permutations(range(4))
             if sum(i > j for i, j in combinations(p, 2)) % 2 == 0]
orbits = {frozenset(tuple(p[i] for i in address) for p in rotations)
          for address in X}


def scores(marked):
    """Project directly by averaging each prefix. Return squared norms and response."""
    def level(depth):
        sums = {}
        for x in X:
            prefix = x[:depth]
            sums[prefix] = sums.get(prefix, 0) + int(x in marked)
        return [Q(sums[x[:depth]], 4**(3-depth)) for x in X]

    levels = [level(j) for j in range(4)]
    detail = [[v-u for u, v in zip(lo, hi)] for lo, hi in zip(levels, levels[1:])]
    norms = tuple(sum(v*v for v in d) for d in detail)
    centred = [v-u for u, v in zip(levels[0], levels[3])]
    norm = sum(t*t for t in centred)
    # Compute the affine intercept and slope by pairing vectors, independently
    # of the grade-norm argument. Also apply the reversal directly.
    def read(s):
        out = [v + (s-1)*d for v, d in zip(centred, detail[1])]
        return sum(v*w for v, w in zip(centred, out)) / norm
    return norms, read(0), read(1)-read(0), read(-1)


def verify():
    count = 0

    def check(name, ok):
        nonlocal count
        if not ok:
            raise AssertionError(name)
        count += 1
        print("PASS", name)

    check("proper rotations and simultaneous orbit sizes",
          len(rotations) == 12 and sorted(map(len, orbits)) == [4]+[12]*5)
    masks = [frozenset().union(*subset) for k in range(len(orbits)+1)
             for subset in combinations(orbits, k) if sum(map(len, subset)) == 24]
    check("all possible invariant supports", len(set(masks)) == len(masks) == 10)
    readings = [scores(mask) for mask in masks]
    check("all ten squared grade norms", all(r[0] == (0, 3, 12) for r in readings))
    check("all ten affine readings", all(r[1:3] == (Q(4,5), Q(1,5)) for r in readings))
    check("all ten reversals", all(r[-1] == Q(3,5) for r in readings))
    first = {x for x in X if x[0] == x[1] != x[2]}
    last = {x for x in X if x[0] == x[2] != x[1]}
    check("original location mask included", first | last in masks)
    check("values confined to centre-first slots", scores(first)[-1] == Q(-5,13))
    check("values confined to centre-last slots", scores(last)[-1] == Q(11,13))
    # Keeping 24 entries and the chosen third-turn alone need not suffice.
    check("24 slots with only a marked-axis symmetry",
          scores({x for x in X if x[0] != 0 and x[1] in (0,x[0])})[-1] != Q(3,5))
    print(f"{count}/{count} supplementary checks passed.")


if __name__ == "__main__":
    verify()
