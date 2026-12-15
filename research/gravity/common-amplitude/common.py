"""Study 12. Transient central amplitude in the existing 15-site comparison."""
import csv
from functools import cache
from pathlib import Path
import sys
import numpy as np
import sympy as s
from scipy.linalg import expm

ROOT = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT.parent/d) for d in ('origin-read', 'clock-alignment')]
import origin as o
import paired as p
import clock as c

C, P = o.C, o.SECOND
u = s.ones(21, 1)
z = s.Symbol('z')
# Raw pair array immediately before the Study 08 encoder.
PAIR = s.kronecker_product(o.W, o.W)*s.kronecker_product(o.T/2, s.eye(4))
TABLE = s.kronecker_product(s.eye(4), PAIR)*o.TRIPLES/s.sqrt(3)
DIAG = s.Matrix([[int(i == j) for i in range(4) for j in range(4)]])
OFF = s.ones(1, 16)-DIAG
# F is the normalized octahedral mean, D the normalized mean of either chamber.
F = s.kronecker_product(s.eye(4), OFF)*TABLE/s.sqrt(12)
D = s.kronecker_product(s.eye(4), DIAG)*TABLE/(2*s.sqrt(2))
F0 = (12*F[[0, 1], :]).applyfunc(s.simplify)
D0 = (4*s.sqrt(6)*D[[0, 1], :]).applyfunc(s.simplify)
R = F0+z*D0
U = o.design()/4
V = U.col_join(R).col_join(R*P)


def stack(rows, shifts):
    return s.Matrix.vstack(*(rows*C**k for k in shifts))


@cache
def minor(k):
    # A symbolic nonzero minor certifies a lower bound for each physical z.
    M = stack(V, (0, k))
    r = M.to_DM().rank()
    cols = list(M.subs(z, 3).rref()[1])
    rows = list(M[:, cols].T.subs(z, 3).rref()[1])
    assert len(cols) == len(rows) == r
    det = s.factor(M.extract(rows, cols).det(method='domain-ge'))
    return r, rows, cols, det


def ratio_bounds():
    # Rational outward bounds from Proof 31's certified border brackets for m_F,m_A,m_B.
    f = (s.Rational(541, 1000), s.Rational(542, 1000))
    a = (s.Rational(2246, 1000), s.Rational(2247, 1000))
    b = (s.Rational(813, 1000), s.Rational(814, 1000))
    def bound(pair, n):
        return (s.sqrt(6)/2*f[0]/pair[1]-n*s.sqrt(3)/3,
                s.sqrt(6)/2*f[1]/pair[0]-n*s.sqrt(3)/3)
    return bound(b, 3), bound(a, 1)


@cache
def full_cell():
    # Numerical reconstruction from the scalar principal minor and interlacing.
    a = -3/np.sqrt(2)
    B = np.array([[-1, a, a], [a, 0, 0], [a, 0, 2]])
    roots, Q = np.linalg.eigh(B)
    Q *= np.sign(Q[0])
    residues = -np.prod(roots[:, None]-[-4,0,2,4], axis=1)/(3*roots**2-2*roots-11)
    m = Q@([-1,1,1]*np.sqrt(residues))
    H = np.array(p.graph(*(m/[np.sqrt(6), 2, 2])), float)
    return H, m


def coefficients():
    f, a, b = full_cell()[1]
    z2 = np.sqrt(1.5)*f/b-np.sqrt(3)
    z0 = np.sqrt(1.5)*f/a-1/np.sqrt(3)
    h2 = (-3/4)*b*np.sqrt(2)/3/12
    h0 = (9/32)*a*np.sqrt(2)/3/12
    return h2, z2, h0, z0


@cache
def center(t):
    # Four scalar amplitudes, one for each spectator label, before compression.
    evolved = expm(-1j*t*full_cell()[0])
    row = evolved[:1]@np.array(p.encoder()[:15, :], float)
    return np.kron(np.eye(4), row)@np.array(TABLE, float)


@cache
def polar():
    # Geometric tile graph rather than the Study 11 moment formula.
    graph = np.array(c.cell72(phases=o.PH), float)
    sites = c.n.O+[36+i for i in c.n.O]
    read = expm(-1j*np.pi*graph)[sites]@c.PN[:, :3]
    return np.kron(np.eye(4), read)@np.array(o.FIRST, float)


def samples(shifts, central=True, times=(np.pi/2,)):
    obs = [polar()]
    if central:
        obs += [center(t) for t in times]
    B = np.vstack(obs)
    rows = np.vstack([B, B@np.array(P, float)])
    return np.vstack([rows@np.linalg.matrix_power(np.array(C, float), k) for k in shifts])


def one_extra(x):
    """Recover with 20 relative amplitudes and just one extra complex scalar."""
    A = samples((0, 3, 6), False)
    r = center(np.pi/2)[1]
    diff = np.linalg.lstsq(A, A@x, rcond=1e-10)[0]
    return diff+(r@x-r@diff)/sum(r)


def grade_rows():
    # P exchanges the two first labels on c=0. Return the singleton and four-point sum.
    return s.diag(s.Rational(1, 12), s.Rational(1, 4))*(F0+D0)*P


def grade_samples(x):
    h2, _, h0, _ = coefficients()
    # At pi/4 the scalar propagator is -I+2P0+(1-i)P2.
    rows = np.array(P, float)@x
    y = center(np.pi/2)[:2]@rows
    w = center(np.pi/4)[:2]@rows
    r2 = y/h2
    r0 = (w+(1-1j)*y/2)/(2*h0)
    _, z2, _, z0 = coefficients()
    return (r2+(1-z2)*(r0-r2)/(z0-z2))/np.array([12,4])


def flywheel():
    """Stage VII 33-site witness. Outer +/- at 0:12,12:24, bases at 24:32, O last."""
    labels = [(i,j) for i in range(4) for j in range(4) if i != j]
    H = s.zeros(33)
    def bond(i,j,t=-1):
        H[i,j] = H[j,i] = t
    for side in range(2):
        y = 24+4*side
        rev = 24+4*(1-side)
        for i in range(4):
            H[y+i,y+i] = -s.Rational(99,10)
            bond(y+i,32)
        for k,(i,j) in enumerate(labels):
            t = 12*side+k
            bond(t, y+i, -2)
            bond(t, rev+j)
            bond(y+i, rev+j)
            bond(t, 12*(1-side)+labels.index((j,i)), -s.Rational(1,2))
            for l,(u0,v) in enumerate(labels):
                if u0==i and j!=v:
                    bond(t,12*side+l)
    def state(a,b,w):
        outer = s.Matrix.vstack(*(a*o.S[i,:]+b*o.S[j,:] for i,j in labels))
        return s.Matrix.vstack(outer, outer, w*o.S, w*o.S, s.zeros(1,3))
    B = s.Matrix.hstack(state(1,0,0), state(0,1,0), state(0,0,1))
    return H, B


def save():
    print('Half and zero projector coefficients h2 z2 h0 z0', *coefficients())
    print('Half-time response to normalized uniform input', center(np.pi/2).real.sum(axis=1)/np.sqrt(21))
    print('Endpoint maximum', abs(center(np.pi)).max())
    print('Center only, one comparison: ranks by exact timing span', F0.col_join(D0).rank())
    print('Polar and two center times, single shift', U.col_join(F0).col_join(D0).col_join(F0*P).col_join(D0*P).rank())
    with (ROOT/'shifts.csv').open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['gap','rank','minor_rows_zero_based','minor_columns_zero_based','determinant',
                    'smallest_singular_value','largest_singular_value'])
        for k in range(1,11):
            r, rows, cols, det = minor(k)
            a = np.linalg.svd(samples((0,k)), compute_uv=False)
            w.writerow([k, r, rows, cols, str(det), a[-1], a[0]])
            print(k, r, a[-1])
    print('Grades, indicator rows on 21 directions', grade_rows().tolist())


if __name__ == '__main__':
    save()


def three_grades(x):
    """Center only. Each setting gives the singleton and the other four on a line."""
    one, four = grade_samples(x)
    fine = sum(sum(grade_samples(np.array(C**k, float)@x))-one for k in (1,4,14,16))
    return np.array([one, four, fine])
