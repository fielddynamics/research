"""Proof 35 research. Exact routes on Walsh frequency labels, Python >= 3.10."""
from collections import Counter
from itertools import product
import csv
from pathlib import Path

# 0, 1, w, w^2 with w^2 = 1 + w. Addition is XOR.
MUL = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))
V = tuple(product(range(4), repeat=3))
E1, E2, E3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)


def scale(k, v):
    return tuple(MUL[k][i] for i in v)


def square(v):
    return tuple(MUL[i][i] for i in v)


def dot(v, x):
    return MUL[v[0]][x[0]] ^ MUL[v[1]][x[1]] ^ MUL[v[2]][x[2]]


def act(A, v, reverse=False):
    x = square(v) if reverse else v
    return tuple(dot(row, x) for row in A)


def point(v):
    """Canonical representative with last nonzero entry equal to one."""
    k = next(i for i in reversed(v) if i)
    return scale(MUL[k][k], v)


P = (E1,) + tuple(v for v in V[1:] if v != E1 and point(v) == v)


def route(k, t=0):
    return ((t, t, k), (1, 0, 1), (0, 1, 1))


def flags():
    """All linear flag maps modulo a common nonzero scalar."""
    for a, b, c, x, y in product(range(4), repeat=5):
        if (a ^ b ^ c) and x:
            yield ((a, b, c), (x, y, x ^ y), (0, 1, 1))


def passes_flag(A):
    for a, b, c in V:
        _, v, w = act(A, (a, b, c))
        if (b == c) != (w == 0) or (a == b == c) != (v == w == 0):
            return False
    return True


def swap(A):
    return all(act(A, (b, a, c)) == (u, w, v)
               for a, b, c in (E1, E2, E3)
               for u, v, w in [act(A, (a, b, c))])


def advance(A):
    return point(act(A, E1)) == E2


def perm(A, reverse=False):
    return {v: point(act(A, v, reverse)) for v in P}


def cycles(p):
    if set(p) != set(p.values()):
        raise ValueError('expected a permutation')
    seen, out = set(), []
    for v in p:
        if v not in seen:
            orbit = []
            while v not in seen:
                seen.add(v)
                orbit.append(v)
                v = p[v]
            out.append(tuple(orbit))
    return tuple(out)


def walk(p, start, steps, gains):
    """Apply CT to a basis state. Multiply at departure, then advance."""
    v, amp = start, 1
    for _ in range(steps):
        amp *= gains[v]
        v = p[v]
    return v, amp


def middle(orbit):
    return tuple(i for i, (_, b, c) in enumerate(orbit) if b and not c)


def census():
    for reverse in (False, True):
        for A in flags():
            lengths = tuple(sorted(map(len, cycles(perm(A, reverse)))))
            yield reverse, A, swap(A), advance(A), lengths


def label(v):
    return ''.join(map(str, v))


def export(folder):
    data = list(census())
    with (folder / 'census.csv').open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(('reverse', 'row1', 'row2', 'row3', 'swap', 'advance', 'periods'))
        for rev, A, s, e, lengths in data:
            w.writerow((int(rev), *map(label, A), int(s), int(e), '+'.join(map(str, lengths))))
    print('turn      restrictions         maps  no fixed point  single cycle')
    for rev in (False, True):
        for name, cond in [('flag', lambda s, e: True), ('flag+advance', lambda s, e: e),
                           ('flag+swap', lambda s, e: s), ('flag+swap+advance', lambda s, e: s and e)]:
            counts = Counter(ls for r, _, s, e, ls in data if rev == r and cond(s, e))
            nfree = sum(n for ls, n in counts.items() if 1 not in ls)
            print(f'{"reverse" if rev else "preserve":9} {name:21} {sum(counts.values()):4} {nfree:15} {counts[21,]:13}')
    with (folder / 'orbits.csv').open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(('reverse', 'k', 'orbit', 'length', 'step', 'point', 'middle'))
        for rev, k in product((False, True), (1, 2, 3)):
            for j, orbit in enumerate(cycles(perm(route(k), rev))):
                print(f'reverse={int(rev)} k={k} orbit={j} length={len(orbit)} middle={middle(orbit)}')
                for i, v in enumerate(orbit):
                    w.writerow((int(rev), k, j, len(orbit), i, label(v), int(i in middle(orbit))))


LINE = frozenset(v for v in P if not v[2])
MASK = LINE - {E1}


def scans(p, mask=MASK, count=21):
    rows = []
    for _ in range(count):
        rows.append([int(v in mask) for v in P])
        mask = {p[v] for v in mask}
    return rows


def hidden(p, u):
    """Kernel coordinates for the reversing route. Align its short point at 0."""
    long, short = cycles(p)
    j = next(i for i, v in enumerate(short) if v in MASK)
    delta = {v: u[i % 7] for i, v in enumerate(long)}
    for i in range(7):
        delta[short[(j+i) % 7]] = -sum(u[(i+d) % 7] for d in (1, 4, 6))
    return [delta[v] for v in P]


if __name__ == '__main__':
    export(Path(__file__).resolve().parent)
