"""Study 20. Exact inner-shell, dual-frame and native-cell calculations.

Use columns in Study 18's inner-word order. W8 represents eight times the
orthogonal Walsh read. All load and Gram matrices use per-word amplitudes.
"""
import csv
from itertools import combinations, permutations, product
from math import factorial, prod
from pathlib import Path
import sys

import sympy as s

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / 'tetb-transfer'), str(HERE.parent / 'native-transfer')]
import transfer as st18
import native as st19

D = range(4)
WORDS = st18.WORDS
INNER = st18.INNER
OUTER = tuple(w for w in WORDS if w not in INNER)
E = s.Matrix(st18.E)
W8 = s.Matrix(st18.W)
LEAK = (W8 * E).extract([WORDS.index(w) for w in OUTER], range(24)) / 8
L = s.Matrix(st18.L)
CONTACT = E.T * s.Matrix(st18.B) * E
PARITY = E.T * s.Matrix(st18.P) * E
H = s.Matrix(st19.H)
PA = s.diag(*[int(1 <= i <= 16) for i in range(36)])
SLOTS = ((0, 1), (1, 2), (2, 0))
V = s.Matrix(st18.cell.A).T   # columns are the four upright tips
F = s.Matrix.vstack(s.ones(1, 4), V)
I = s.eye(24)


def eps(p):
    return (-1)**sum(a > b for a, b in combinations(p, 2))


def missing(w):
    return 6 - sum(w)


def word_sign(w):
    return eps((*w, missing(w))) if len(set(w)) == 3 else 0


CHI = s.Matrix([word_sign(w) for w in INNER])
ETA = s.Matrix([(-1 if w[0] == 0 else 1)*word_sign(w) for w in INNER])
# Basis for the alternating 3-tensors in slot order, not a torsion decomposition.
ALT = s.Matrix([[int(missing(w) == a)*word_sign(w) for a in D] for w in INNER])
A = ALT * ALT.T / 6


def pascal(w):
    """Unnormalised degree-seven multinomial coefficient and radius scale."""
    e = [sum(t for t, i in zip((4, 2, 1), w) if i == a) for a in D]
    p = sum((V[:, a]*e[a] for a in D), s.zeros(3, 1))
    return factorial(7) // prod(factorial(t) for t in e), p.dot(p)


def volume(frame=V):
    return s.Matrix([frame[:, list(w)].det() for w in WORDS])


def third_response():
    """Third derivative of the eliminated static density at p=(1,0,0), a0=1."""
    p = s.symbols('p0:3', real=True)
    r = s.sqrt(sum(x*x for x in p))
    f = r**2/2 - r + s.log(1+r)
    return s.Matrix([s.diff(f, p[i], p[j], p[k]).subs(dict(zip(p, (1, 0, 0))))
                     for i, j, k in product(range(3), repeat=3)])


def trilinear_map(frame=V):
    return s.kronecker_product(frame.T, frame.T, frame.T)


def bridge_energy():
    """Dimensionless bridge energy before elimination. Add a linear source separately."""
    p = s.Matrix(s.symbols('p0:3', real=True))
    q = s.Matrix(s.symbols('q0:3', real=True))
    r = s.sqrt(q.dot(q))
    return p, q, p.dot(p)/2 - p.dot(q) - r - s.log(1-r)


def bridge_basis():
    """Pull back the registered T^0_{0j} = -q_j in units c=1 by Study 18."""
    cols = [st18.BASIS.index((0, 0, j)) for j in (1, 2, 3)]
    return -s.Matrix(st18.M).T[:, cols]/s.sqrt(2)


def loader(i, j):
    return s.Matrix(st18.load(i, j))*E


def curvature(i, j):
    """Gram matrix of the initial velocity on A for a B-only start."""
    z = PA * H * loader(i, j)
    return z.T*z


def total(mats):
    return sum(mats, s.zeros(24))


def spectrum(m):
    return dict(sorted(m.eigenvals().items(), key=lambda kv: float(kv[0])))


def relabel(p):
    """Active action on inner amplitudes by relabelling the four symbols."""
    return I[:, [INNER.index(tuple(p[x] for x in w)) for w in INNER]]


def witness_rows():
    eta, wchi, weta = E*ETA, W8*E*CHI/8, W8*E*ETA/8
    for k, w in enumerate(WORDS):
        value, r2 = pascal(w)
        yield (''.join(map(str, w)), value, r2, word_sign(w),
               eta[k], wchi[k], weta[k])


def report():
    with (HERE / 'words.csv').open('w', newline='') as out:
        writer = csv.writer(out, lineterminator='\n')
        writer.writerow(['word', 'multinomial', '64r2', 'chi', 'eta', 'W_chi', 'W_eta'])
        writer.writerows(witness_rows())
    print('Inner words', len(INNER), 'shared words', len(OUTER))
    print('Walsh leakage rank', LEAK.to_DM().rank(), 'with direct load', LEAK.col_join(L*E).to_DM().rank())
    print('Full trilinear map rank', trilinear_map().to_DM().rank(),
          'on repeated rows', trilinear_map().extract([WORDS.index(w) for w in OUTER],range(27)).to_DM().rank())
    print('Volume relative to chi', (E.T*volume())[0])
    print('Frame parity compressed to alternating space', ALT.T*PARITY*ALT/6)
    print('Smallest definite-parity leakage fraction', (3-s.sqrt(3))/8)
    q = bridge_basis()
    print('Response torsion Gram', q.T*q)
    print('Response load Gram', (L*E*q).T*(L*E*q))
    print('Response leakage Gram', (LEAK*q).T*(LEAK*q))
    g = E.T*trilinear_map()*third_response()
    print('Restricted third derivative: norm, direct, leakage (squared)',
          g.dot(g), (L*E*g).dot(L*E*g), (LEAK*g).dot(LEAK*g))
    print('Joint observation rank', (L*E).col_join(L*W8*E).to_DM().rank())
    for name, b in [('chi', CHI), ('eta', ETA)]:
        print(name, 'norm, load, Walsh load, leakage (squared)',
              *[u.dot(u) for u in (b, L*E*b, L*W8*E*b/8, LEAK*b)])
    print('Successive curvature nullities',
          [24-total(curvature(*p) for p in SLOTS[:n]).to_DM().rank() for n in (1, 2, 3)])
    print('Sum of three curvatures (half second derivatives)',
          spectrum(total(curvature(*p) for p in SLOTS)))
    print('Sum of three signed Hamiltonian forms',
          spectrum(total(loader(*p).T*H*loader(*p) for p in SLOTS)))


if __name__ == '__main__':
    report()
