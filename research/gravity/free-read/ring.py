"""Study 13. Real periodic quotient of the Stage IX unfiltered Bloch matrix."""
from functools import cache
from itertools import permutations, product
from pathlib import Path
import csv
import sys

import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent/'common-amplitude'))
import common as a

o = a.o
F = range(4)
SHIFTS = (0, 0, 1, 2)
PRIME = 1009
# Chamber order B1 A1 B2 A2. Tile (i,i) means the base of port i.
LOAD = np.array(sp.Matrix.hstack(*(o.inject(k, sp.eye(16)) for k in F)), dtype=np.int64)
# The actual unit-norm encoding divides the following integer matrix by sqrt(12).
E = np.array((sp.sqrt(12)*a.TABLE).applyfunc(sp.simplify), dtype=np.int64)
SENSOR = np.array(o.O, dtype=np.int64)


def graph(shifts=SHIFTS, period=3, filtered=False):
    """Integer graph, divided by 9 for full links or by 54 for filtered links."""
    scale = 54 if filtered else 9
    K = np.kron(np.eye(period*2, dtype=np.int64), scale*np.array(o.isolated(), dtype=np.int64))
    w = np.array([1, 1, 1, 6])
    W = np.outer(w,w) if filtered else np.array([[0,2,2,1],[2,0,2,1],[2,2,0,1],[1,1,1,6]])
    for j in range(period):
        for i, d in enumerate(shifts):
            t = 72*j+4+4*i
            r = 72*((j+d) % period)+56+4*i
            K[t:t+4, r:r+4] = K[r:r+4, t:t+4] = -W
    return K


def perm(g):
    T = np.eye(4, dtype=np.int64)[list(g)]
    return np.kron(np.eye(4, dtype=np.int64), np.kron(T,T))


I = np.eye(64, dtype=np.int64)
L = perm((1,0,2,3))
R = perm((0,1,3,2))
LOCAL = (I+L)@(I+R)
REMOTE = I+L


def invariant(shifts):
    """Unnormalized group average over permutations of ports with equal shifts."""
    return sum(perm(g) for g in permutations(F) if tuple(shifts[i] for i in g)==shifts)


def echelon(A, prime=PRIME):
    """Integer rank lower bound and pivot columns via reduction mod prime."""
    U = np.array(A, dtype=np.int64) % prime
    pivots = []
    for k in range(U.shape[1]):
        j = len(pivots)
        ids = np.flatnonzero(U[j:, k])
        if not ids.size:
            continue
        U[[j, j+ids[0]]] = U[[j+ids[0], j]]
        U[j] = U[j]*pow(int(U[j,k]), -1, prime) % prime
        U[j+1:] = (U[j+1:]-U[j+1:,k,None]*U[j]) % prime
        pivots.append(k)
        if len(pivots) == U.shape[0]:
            break
    return pivots


def rank(A, prime=PRIME):
    return len(echelon(A, prime))


@cache
def jets(shifts=SHIFTS, steps=42, prime=PRIME, filtered=False):
    """Rows of O_j (9H)^n P for n >= 1. P places the 64 tiles in unit zero."""
    K = graph(shifts, filtered=filtered)
    rows = np.eye(216, dtype=np.int64)[::72]
    out = []
    for _ in range(steps):
        rows = rows@K % prime
        out.append(rows[:,:72]@LOAD % prime)
    return np.stack(out, axis=1)


def grade_masks():
    return sp.Matrix([[int((2 if c else 1 if b else 0)==j) for a,b,c in o.LABELS]
                      for j in range(3)])


@cache
def numeric(shifts=SHIFTS, filtered=False):
    return np.linalg.eigh(graph(shifts, filtered=filtered)/(54 if filtered else 9))


def samples(unit, dt, count, sensors=(0,), shifts=SHIFTS, filtered=False):
    """Complex amplitudes for the normalized Study 12 input after a single preparation."""
    lam, U = numeric(shifts, filtered)
    B = U[:72].T@LOAD@E/np.sqrt(12)
    labels = SENSOR[list(sensors)]@U[72*unit:72*unit+72]
    phases = np.exp(-1j*dt*np.arange(1,count+1)[:,None]*lam)
    return ((phases[:,None,:]*labels[None,:,:])@B).reshape(-1,21)


def from_bloch(unit, dt, count):
    """Independent Fourier synthesis from the original geometric 72-site blocks."""
    order = a.c.n.O+[int(i) for f in a.c.n.F for i in f.argmax(0)]
    order += [36+i for i in order]
    out = np.zeros((count,21), complex)
    for m in (-1,0,1):
        k = m*np.pi/3*np.array([0,1,-1])
        H = a.c.n.bloch(k, filtered=False)
        lam, U = np.linalg.eigh(H)
        phases = np.exp(-1j*dt*np.arange(1,count+1)[:,None]*lam)
        B = U[order].conj().T@LOAD@E/np.sqrt(12)
        out += np.exp(2j*np.pi*m*unit/3)*((phases*U[0])@B)/3
    return out


def save():
    for unit, M in enumerate(jets()):
        print('unit', unit, 'all tiles', rank(M), 'encoded', rank(M@E),
              'pivot orders', [k+1 for k in echelon((M@E).T)])
    print('Grade sums of hidden basis')
    print(grade_masks()*sp.Matrix.hstack(*sp.Matrix(LOCAL@E).nullspace()))
    with (ROOT/'clock.csv').open('w',newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['unit','step_in_pi','channels','samples','numerical_rank','sigma_min','condition'])
        for j,d in product(range(3),(0.5,1)):
            for sensors, counts in [((0,),[21,42,84]),(range(4),[6,21]),(range(8),[3,21])]:
                for n in counts:
                    M = samples(j,d*np.pi,n,sensors)
                    sv = np.linalg.svd(M, compute_uv=False)
                    w.writerow([j,d,len(sensors),n,sum(sv>1e-10),sv[-1],sv[0]/sv[-1] if sv[-1]>1e-10 else 'singular'])
    with (ROOT/'layouts.csv').open('w',newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['shifts','symmetry_upper_bound','lower_0','lower_1','lower_2'])
        for shifts in product(range(3),repeat=4):
            upper = sp.Matrix(invariant(shifts)@E).to_DM().rank()
            w.writerow([''.join(map(str,shifts)),upper,*[rank(M@E) for M in jets(shifts)]])
    print('Full recovery witnessed at a neighboring center in',
          sum(any(rank(M@E)==21 for M in jets(shifts)[1:])
              for shifts in product(range(3),repeat=4)), 'of 81 layouts')


if __name__ == '__main__':
    save()
