"""Study 21. One fixed interface on the four registered hexagonal apertures.

The 24 coordinates distinguish two incidences at each of 12 points. They
are not the values of a single continuous scalar there. The additional
coupling to Study 19's cell is a proposed dynamical model.
"""
import csv
from itertools import permutations
from pathlib import Path
import sys

import sympy as s

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'pascal-selection'))
import selection as previous

D = range(4)
WORDS = tuple(w + (previous.missing(w),) for w in previous.INNER)
PAIRS = tuple(permutations(D, 2))
I = s.eye(24)
V = -previous.V  # TetB tips
CHI = previous.CHI
H = previous.H
LAT = s.Matrix(previous.st19.B)
TA = s.eye(36)[1:17, :]
CELL_A = s.zeros(16, 24).row_join(TA)
PORT = s.zeros(8, 24).row_join(s.Matrix(previous.st19.C))


def permutation(order):
    """Active permutation on basis elements labelled by four-position words."""
    return I[:, [WORDS.index(tuple(w[i] for i in order)) for w in WORDS]]


def swap(i, j):
    order = list(D)
    order[i], order[j] = order[j], order[i]
    return permutation(order)


def pooled(i, j):
    """One row for each ordered distinct pair of digits."""
    return s.Matrix([[int((w[i], w[j]) == p) for w in WORDS] for p in PAIRS])


def center(w):
    i, j, k, _ = w
    return (4*V[:, i] + 2*V[:, j] + V[:, k])/8


def point(w):
    i, j, k, ell = w
    # Proof 40 in physical coordinates, with the face centroid restored.
    return (-V[:, ell] + V[:, i] - V[:, k])/3


A, B, C = swap(1, 2), swap(0, 1), swap(2, 3)
U = B*A
R = pooled(0, 1)
ROW = s.Matrix(previous.st19.ROW)
M = ROW.T*ROW - s.eye(12)
DIRECT = LAT*R
LOCAL = LAT*M*R
WITNESS = CHI.col_join(s.zeros(36, 1))


def shell(u=1, d=1):
    """Negative action after relaxing positive pair susceptibilities."""
    return -u*(I+A) - d*(I+B)


def joint(u=1, g=1, link=LOCAL, d=1):
    """Hermitian generator for real couplings. The 36-site block is unchanged."""
    return shell(u, d).row_join(g*link.T).col_join((g*link).row_join(H))


def phase(swap_matrix, z):
    return ((1+z)*I + (1-z)*swap_matrix)/2


def rank(matrix):
    return matrix.to_DM().rank()


def profile(observation, generator, steps=3):
    """Exact nullities for the first k output derivatives, including order zero.

    Keep a basis for the row span at each iteration. Repeated closure under
    right multiplication gives the same row span as stacking the powers.
    """
    rows = observation
    dims = []
    for _ in range(steps):
        # Reduce complex phase products to Gaussian rationals before pivoting.
        domain = rows.T.expand().to_DM()
        if domain.domain.is_EXRAW:
            raise ValueError("Rank calculation requires canonical exact entries")
        ind = domain.rref()[1]
        rows = rows.extract(ind, range(generator.cols))
        dims.append(generator.cols - len(ind))
        rows = rows.col_join(rows*generator)
    return dims


def determinant_at(u, t, link):
    """One principal minor, using c=g z. Only t=g^2 remains."""
    block = shell(u).row_join(t*link.T).col_join(link.row_join(H))
    return int(block[1:, 1:].to_DM().det())


def formula(u, t, local=True):
    a, b, c = (8, 47, 4) if local else (2, 63, 36)
    return (4718592 * u**5 * t**5 * (a*t - 3*(u+1))
            * ((25*u**2 + b*u + c)*t + 24*u*(u+1))**3)


def certify(local):
    """Deterministic polynomial identity test on a full 13 by 13 grid.

    A coefficient of u has rank 12. A coefficient of t has rank 12.
    Each principal submatrix therefore has degree at most 12 in each
    variable. Differences at 13 distinct values on each axis suffice.
    """
    link = LOCAL if local else DIRECT
    for u in range(13):
        for t in range(13):
            actual = determinant_at(u, t, link)
            if actual != formula(u, t, local):
                raise ArithmeticError((local, u, t, actual))
    return 169


def resonance(local=True):
    """Vector in the rescaled variables (b,z) with c=g z at the extra zero."""
    z = s.zeros(36, 1)
    z[0] = -s.Rational(3, 2)
    z += (LAT - s.Matrix(previous.st19.A)/2)*s.ones(12, 1)
    return (s.Rational(3, 8 if local else 4)*s.ones(24, 1)).col_join(z)


def string(w):
    return ''.join(str(v) for v in w)


def table():
    for n, w in enumerate(WORDS):
        i, j, k, ell = w
        yield (string(w[:3]), ell, string((i, k)), *center(w), *point(w),
               string((i, j, ell)), string((k, i, j)), string((j, k, i)), CHI[n])


def report():
    with (HERE/'apertures.csv').open('w', newline='') as out:
        writer = csv.writer(out, lineterminator='\n')
        writer.writerow(('word', 'face_omits', 'port_pair', 'cx', 'cy', 'cz',
                         'px', 'py', 'pz', 'partner', 'after_U', 'after_U2', 'chi'))
        writer.writerows(table())
    print('Distinct centres, incidences, physical points',
          len(set(tuple(center(w)) for w in WORDS)), len(WORDS),
          len(set(tuple(point(w)) for w in WORDS)))
    print('Fixed sensor, U', profile(R, U))
    print('Fixed sensor, time-independent shell', profile(R, shell()))
    print('Only the containing face', profile(pooled(0, 3), shell()))
    print('Local routing eigenvalues', M.eigenvals())
    n = s.Matrix.hstack(*TA.col_join(TA*H).nullspace())
    print('Cell separation determinant, absolute',
          abs((TA*H**2*n).row_join(TA*H*LAT).det()))
    u, t = s.symbols('u t')
    for name, link in [('Local', LOCAL), ('Direct', DIRECT)]:
        print(name, 'cofactor in u and t = g^2', formula(u, t, link == LOCAL))
        g = joint(link=link)
        print('Unit couplings, stationary nullity', 60-rank(g))
        print('TetA nullities through order four', profile(CELL_A, g, 5))
        print('All port nullities through stabilization', profile(PORT, g, 6))
        print('Active port nullities through stabilization', profile(PORT[:4, :], g, 11))
    print('Cofactor identity certificates run by tests 19 and 20.')


if __name__ == '__main__':
    report()
