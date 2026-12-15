"""Study 17. All matrices below use integer numerators. W8 is eight times W."""
from collections import Counter
import csv
from itertools import combinations
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / 'hexagram-controls'))
import bridge as h

BITS = tuple(range(8))
NZ = BITS[1:]
EDGES = tuple(combinations(BITS, 2))
FIELD = [h.trigram(a) for a in BITS]


def mul(a, b):
    return FIELD.index(h.mul8(FIELD[a], FIELD[b]))


def inverse(a):
    return FIELD.index(h.power(FIELD[a], 6))  # includes 0 -> 0


def cross(a, b):
    # Binary cofactors. Dotting this vector with u gives det(a,b,u) mod 2.
    return sum(((((a >> i) & (b >> j)) ^ ((a >> j) & (b >> i))) & 1) << k
               for i, j, k in [(0, 1, 2), (1, 2, 0), (2, 0, 1)])


def channel(a, b):
    d = a ^ b
    if d == 0:
        raise ValueError('a channel needs distinct end points')
    return d, inverse(d) ^ cross(a, b)


LABELS = tuple(channel(*edge) for edge in EDGES)
W8 = np.array([[(-1)**(h.dot(a, d) ^ h.dot(b, c)) for c, d in h.PAIRS]
               for a, b in h.PAIRS], dtype=np.int64)
I = np.eye(64, dtype=np.int64)
J = I[:, [8*b+a for a, b in h.PAIRS]]
R = I[:, [8*b+(a ^ b) for a, b in h.PAIRS]]
S = [I[:, [8*a+b if not u or h.shared(a, b, u) else 8*b+a
           for a, b in h.PAIRS]] for u in BITS]
# Columns are flattened signed shift matrices X_d Z_k, each of length sqrt(8).
A = np.array([[(-1)**h.dot(k, b) if a ^ b == d else 0 for d, k in LABELS]
              for a, b in h.PAIRS], dtype=np.int64)
# Ordered by normal. Each difference has squared length six.
ODD = sorted(h.ARM, key=lambda i: h.NORMAL[i])
D = np.array([[int(h.index(a, b) == i) - int(h.index(a, b) == h.SWAP[i])
               for i in ODD] for a, b in h.PAIRS], dtype=np.int64)
K = D.T @ W8 @ D // 24  # twice the induced Walsh action on seven differences
INV = tuple(map(inverse, BITS))
BETA = FIELD.index(2)
SCALE = tuple(mul(x, inverse(BETA)) for x in BITS)


def translation(u):
    return tuple(x ^ u for x in BITS)


def step(u):
    return tuple(INV[x ^ u] for x in BITS)


def compose(p, q):
    return tuple(p[x] for x in q)


def route(word):
    p = BITS
    for u in word:
        p = compose(step(u), p)
    return p


def edge_action(p):
    return tuple(EDGES.index(tuple(sorted((p[a], p[b])))) for a, b in EDGES)


def search(marks):
    """BFS with each letter meaning S_u followed by the complete Walsh read."""
    words = {BITS: ()}
    queue = [BITS]
    moves = [(u, step(u)) for u in marks]
    for p in queue:
        for u, move in moves:
            q = compose(move, p)
            if q not in words:
                words[q] = words[p] + (u,)
                queue.append(q)
    return words


def block(word):
    """Exact 64-address matrix returned as numerator over 8 for these words."""
    matrix = 8*I
    for u in word:
        mat = W8 @ S[u] @ matrix
        if np.any(mat % 8):
            raise ArithmeticError('unexpected denominator')
        matrix = mat // 8
    return matrix


def schedule():
    p = BITS
    for i in range(7):
        for u in BITS:
            yield i, u, compose(translation(u), p)
        p = compose(SCALE, p)


def visits(perms):
    eye = np.eye(28, dtype=int)
    return sum(eye[:, edge_action(p)] for p in perms)


def orbit_sizes(marks):
    unseen = set(range(28))
    moves = [edge_action(step(u)) for u in marks]
    sizes = []
    while unseen:
        todo = [unseen.pop()]
        for x in todo:
            for p in moves:
                if p[x] in unseen:
                    todo.append(p[x])
                    unseen.remove(p[x])
        sizes.append(len(todo))
    return sorted(sizes)


def save():
    print('Endpoint inversion', INV, 'multiplication by beta^-1', SCALE)
    print('Twice the Walsh matrix on orientation differences in normal order')
    for row in K:
        print(' '.join(f'{x:2}' for x in row))
    for marks in [(0, 7), (0, 1, 7), (0, 1, 2), (1, 2, 4), BITS]:
        words = search(marks)
        print('marks', marks, 'group', len(words), 'edge orbits',
              orbit_sizes(marks), 'scale word', words.get(SCALE))
        if marks == BITS:
            print('BFS distances', sorted(Counter(map(len, words.values())).items()))
    print('Schedule visits', Counter(map(int, visits(p for _, _, p in schedule()).flat)))
    with (ROOT/'channels.csv').open('w', newline='') as stream:
        out = csv.writer(stream, lineterminator='\n')
        out.writerow(['id', 'endpoint_a', 'endpoint_b', 'a_bits', 'b_bits', 'shift_d', 'phase_k',
                      'walsh_target_id', 'heaven_gate_target_id', 'scale_target_id'])
        images = [edge_action(p) for p in (INV, translation(7), SCALE)]
        for i, ((a, b), (d, k)) in enumerate(zip(EDGES, LABELS)):
            out.writerow([i, h.TRIG[a], h.TRIG[b], *(f'{x:03b}' for x in (a,b,d,k)),
                          *(perm[i] for perm in images)])
    with (ROOT/'schedule.csv').open('w', newline='') as stream:
        out = csv.writer(stream, lineterminator='\n')
        out.writerow(['power', 'xor_bits', *[f'input_{i}_to' for i in range(28)]])
        for i, u, p in schedule():
            out.writerow([i, f'{u:03b}', *edge_action(p)])


if __name__ == '__main__':
    save()
