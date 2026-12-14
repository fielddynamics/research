"""Proof 31 follow-up. Energies are in common units, hbar=1."""
from itertools import product
import numpy as np

S = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
P = np.ones((4, 4))/4
R = 2*P - np.eye(4)
F = np.vstack([np.eye(3), -np.eye(3)])
TURN = np.eye(4)[:, [0, 2, 3, 1]]
C = np.kron(TURN, np.kron(TURN, TURN))
Q = (np.eye(64)+C+C.T)/3


def embed(n):
    """x -> opposite corner amplitudes. The core is initially empty."""
    return np.vstack([np.zeros((7, n)), np.eye(n), -np.eye(n)])/np.sqrt(2)


def graph(K, epsilon=0., delta=0., origin=2., core_link=-.5,
          center_core=-.71, center_corner=-.61):
    """Signed odd-sector coupling K. Each entry uses a single incidence
    per core direction and an inversion-related bond on the other side.
    For K=g*S.T with g negative, build precisely the original 15-site graph.
    """
    n = K.shape[1]
    H = np.diag([float(origin)] + [epsilon+2*delta]*6 + [epsilon]*(2*n))
    H[1:7, 1:7] += core_link*((F@F.T) == 0)
    H[0, 1:7] = H[1:7, 0] = center_core
    H[0, 7:] = H[7:, 0] = center_corner
    links = np.minimum(F@K, 0)
    H[1:7, 7:] = np.hstack([links, links[[3, 4, 5, 0, 1, 2]]])
    H[7:, 1:7] = H[1:7, 7:].T
    return H


def scalar(t, g, delta=0.):
    """Corner compression relative to the dark mean, and core amplitude."""
    omega = np.hypot(2*g, delta)
    phase = np.exp(-1j*delta*t)
    return (phase*(np.cos(omega*t)+1j*delta*np.sin(omega*t)/omega),
            -1j*phase*2*g*np.sin(omega*t)/omega)


def sub(vertices, face, child):
    center = np.mean(list(vertices.values()), axis=0)
    if face == child:
        return {i: center-(p-center)/2 for i, p in vertices.items()}
    return {i: (p+vertices[child])/2 for i, p in vertices.items()}


def angles():
    """Test 83 labeling. Return the solid angle fractions of 64 leaves."""
    w = []
    for i, j, k in product(range(4), repeat=3):
        face = {t: p.astype(float) for t, p in enumerate(S) if t != i}
        a, b, c = [p/np.linalg.norm(p) for p in sub(sub(face, i, j), i, k).values()]
        w.append(np.arctan2(abs(a@np.cross(b, c)), 1+a@b+b@c+c@a)/(2*np.pi))
    return np.array(w)


def projectors(w):
    """Weighted density coordinates multiplied by sqrt(w)."""
    def level(j):
        M = np.eye(4**j)[np.arange(64)//4**(3-j)]*np.sqrt(w[:, None])
        return (M/np.sum(M*M, axis=0)) @ M.T
    return [level(j) for j in range(4)]


def face_frame(face_weights):
    """Closest tight frame to S.T/2 with the specified null direction.
    Normalized suffix sums are folded into fixed incidence strengths.
    """
    w = np.reshape(face_weights, (4, 4))
    totals = w.sum(axis=1)
    c = np.sqrt(totals/totals.sum())
    uniform = np.ones(4)/2
    skew = np.outer(uniform, c)-np.outer(c, uniform)
    rotation = np.eye(4)+skew+skew@skew/(1+c@uniform)
    frame = S.T @ rotation/2
    gather = np.zeros((4, 16))
    for j, row in enumerate(w):
        gather[j, 4*j:4*j+4] = np.sqrt(row/totals[j])
    return frame, gather
