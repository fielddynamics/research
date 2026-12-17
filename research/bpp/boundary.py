"""Stage IX cell, reciprocal Flower network, and transfer observations.

Order within a cell: A lateral, A bases, B lateral, B bases, scalar O,
three polar O. The original graph is permuted into this order, not fitted.
"""
from itertools import permutations, product
from math import factorial

import numpy as np
import sympy as sp
from scipy import sparse
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.sparse.linalg import expm_multiply

S = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
PAIRS = list(permutations(range(4), 2))
R = np.array([[int(i == p) for i, j in PAIRS] for p in range(4)])
TAU = np.eye(12, dtype=int)[[PAIRS.index((j, i)) for i, j in PAIRS]]
D = np.array(sp.Matrix.hstack(*sp.Matrix(np.vstack([R, R@TAU])).nullspace()), dtype=np.int64)
SHIFTS = np.vstack([np.zeros((1, 3), int), -np.eye(3, dtype=int)])
W9 = np.array([[0,2,2,1], [2,0,2,1], [2,2,0,1], [1,1,1,6]])
WC54 = np.outer([1,1,1,6], [1,1,1,6])
G = 2/9
PORTS = [np.array([3*i, 3*i+1, 3*i+2, 12+i]) for i in range(4)]
# On the 12 lateral inputs, the output is the vector of four polar triplets.
LIFT = np.zeros((12, 12), int)
for n, (i, j) in enumerate(PAIRS):
    LIFT[3*i:3*i+3, n] = S[j]


def cell():
    h = np.zeros((36, 36), np.int64)
    for offset, signs in [(0, S), (16, -S)]:
        lateral = slice(offset, offset+12)
        base = slice(offset+12, offset+16)
        other = slice(28-offset, 32-offset)
        h[lateral, lateral] = np.eye(12, dtype=int)-R.T@R
        h[lateral, base] = -R.T
        h[lateral, other] = -TAU@R.T
        h[other, lateral] = -R@TAU
        h[base, 32:] = -np.column_stack([np.ones(4, int), signs])
    h[:12, 16:28] = -TAU
    h[12:16, 28:32] = np.eye(4, dtype=int)-1
    u = np.triu(h)
    return u+u.T


H = cell()


def index(p, size=3):
    return 2*int(np.ravel_multi_index(tuple(np.asarray(p) % size), (size,)*3))


def network(size=3, central=False, coupling=1):
    """Return exact integer H times scale for integer intercell coupling."""
    if size < 2 or not isinstance(coupling, int):
        raise ValueError("Use size >= 2 and integer coupling for exact powers")
    w, scale = (WC54, 54) if central else (W9, 9)
    n = 2*size**3
    mat = sparse.kron(sparse.eye(n, dtype=np.int64), scale*H, format="lil")
    for p in product(range(size), repeat=3):
        src = 36*index(p, size)
        for port, shift in zip(PORTS, SHIFTS):
            dst = 36*(index(p+shift, size)+1)
            rows, cols = dst+16+port, src+port
            mat[np.ix_(rows, cols)] = -coupling*w
            mat[np.ix_(cols, rows)] = -coupling*w.T
    return mat.tocsr(), scale


def neighbours(size=3):
    return np.array([index(v, size)+1 for v in SHIFTS])


def polar_indices(size=3):
    return (36*neighbours(size)[:,None]+np.arange(33,36)).ravel()


def prepare(x, y, size=3):
    """A single occupied field. y is the transposed B amplitude."""
    q = np.zeros(72*size**3, complex)
    q[:12], q[16:28] = x, TAU@y
    return q


def evolution(mat, scale, state, times):
    return np.array([expm_multiply((-1j*t/scale)*mat, state, traceA=0.) for t in times])


def power_terms(mat, scale, state, observe, max_order):
    """Taylor coefficients of power from powers of the actual full Hamiltonian."""
    terms = []
    v = state.copy()
    for n in range(max_order+1):
        terms.append(v[observe]*((-1j)**n/factorial(n)))
        v = mat@v/scale
    return np.array([sum(np.vdot(terms[j],terms[n-j]).real for j in range(n+1))
                     for n in range(max_order+1)])


def compact(size=3, second=False):
    """Four- or six-site launch built from an oriented complementary pair."""
    x = np.zeros((size**3,12), dtype=np.int64)
    for n,(i,j) in enumerate(PAIRS):
        for k,l in permutations(sorted(set(range(4))-{i,j})):
            p = SHIFTS[k]+(SHIFTS[j] if second else 0)
            x[index(p,size)//2,n] += int(sp.LeviCivita(i,j,k,l))
    return x


def route(x, size=3):
    """Move each complete lateral row to its facing port."""
    y = np.zeros_like(x)
    for p in product(range(size),repeat=3):
        for i,v in enumerate(SHIFTS):
            sl = slice(3*i,3*i+3)
            y[index(p+v,size)//2,sl] = x[index(p,size)//2,sl]
    return y


def chain_embedding(x, size=3):
    """Columns B0, A0, B1, A1 for a routed profile on the two sublattices."""
    y = route(x,size)
    out = np.zeros((size**3,2,36,4),dtype=x.dtype)
    out[:,0,16:28,0],out[:,0,:12,1] = x@TAU,x
    out[:,1,16:28,2],out[:,1,:12,3] = y,y@TAU
    return out.reshape(-1,4)


def chain(g=G):
    off = np.diag([-1.,g,-1.],1)
    return np.eye(4)+off+off.T


def read_coefficients(t,g=G):
    omega = np.hypot(1,g/2)
    u,z = omega*t,g*t/2
    x = np.sin(u)*np.sin(z)/omega
    y = np.cos(u)*np.sin(z)+(g/(2*omega))*np.sin(u)*np.cos(z)
    return x,y


def calibrate(g=G):
    """Find the two matched-power crossings by independent pure launches.

    Only the four-state Hamiltonian and interval up to its first envelope
    node enter this routine. No BBP coefficient, target phase or target delay.
    """
    if g<=0:
        raise ValueError("Positive coupling required")
    def difference(t):
        row = expm(-1j*t*chain(g))[2,:2]
        return abs(row[1])**2-abs(row[0])**2
    stop = np.pi/np.hypot(1,g/2)
    # Name the two brackets by the intervening pure-A zero.
    pivot = brentq(lambda t: (1j*np.exp(1j*t)*expm(-1j*t*chain(g))[2,1]).real,
                   stop*1e-6,stop)
    return (brentq(difference,stop*1e-6,pivot,xtol=1e-14),pivot,
            brentq(difference,pivot,stop,xtol=1e-14))
