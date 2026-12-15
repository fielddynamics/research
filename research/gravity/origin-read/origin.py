"""Study 11. Independent construction from directed tiles and GF(4) trace signs."""
from functools import cache
from itertools import product, combinations
from pathlib import Path
import csv
import sympy as s
import numpy as np
from scipy.linalg import expm

ROOT = Path(__file__).resolve().parent
F = range(4)
WORDS = list(product(F, repeat=3))
# The three contrasts of the four binary sign rows.
S = s.Matrix([[(-1)**((i & j).bit_count()) for j in (2, 1, 3)] for i in F])
T = s.ones(4, 1).row_join(S)
PH = tuple(S[:, 0])
h = s.Rational(2, 9)
# Cell order is Origin (scalar,x,y,z), four ports of A, four ports of B.
# A port carries its three outgoing directed edges and then its base.
def port(a, i, j):
    return 4+16*a+4*i+(3 if i == j else j-int(j > i))


@cache
def isolated():
    H = s.zeros(36)

    def link(i, j, weight=-1):
        H[i, j] = H[j, i] = weight

    for a, i in product(range(2), F):
        base = port(a, i, i)
        for k in F:
            link(base, k, -T[i, k]*(-1 if a and k else 1))
        for j in F:
            if i == j:
                continue
            tile = port(a, i, j)
            for k in F:
                if k != j:
                    link(tile, port(a, i, k))
            link(tile, port(1-a, j, i))
            link(tile, port(1-a, j, j))
            link(base, port(1-a, j, j))
    return H


@cache
def bloch(p=PH, filtered=False):
    H = s.diag(isolated(), isolated())
    w = s.Matrix([1, 1, 1, 6])
    W = w*w.T/54 if filtered else s.Matrix([[0, 2, 2, 1], [2, 0, 2, 1],
                                           [2, 2, 0, 1], [1, 1, 1, 6]])/9
    for i in F:
        a, b = 4+4*i, 56+4*i
        H[a:a+4, b:b+4] = -p[i]*W
        H[b:b+4, a:a+4] = -s.conjugate(p[i])*W
    return H


def cross(v):
    x, y, z = v
    return s.Matrix([[0, -z, y], [z, 0, -x], [-y, x, 0]])


# Each (i,j) row is the oriented area vector s_i cross s_j.
AREA = s.Matrix.vstack(*(S.row(i).cross(S.row(j)) for i, j in product(F, F)))
Y = AREA.T/(4*s.sqrt(2))
O = s.eye(72)[[0, 1, 2, 3, 36, 37, 38, 39], :]
SLOTS = [(0, 1), (0, 0), (1, 1), (1, 0)]


def inject(slot, array):
    cell, a = SLOTS[slot]
    out = s.zeros(72, array.cols)
    for i, j in product(F, F):
        out[36*cell+port(a, i, j), :] = array[4*i+j, :]
    return out


LIFT = s.Matrix.hstack(*(inject(i, Y.T) for i in F))
K = s.Matrix([[1, 1, 0, 0], [1, 1, h, 0], [0, h, 1, 1], [0, 0, 1, 1]])


def path_frame(p):
    # Right-hand skew input killed by p^T. Build the four profiles of its chain.
    X = -S*cross(S.T*s.Matrix(p))*S.T
    Z = s.diag(*p)*X
    return s.Matrix.hstack(*(inject(k, A.reshape(16, 1))
                             for k, A in enumerate((-Z.T, Z, X, -X.T))))


def moments(p=PH, filtered=False, depth=4):
    H = s.SparseMatrix(bloch(p, filtered))
    out, R = [], LIFT
    for _ in range(depth+1):
        out.append(O*R)
        R = H*R
    return out


@cache
def krylov_read():
    """All-time identity by Cayley-Hamilton on the integer matrix 9H."""
    M = s.SparseMatrix(9*bloch())
    R = 4*s.sqrt(2)*LIFT[:, :3]
    rows = []
    for _ in range(72):
        rows.append(O*R)
        R = M*R
    return rows


def mul(a, b):
    # Polynomial basis 1,w modulo w^2+w+1. Addition is XOR.
    y = (a if b & 1 else 0) ^ (a << 1 if b & 2 else 0)
    return y ^ 7 if y & 4 else y


def tr(a):
    return a ^ mul(a, a)


W = s.Matrix(4, 4, lambda i, j: (-1)**tr(mul(int(i), int(j))))/2


def normalize(v):
    a = next(i for i in reversed(v) if i)
    return tuple(mul(mul(a, a), i) for i in v)


LABELS = sorted(set(normalize(v) for v in WORDS[1:]))
TRIPLES = s.zeros(64, 21)
for i, v in enumerate(WORDS[1:], 1):
    TRIPLES[i, LABELS.index(normalize(v))] = 1


def induced(f):
    return s.eye(21)[:, [LABELS.index(normalize(f(*v))) for v in LABELS]]


C = induced(lambda a, b, c: (mul(2, c), a ^ c, b ^ c))
SECOND = induced(lambda a, b, c: (b ^ c, a, c))
# Compression from the full ordered pair encoder, retaining spectator slots.
PAIR = Y*s.kronecker_product(W, W)*s.kronecker_product(T/2, s.eye(4))
FIRST = s.kronecker_product(s.eye(4), PAIR)*TRIPLES/s.sqrt(3)
OTHER = FIRST*SECOND


def read(p=PH):
    # Fourth moment at the second Origin, polar components only.
    M = -h*cross(S.T*s.Matrix(p).conjugate())/s.sqrt(2)
    return s.kronecker_product(s.eye(4), M)*FIRST


def scan(r, shifts):
    base = r.col_join(r*SECOND)
    return s.Matrix.vstack(*(base*C**k for k in shifts))


def design():
    # Clear common scale and remove zero/duplicate rows before enumeration.
    rows = (read()*s.sqrt(3)*18).applyfunc(s.simplify)
    full = rows.col_join(rows*SECOND)
    return full[sorted(set(full.T.rref()[1])), :]


def scan_table():
    D = design()
    translated = [D*C**k for k in range(21)]
    for i, j in combinations(range(1, 21), 2):
        M = s.Matrix.vstack(translated[0], translated[i], translated[j])
        yield i, j, M.to_DM().rank()


def powers(m):
    A = np.array(bloch(), float)
    V = np.array(LIFT[:, :3], float)
    proj = np.array(O, float)
    X = proj@expm(-1j*m*np.pi*A)@V
    E, U = np.linalg.eigh(A)
    Z = (proj@U)@((np.exp(-1j*m*np.pi*E))[:, None]*(U.T@V))
    return np.linalg.norm(X-Z), np.vdot(X[:, 1], X[:, 1]).real*2/3


if __name__ == '__main__':
    from collections import Counter
    table = list(scan_table())
    print('Triple ranks with first shift fixed at zero', sorted(Counter(r for _, _, r in table).items()))
    print('Equally spaced triples', [(i, j, r) for i, j, r in table if j == 2*i])
    with (ROOT/'shifts.csv').open('w', newline='') as f:
        out = csv.writer(f, lineterminator='\n')
        out.writerow(['second_shift', 'third_shift', 'rank'])
        out.writerows(table)
    print('m, difference of numerical amplitudes, power per unit encoded norm')
    for m in (1, 3, 9, 333):
        print(m, *powers(m))
