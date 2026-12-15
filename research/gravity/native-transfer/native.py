"""Study 19. Start from H36. No Tetrix loader is used to find the modes."""
from itertools import permutations
from pathlib import Path
import sys
import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent/'paired-core'))
import native_cell as cell

H, C = cell.H, cell.C
E = np.eye(36, dtype=int)
AB = [np.arange(1,17),np.arange(17,33)]
TILES = np.arange(1,33)
O = cell.O
D = range(4)
PAIRS = tuple(permutations(D,2))
I = np.eye(12,dtype=int)
ROW = np.array([[int(i==a) for i,j in PAIRS] for a in D])
COL = np.array([[int(j==a) for i,j in PAIRS] for a in D])
CONSTRAINT = np.vstack([ROW,COL])
REV = I[:,[PAIRS.index((j,i)) for i,j in PAIRS]]


def chamber(offset):
    return np.column_stack([cell.F[offset+i][:,[a for a in D if a!=i].index(j)]
                            for i,j in PAIRS])


A, B = chamber(0),chamber(4)
EXCHANGE = A@B.T + B@A.T
for a,b in zip(cell.base[:4],cell.base[4:]):
    EXCHANGE[a,b] = EXCHANGE[b,a] = 1
EXCHANGE[0,0] = 1
EXCHANGE[O[1:],O[1:]] = -1


def kernel(rows):
    return np.array(sp.Matrix.hstack(*sp.Matrix(rows).nullspace()),dtype=int)


V = kernel(CONSTRAINT)
VB = B@V
VA = -A@REV@V
# A triangle of unit circulation. Compare to the loaded contrast only afterwards.
TRI = np.array([int((i,j) in [(1,2),(2,3),(3,1)]) for i,j in PAIRS])
TRI = TRI - REV@TRI
v = B@TRI
w = -A@REV@TRI


def permutation(p):
    return I[:,[PAIRS.index((p[i],p[j])) for i,j in PAIRS]]


def origin_vectors():
    return H[np.ix_(TILES,O)]


def polar_stiffness(lam):
    return lam-8*(lam**2+lam-4)/(lam**3+2*lam**2-11*lam+4)


def soft(u,k):
    """Parametrize a static branch by the soft occupied fraction u."""
    g = u**2/(1-u)
    a = u*(2-u)/(1-u)**2
    b = u+g/k
    r = b+g
    return r,b,b/r,(1+a/k)/(1+a/k+a)


def torsion(x,y):
    """Real in-phase B and rephased A coordinates on two row-zero matrices."""
    z = np.zeros((4,4,4), dtype=np.result_type(x,y))
    a = np.zeros((4,4),dtype=z.dtype)
    for r,(i,j) in enumerate(PAIRS):
        z[i,i,j] = x[r]
        z[i,j,i] = -x[r]
        a[i,j] = y[r]
    for i,j,k in permutations(D,3):
        z[i,j,k] = a[i,j]-a[i,k]
    return z


ETA = np.array([-1,1,1,1])


def contorsion2(z):
    """Twice K_{abc}, index b is the direction of differentiation."""
    t = ETA[:,None,None]*z
    return t-t.transpose(2,0,1)+t.transpose(1,2,0)


def source_terms(limit):
    """Coefficients of d psi/d epsilon for a constant scalar forcing switched on at t=0."""
    cols = [sp.zeros(36,1),-sp.I*sp.Matrix(E[:,0])]
    for k in range(2,limit+1):
        cols.append(-sp.I*sp.Matrix(H)*cols[-1]/k)
    return cols


def report():
    print('B-only all-port silent dimensions', V.shape[1])
    print('H36 characteristic polynomial',sp.factor(sp.Matrix(H).charpoly().as_expr()))
    print('B and A circulation norms squared', v@v,w@w)
    print('Scalar lateral response H^2', (H@H@B)[0].tolist())
    print('Schur polar stiffness at 16',polar_stiffness(sp.Integer(16)))
    print('Soft response (r,b,transverse,longitudinal) at u=1/2, k=2',
          soft(sp.Rational(1,2),2))
    terms = source_terms(3)
    print('Source origin first coefficient',terms[1][0])
    print('Active second coefficients',list(sp.Matrix(C[:4])*terms[2]))
    print('B lateral third coefficient',terms[3][30])


if __name__=='__main__':
    report()
