"""The four folded-cube coordinates in the chamber-even dark subspace.
Run python -B folded.py to check the exact statements in FOLDED.md.
"""
from itertools import permutations
import numpy as np
from reference.gfd64.model import grid, parity, chi, f, c, full, surface

I = np.eye(4, dtype=int)
J = np.ones((4, 4), dtype=int)
P = J / 4
Q = I - P
A = J - I
K = 5*I - J

# On ordered pairs a,b the two remaining labels contribute with opposite signs.
def triangle(a):
    return np.array([[sum(parity((a,b,t,r)) for r in range(4))
                      for t in range(4)] for b in range(4)], dtype=int)


def even(T):
    return np.vstack([T,T,np.zeros((4,T.shape[1]),dtype=T.dtype)])


X = even(chi[:, None]*I[f])   # Raw signed register grouped by missing face
C = even(chi[:, None]*I[c])   # The very same records grouped by first digit
B = even(np.array([triangle(a)[b] if a==j else np.zeros(4, int)
                   for a,j,b in grid]))
G = 2*C + B                   # Integral embedding with G.T @ G = 48 P + 64 Q
F = G @ (P/np.sqrt(48) + Q/8) # Isometric embedding, F.T @ H @ F = K
H = full()


def check():
    import sympy as sp
    from ranks import lower_bound, integer_matrix, LOOP
    H2 = (2*H).astype(int)
    assert np.array_equal(H2, 2*H)
    assert np.array_equal(C.T @ C, 12*I)
    assert np.array_equal(B.T @ B, 16*I-4*J) and not np.any(B.T @ C)
    assert np.array_equal(G.T @ G, 64*I-4*J)
    assert np.array_equal(H2 @ C, 4*B+6*C-4*X)
    assert np.array_equal(H2 @ B, 8*C-4*C@J+2*B+8*X)
    assert np.array_equal(H2 @ G, 2*G @ K)
    assert not np.any(G[:128].reshape(32,4,4).sum(axis=1))
    assert np.array_equal(G.T @ X, 8*(J-I))
    assert np.array_equal(G.T @ C, 24*I)
    # For an even state invisible at every time all origin coordinates vanish.
    # Its chamber must be invisible under the surface dynamics by itself.
    M = surface(+1).astype(int)
    read = np.kron(np.eye(16,dtype=int),np.ones((1,4),int))
    rows = []
    ranks = []
    for _ in range(7):
        rows.append(read)
        ranks.append(lower_bound(integer_matrix(np.vstack(rows))))
        if ranks[-1] == 60:
            break
        read = read @ M
    assert ranks[-1] == 60
    print('PASS dark even dimension 4. Cumulative quartet ranks', ranks)
    # If the correction uses only base sites, H G = G K fixes it uniquely.
    # Check even the larger 4 x 16 base-only homogeneous problem columnwise.
    base = np.flatnonzero(f == c)
    for e in (1,5):
        assert lower_bound(integer_matrix((M-e*np.eye(64,dtype=int))[:,base])) == 16
    from reference.gfd64.model import act
    for perm in permutations(range(4)):
        transform = parity(perm)*I[:,perm]
        assert np.array_equal(act(perm) @ G[:64],G[:64] @ transform)
    # Loop matrices carry the same oriented triangles as the base completion.
    for side in (0,1):
        for face in range(4):
            ii = 64*side+(LOOP ^ (21*face))
            jj = np.roll(ii,-1)
            R = np.zeros_like(H2)
            R[ii,jj] = -H2[ii,jj]
            R -= R.T.copy()
            assert np.array_equal(G.T @ R @ G, 16*triangle(face))
    print('PASS 24 permutations, unique base correction, 8 triangle current forms')
    # Cubic phase and sign-sensitive cross-readout are separate observables.
    np.testing.assert_allclose(F.T @ F, I, atol=1e-14)
    np.testing.assert_allclose(F.T @ H @ F, K, atol=1e-14)
    assert np.array_equal(K, 4*I-A)
    # Exact spectral obstruction at the original energy shift.
    assert len(sp.Matrix(H2-12*np.eye(132,dtype=int)).nullspace()) == 1
    print('PASS K = 4I - A(K4), energies 1,5,5,5. Original energy 6 remains simple.')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions for the audit')
    check()
