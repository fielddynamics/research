"""Audit local controllability and replay the port-adjusted BBP detector."""
from itertools import combinations

import numpy as np
import sympy as sp

from core_chain import pair_blocks
from core_dynamics import run
from reference.gfd64.model import f, c, u, chi
from ranks import PRIME, integer_matrix, lower_bound, LOOP


def scaled(a, scale):
    matrix = a.toarray()*scale
    assert np.max(abs(matrix-matrix.round())) < 1e-12
    return matrix.round().astype(np.int64)


def certificate(H, V, eigenspaces, n):
    """Integer null columns and a matching rank lower bound give exact dimension."""
    E = sp.Matrix(V)
    dark = []
    for energy, basis in eigenspaces.items():
        kernel = (E*basis).nullspace()
        assert len(kernel) == (3, 1, 0, 0)[n-1]
        for col in kernel:
            v = basis*col
            assert E*v == sp.zeros(V.shape[0], 1)
            assert sp.Matrix(H)*v == 2*energy*v
            dark.append(v)
    inter = sp.Matrix.hstack(*dark) if dark else sp.zeros(132, 0)
    assert inter.rank() == len(dark)
    rows = []
    block = V
    for _ in range((25, 12, 8, 8)[n-1]):
        rows.append(block)
        block = block@H % PRIME
    rank = lower_bound(integer_matrix(np.vstack(rows)))
    assert rank == 132-len(dark)
    return inter*(inter.T*inter).inv()*inter.T


def test():
    h, ports = pair_blocks('resolved')
    H = scaled(h, 2)
    W = [scaled(v, 36) for v in ports]
    S = sp.Matrix(H)
    eig = {e:sp.Matrix.hstack(*(S-2*e*sp.eye(132)).nullspace()) for e in (2, 5)}
    h2 = (f==c)*(1+2*(u==f))
    raw = sp.Matrix.hstack(*(sp.Matrix(np.r_[a,sgn*a,np.zeros(4,int)])
                              for a,sgn in [(chi,1),(chi,-1),(h2,-1)]))
    assert S*raw == raw*sp.diag(2,10,4)
    J = sp.diag(*([1]*64+[-1]*64+[0]*4))
    R = []
    for face in range(4):
        r = sp.zeros(132)
        for offset,sign in [(0,1),(64,-1)]:
            loop = (offset+(LOOP^(21*face))).tolist()
            for i,j in zip(loop,loop[1:]+loop[:1]):
                r[i,j] = -sign*S[i,j]
                r[j,i] = -r[i,j]
        R.append(r)
    t = np.sort(np.r_[np.arange(17)*np.pi/4,[.11,.39,2.91,7.67]])
    target = 4*np.cos(t)+np.sqrt(2)*(np.cos(4*t)-1)
    for n in range(1,5):
        maxerr = 0.
        for group in combinations(range(4), n):
            stack = np.vstack([W[i] for i in group])
            P = certificate(H, stack[np.any(stack,axis=1)], eig, n)
            loss = (sp.Rational(9,13), sp.Rational(3,8), 0, 0)[n-1]
            assert raw.T*P*raw == sp.diag(0,48*loss,0)
            M = (sp.eye(132)-P)*raw*sp.diag(1,sp.S.One/(1-loss),1)
            assert M.T*M == sp.diag(48,sp.Integer(48)/(1-loss),96)
            assert M.T*J*M == sp.Matrix([[0,48,0],[48,0,0],[0,0,0]])
            correction = []
            for face,r in enumerate(R):
                k = (1-4*int(face in group), 1-2*int(face in group), 0, 0)[n-1]
                b = sp.Rational(k, (4,5,1,1)[n-1])
                assert M.T*r*M == 48*sp.Matrix([[0,0,-1],[0,0,b],[1,-b,0]])
                correction.append(float(b))
            assert abs(sum(correction))<1e-15
            state = np.array(M,float) @ (np.array([1,1,-4j])/np.sqrt([48,48,96]))
            D, loops, _ = run(state/np.linalg.norm(state), t)
            signal = np.sqrt(2)*(2*loops+(D-D[0])[:,None])/D[0]
            expected = target[:,None]-4*np.outer(np.cos(3*t),correction)
            np.testing.assert_allclose(signal,expected,atol=1e-11,rtol=0)
            maxerr = max(maxerr,np.max(abs(signal.mean(axis=1)-target)))
        assert maxerr < 1e-11
        print('PASS', n, 'entrances, reachable dimension',132-(6,2,0,0)[n-1],
              'S5 lost',loss,'peak averaged error',maxerr)


if __name__ == '__main__':
    test()
