"""Antipodal core response and three tetrad factors. No nuclear data."""
from itertools import product
import numpy as np
import sympy as sp

S = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
F = np.vstack([np.eye(3, dtype=int), -np.eye(3, dtype=int)])
H4 = np.column_stack([np.ones(4, dtype=int), S])
I = np.eye(4, dtype=int)
J = np.ones((4, 4), dtype=int)
P, D = J/4, I-J/4
# C sends x,y,z to z,x,y. It cycles corner labels 1,2,3.
C = I[:, [0, 2, 3, 1]]
A = np.eye(15)[:, 7:11]
B = np.eye(15)[:, 11:15]
ODD = np.hstack([np.eye(3), -np.eye(3)])/np.sqrt(2)
EVEN = abs(ODD)


def kron(*blocks):
    out = blocks[0]
    for b in blocks[1:]:
        out = np.kron(out, b)
    return out


def graph(o, f, a, b, u, v, w, h, g, k):
    """Signed entries in the vortex proof. Order O, +xyz, -xyz, A, antipodal B."""
    H = sp.diag(o, *([f]*6+[a]*4+[b]*4))
    for i, x in enumerate([u]*6+[v]*4+[w]*4, 1):
        H[0, i] = H[i, 0] = x
    for i, face in enumerate(F, 1):
        for j, other in enumerate(F, 1):
            if face @ other == 0:
                H[i, j] = h
        for j, s in enumerate(S, 7):
            if face @ s == 1:
                H[i, j] = H[j, i] = g
            else:
                H[i, j+4] = H[j+4, i] = k
    return H


def reductions(o, f, a, b, u, v, w, h, g, k):
    """Two invariant input spaces. Scalar basis and three copies of vector basis."""
    root = sp.sqrt
    E = sp.zeros(15, 4)
    E[0, 0] = 1
    E[1:7, 1] = sp.ones(6, 1)/root(6)
    E[7:11, 2] = E[11:15, 3] = sp.ones(4, 1)/2
    M = sp.Matrix([[o, root(6)*u, 2*v, 2*w],
                   [root(6)*u, f+4*h, root(6)*g, root(6)*k],
                   [2*v, root(6)*g, a, 0], [2*w, root(6)*k, 0, b]])
    V = sp.zeros(15, 9)
    V[1:7, :3] = sp.Matrix(F)/root(2)
    V[7:11, 3:6] = V[11:15, 6:9] = sp.Matrix(S)/2
    L = sp.Matrix([[f, root(2)*g, -root(2)*k],
                   [root(2)*g, a, 0], [-root(2)*k, 0, b]])
    return E, M, V, L


R = kron(C, C, C)
Q = (np.eye(64)+R+R.T)/3
DC = kron(P, P, P)
DETAIL = (kron(D, P, P), kron(I, D, P), kron(I, I, D))
CONTRAST = Q-DC


def grade(s):
    return CONTRAST + (s-1)*Q@DETAIL[1]


def orbit_rows():
    """Nonconstant Walsh columns grouped by simultaneous physical leg rotation."""
    H = kron(H4, H4, H4)
    r = R.argmax(axis=0)
    triples = [(i, r[i], r[r[i]]) for i in range(1,64)
               if i == min(i, r[i], r[r[i]])]
    labels = np.array(list(product(range(4), repeat=3)))[[t[0] for t in triples]]
    depth = np.max((labels != 0)*np.arange(1,4), axis=1)
    support = (labels != 0).sum(axis=1)
    return H[:,np.array(triples)], depth, support


def ports(U, source=A):
    core = U[1:7] @ source
    def power(basis):
        x = basis @ core
        return x.conj().T @ x
    return power(ODD), power(EVEN)
