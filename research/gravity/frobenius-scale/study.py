"""Finite field and response diagnostics. Python 3.10+ and SymPy."""
import csv
from collections import Counter
from math import gcd
from itertools import combinations

import sympy as s

# GF(4) in binary order 0, 1, omega, omega^2. Index -1 is FIELD ZERO.
def L(v):
    a, b, c = v
    return ((0, 2, 3, 1)[c], a ^ c, b ^ c)


V = [(1, 0, 0)]
for _ in range(62):
    V.append(L(V[-1]))
V.append((0, 0, 0))
INDEX = {v: i if i < 63 else -1 for i, v in enumerate(V)}
NZ = range(63)
F8 = [-1] + list(range(0, 63, 9))
F8_STAR = F8[1:]


def add(i, j):
    return INDEX[tuple(x ^ y for x, y in zip(V[i], V[j]))]


def mul(i, j):
    return -1 if -1 in (i, j) else (i + j) % 63


def power(i, n):
    return -1 if i == -1 else n*i % 63


def tr(i):
    """Absolute trace to GF(2) of a GF(8) element, returned as an integer bit."""
    return {-1: 0, 0: 1}[add(i, add(power(i, 2), power(i, 4)))]


# Self-dual basis beta, beta^2, beta^4. Choose first root of X^3+X^2+1.
beta = next(i for i in F8_STAR if add(power(i, 3), power(i, 2)) == 0)
basis = [power(beta, n) for n in (1, 2, 4)]


def bits(i):
    return sum(tr(mul(i, b)) << j for j, b in enumerate(basis))


def label(i):
    return format(bits(i), '03b')


def tau(i):
    return power(i, 8)


def J(i):
    return INDEX[tuple((0, 1, 3, 2)[a] for a in V[i])]


def norm(i):
    return power(i, 9)


def channel(i):
    d = add(i, tau(i))
    k = mul(norm(i), power(d, -3))
    return d, k


def skew(d, k):
    return s.Matrix(8, 8, lambda i, j:
                    int(F8[i] == add(d, F8[j])) * (-1)**tr(mul(k, F8[j])))


PAIRS = [(i, tau(i)) for i in NZ if i < tau(i)]
POINTS = range(21)
S = {1, 4, 14, 16}
B = s.Matrix(21, 21, lambda i, j: int((j-i) % 21 in S))
M = s.Matrix(21, 28, lambda i, j: sum(int(a % 21 == i) for a in PAIRS[j]))
N = s.Matrix(21, 28, lambda i, j: int(norm(i) == norm(PAIRS[j][0])))


def odd(v):
    return v.bit_count() % 2


def scaffold():
    """Return (element, trigram label). Even vertices are TetA, odd TetB."""
    for v in range(8):
        chamber = 'B' if odd(v) else 'A'
        d = v if odd(v) else v ^ 7
        for name in ('vertex', 'opposite_face'):
            yield f'{chamber}_{name}_{v:03b}', d
    for a, b in combinations(range(8), 2):
        if odd(a) == odd(b):
            chamber = 'B' if odd(a) else 'A'
            yield f'{chamber}_edge_{a:03b}_{b:03b}', a ^ b


GEOM = list(scaffold())
H = s.Matrix(21, 28, lambda i, j: int(bits(norm(i)) == GEOM[j][1]))
lam = s.Symbol('lambda', nonnegative=True)
lap = s.Matrix(7, 7, lambda i, j: 2*int(i == j) - int((i-j) % 7 in (1, 6)))
Q = 4*(s.eye(7) + lam*lap)


def local_cost():
    return s.factor(Q.minor_submatrix(0, 0).det()/Q.det())


def character_rows():
    for m in NZ:
        if 21*m % 63 == 0:
            yield (m, m//3, 63//gcd(63, m), int(7*m % 63 == 0),
                   m*sum(POINTS) % 63, 1)


def write_table(name, fields, rows):
    with open(name+'.csv', 'w', encoding='ascii', newline='') as f:
        out = csv.writer(f, lineterminator='\n')
        out.writerow(fields.split())
        out.writerows(rows)


def report():
    write_table('pairs', 'x_exp tau_exp point_x point_tau norm d k r', (
        (i, j, i % 21, j % 21, label(norm(i)), label(d), label(k), label(mul(d, k)))
        for i, j in PAIRS for d, k in [channel(i)]))
    write_table('characters', 'm63 j21 order tau_fixed product_exp63 intensity',
                character_rows())
    write_table('fibres', 'norm positions scaffold free_pair_representative_exponents', (
        (label(d), ' '.join(str(i) for i in POINTS if norm(i) == d),
         ' '.join(element for element, code in GEOM if code == bits(d)),
         ' '.join(str(i) for i, j in PAIRS if norm(i) == d)) for d in F8_STAR))
    print('Fixed projective positions')
    for f in (J, tau):
        print(f.__name__, [i for i in POINTS if f(i) % 21 == i])
    print('Free pairs:', len(PAIRS), 'with', sum((i-j) % 21 == 0 for i,j in PAIRS),
          'projecting to one point.')
    print('Direct endpoint counts:', dict(Counter(M*s.ones(28, 1))), 'rank', M.rank())
    print('Norm and geometry incidence ranks:', N.rank(), H.rank())
    print('Field labels of seven groups in cycle order:', [label(i) for i in F8_STAR])
    print('Projective character orders:', dict(Counter(row[2] for row in character_rows())))
    print('Positive scan eigenspace dimension:', 21-(B-4*s.eye(21)).rank())
    small = s.Matrix(3, 3, lambda i,j: sum(B[i,k] for k in range(j,21,3)))
    print('Three Fano classes:', small.tolist(), s.factor(small.charpoly().as_expr()))
    R = local_cost()
    print('Local quadratic cost:', R)
    print('Excess over 1/28:', s.factor(R-s.Rational(1,28)))
    print('Uniform injection cost:', s.Rational(1,28))
    for strength in (0, 1, 4, s.oo):
        value = s.limit(R, lam, strength)
        print('lambda', strength, 'cost', value, 'model intensity', 1/(137+value))
    candidate, measured = 137+s.Rational(1,28), s.Rational('137.035999177')
    print('Candidate vs reference inverse alpha, ppm:', s.N(10**6*(candidate/measured-1), 9))
    print('Relative shift of alpha^21, ppm:', s.N(10**6*((measured/candidate)**21-1), 9))



# Projection from the 21 directions to the seven norm values.
P = s.Matrix(7, 21, lambda a, i: int(norm(i) == F8_STAR[a]))
F = s.Matrix(21, 3, lambda i, a: int(i % 3 == a))
middle = s.Matrix([int(i in S) for i in POINTS])
sigma = s.symbols('s', real=True)
root = s.eye(21)[:, 0]
grades = root.row_join(middle).row_join(s.ones(21, 1)-root-middle)


def source(z):
    return P*(s.ones(21, 1)+(z-1)*middle)/(17+4*z)


def cycle_cost(u):
    # Cramer's rule via a bordered determinant (exact, no eigenvalue rounding).
    bordered = Q.row_join(u).col_join(u.T.row_join(s.zeros(1)))
    return s.factor(-bordered.det(method='domain-ge')/Q.det(method='domain-ge'))


def loads():
    print('Fano incidence:', (P*F).tolist())
    print('Grade counts by norm:', (P*grades).tolist())
    print('Middle positions by norm:', list(P*middle))
    gap = local_cost()-s.Rational(1, 28)
    for z in (-1, 0, 1):
        u = source(z)
        print('s =', z, 'source:', list(u.T),
              'excess / local excess:', s.cancel((cycle_cost(u)-s.Rational(1,28))/gap))


if __name__ == '__main__':
    report()
    loads()
