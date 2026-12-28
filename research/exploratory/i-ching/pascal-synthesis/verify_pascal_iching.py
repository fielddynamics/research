"""Exact checks for Pascal's triangle and the I Ching register (Python 3.10+).

    python verify_pascal_iching.py
    python verify_pascal_iching.py --repo /path/to/research

Optional --repo reads only two CSV files from fielddynamics/research.
Reference revision f275ed5f9491839dddbd1237b5ec752c5ec62ffd.
No download, installation or repository modification is needed.
"""
import argparse
import csv
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, prod
from pathlib import Path

D = range(4)
T = range(8)
WORDS = list(product(D, repeat=3))
INNER = [w for w in WORDS if len(set(w)) == 3]
OUTER = [w for w in WORDS if w not in INNER]
H = ((1, 1, 1, 1), (1, 1, -1, -1), (1, -1, 1, -1), (1, -1, -1, 1))
EDGES = list(combinations(T, 2))
# Study 17 results.txt, multiplication by beta inverse in the published basis
SCALE = (0, 5, 4, 1, 7, 2, 3, 6)


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def rank(rows):
    """Exact row reduction, no numerical tolerance."""
    pivots = {}
    for row in rows:
        v = list(map(Fraction, row))
        for i in range(len(v)):
            x = v[i]
            if not x:
                continue
            if i not in pivots:
                pivots[i] = [t / x for t in v]
                break
            v = [t - x * u for t, u in zip(v, pivots[i])]
    return len(pivots)


def word(a, b):
    return tuple(2 * ((a >> i) & 1) + ((b >> i) & 1) for i in (2, 1, 0))


def rotate(w):
    return tuple((0, 3, 1, 2)[x] for x in w)


def swap(w):
    return tuple((0, 2, 1, 3)[x] for x in w)


def orbit(w):
    return min(w, rotate(w), rotate(rotate(w)))


def contact(w):
    return (*w[:2], 6 - sum(w)) if w in INNER else w


def sign(p):
    return (-1) ** sum(a > b for a, b in combinations(p, 2))


def chi(w):
    return sign((*w, 6 - sum(w))) if w in INNER else 0


def mask(a, b):
    return sum(comb(i, j) % 2 for i in (a, 7-a) for j in (b, 7-b))


def register():
    totals, outer, inner = Counter(), Counter(), Counter()
    hits = Counter()
    for a, b in product(T, repeat=2):
        w = word(a, b)
        k = a.bit_count() + b.bit_count()
        totals[k] += 1
        shared = bool({a, b, a ^ b} & {0, 7})
        (outer if shared else inner)[k] += 1
        m = mask(a, b)
        hits[m] += 1
        check(m == 4 - len(set(w)), ('reflections', a, b))
        check(shared == (m >= 2) == (w in OUTER), ('support', a, b))
        check(word(b, a ^ b) == rotate(w), ('rotation', w))
        check(chi(rotate(w)) == chi(w) and chi(swap(w)) == -chi(w), ('sign', w))
        check(chi(contact(w)) == -chi(w), ('contact', w))
        wt = [x.bit_count() for x in (a, b, a ^ b)]
        profile = sorted(sum(wt) - x for x in wt)
        check((profile in [[2, 3, 3], [4, 4, 4]]) == (m == 1), ('profile', w))
    row = lambda c: [c[i] for i in range(7)]
    check(row(totals) == [comb(6, i) for i in range(7)], 'sixth row')
    check(row(inner) == [0, 0, 6, 12, 6, 0, 0], 'inner counts')
    check(hits == {1: 24, 2: 36, 3: 4}, 'multiplicity')
    shared_orbits = {orbit(w) for w in OUTER}
    pairs = {frozenset([orbit(w), orbit(swap(w))]) for w in INNER}
    check(len(shared_orbits) == 14 and len(pairs) == 4 and
          all(len(p) == 2 for p in pairs), 'orbit decomposition')
    f = {word(a, b): int(a == 0)+int(b == 0)+int(a == b) for a, b in product(T, repeat=2)}
    check(sum(x*x for x in f.values()) == 30 and all(f[w] == f[rotate(w)]
          and (w in OUTER or not f[w]) for w in WORDS), 'common direction')
    print('Row 6', row(totals), 'shared', row(outer), 'inner', row(inner))
    print('Mask hits', dict(sorted(hits.items())), 'reduced dimensions 13 + 4 + 4')


def polynomial():
    """Compare determinant expansion, Vandermonde product and multinomial layer."""
    def monomial(w):
        return tuple(sum(p for p, i in zip((4, 2, 1), w) if i == j) for j in D)
    terms = {}
    for a, b, c in product(T, repeat=3):
        if a+b+c <= 7:
            t = a, b, c, 7-a-b-c
            coef = factorial(7) // prod(map(factorial, t))
            if coef % 2:
                terms[t] = coef
    check(set(terms) == {monomial(w) for w in WORDS}, 'odd multinomial support')
    check(Counter(terms.values()) == {1: 4, 7: 12, 21: 12, 35: 12, 105: 24},
          'odd coefficients')
    check(all((terms[monomial(w)] == 105) == (w in INNER) for w in WORDS), '105')
    shells = Counter()
    # Tetrahedral sign coordinates are carried in the last three H rows.
    for w in WORDS:
        e = monomial(w)
        coords = [sum(r[d]*t for t, d in zip((4, 2, 1), w)) for r in H[1:]]
        radius64 = sum(x*x for x in coords)
        check(radius64 == 4*sum(x*x for x in e) - 49, ('radius identity', w))
        left, value = 7, 1
        for x in e:
            value *= comb(left, x)
            left -= x
        check(value == terms[e], ('Pascal product', w))
        shells[value, radius64] += 1
    check(shells == {(1, 147): 4, (7, 99): 12, (21, 67): 12, (35, 51): 12,
                     (105, 35): 24}, 'all five shells')
    print('Counts by (Pascal product, 64 times squared radius)', dict(sorted(shells.items())))
    det = {monomial(p[:3]): sign(p) for p in permutations(D)}
    poly = {(0, 0, 0, 0): 1}
    factors = [[(j, 1), (i, -1)] for i, j in combinations(D, 2)] + [[(i, 1) for i in D]]
    for factor in factors:
        new = Counter()
        for exp, c in poly.items():
            for i, s in factor:
                new[tuple(t + int(i == j) for j, t in enumerate(exp))] += c*s
        poly = {k: c for k, c in new.items() if c}
    check(poly == det == {monomial(w): chi(w) for w in INNER}, 'signed polynomial')
    print('Degree 7 odd multinomial coefficients', dict(sorted(Counter(terms.values()).items())))
    print('All 24 signed determinant coefficients agree with the Vandermonde product.')


def kernel(u, w):
    return prod(H[i][j] for i, j in zip(u, w))


def walsh(v):
    return {u: Fraction(sum(kernel(u, w)*v[w] for w in WORDS), 8) for u in WORDS}


def load(v, i=0, j=1):
    return {(a, b): sum(v[w] for w in WORDS if w[i] == a and w[j] == b)
            for a, b in permutations(D, 2)}


def uniqueness():
    leak = [[kernel(u, w) for w in INNER] for u in OUTER]
    check(rank(leak) == 20, 'leakage rank')
    for i, j in permutations(range(3), 2):
        direct = [[int((w[i], w[j]) == pair) for w in INNER]
                  for pair in permutations(D, 2)]
        check(rank(direct) == 12 and rank(leak + direct) == 23, ('stack', i, j))
        check(not any(load({w: chi(w) for w in WORDS}, i, j).values()), 'zero load')
    print('Leakage rank 20, direct rank 12, stacked rank 23 for all six ordered choices.')


def transfer():
    z = {w: chi(w) for w in WORDS}
    wz = walsh(z)
    check(walsh(wz) == z, 'Walsh inverse')
    check(all(wz[w] == (-2*chi(w) if 0 not in w else 0) for w in WORDS), 'focus')
    y_orbits = {(1, 2, 0): 1, (1, 3, 0): -1, (1, 2, 3): 1, (1, 3, 2): -1}
    y = {w: y_orbits.get(orbit(w), 0) for w in WORDS}
    check(all((wz[w]+wz[contact(w)])/2 == y[w] for w in WORDS), 'Y projection')
    check(all(wz[w]+wz[swap(w)] == 0 for w in WORDS), 'exchange cancellation')
    check(load(wz) == load(y) and sum(v*v for v in load(y).values()) == 24, 'Y load')
    print('Walsh support 6, contact average = Study 18 Y, loaded squared norm 24.')
    return load(wz)


def routes():
    images = {}
    p = tuple(T)
    for k in range(7):
        for u in T:
            g = tuple(x ^ u for x in p)
            images[k, u] = tuple(EDGES.index(tuple(sorted([g[a], g[b]]))) for a, b in EDGES)
        p = tuple(SCALE[x] for x in p)
    triples = list(combinations(T, 3))
    for t in triples:
        source = [EDGES.index(e) for e in combinations(t, 2)]
        out = {tuple(sorted({v for e in source for v in EDGES[img[e]]})) for img in images.values()}
        check(out == set(triples), ('triple regularity', t))
    for col in zip(*images.values()):
        check(Counter(col) == {k: 2 for k in range(28)}, 'edge balance')
    print('Each of 56 seed triples reaches all 56 triples once. All 784 edge counts equal 2.')
    return images


def compare(hexfile, schedule, images):
    with hexfile.open(encoding='utf-8-sig') as fp:
        rows = list(csv.DictReader(fp))
    check(len(rows) == 64 and {r['lines_bottom_up'] for r in rows} ==
          {f'{i:06b}' for i in range(64)}, 'hexagram table coverage')
    positions = {-1: set(), 1: set()}
    for row in rows:
        bits = row['lines_bottom_up']
        a, b = int(bits[:3], 2), int(bits[3:], 2)
        w = word(a, b)
        check(''.join(map(str, w)) == row['paired_digits'], ('digits', bits))
        check(int(row['shared_111']) == int(mask(a, b) >= 2), ('shared', bits))
        sector = {-1: 'M', 1: '2M', 0: 'shared' if a or b else 'zero'}[chi(w)]
        check(row['sector'] == sector, ('sector', bits))
        if chi(w):
            positions[chi(w)].add(int(row['field_position']))
    check(positions == {-1: {1, 4, 14, 16}, 1: {2, 7, 8, 11}}, 'field positions')
    with schedule.open(encoding='utf-8-sig') as fp:
        rows = list(csv.DictReader(fp))
    actual = {(int(r['power']), int(r['xor_bits'], 2)):
              tuple(int(r[f'input_{i}_to']) for i in range(28)) for r in rows}
    check(len(rows) == 56 and actual == images, 'schedule entries')
    print('Repository comparison passed for all 64 sectors and all 56 x 28 route entries.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, help='root of fielddynamics/research')
    args = parser.parse_args()
    register()
    polynomial()
    uniqueness()
    transfer()
    images = routes()
    if args.repo:
        base = args.repo / 'research' / 'gravity'
        compare(base/'hexagram-controls'/'hexagrams.csv', base/'trigram-routes'/'schedule.csv', images)
    else:
        print('CSV comparison omitted. Supply --repo to check a local checkout.')
    print('PASS')


if __name__ == '__main__':
    main()
