"""Exact simultaneous sectors for the periodic contrast transfers. See CHANNEL27.md."""
import json
from itertools import permutations

import numpy as np
from scipy.linalg import block_diag, expm

from collective_read import frame
from gravity_units import H, frames, transfer
from reference.gfd64.model import D, T, act, chi, c, u, k


def symmetries():
    h = 36*H(1, np.zeros(3)).real
    assert np.array_equal(h, h.astype(int))
    h = h.astype(int)
    scalar = np.zeros((64, 64), int)
    for p in permutations(D):
        a = act(p)
        r = T[list(p)].T@T
        assert not (r % 4).any()
        g = block_diag(a, a, 1, r//4)
        g = block_diag(g, g)
        ix = abs(g).argmax(1)
        sign = g.sum(1)
        assert np.array_equal(h[np.ix_(ix, ix)]*np.outer(sign, sign), h)
        scalar += a
    # Exchange sites, exchange chambers, reverse the Origin triplet.
    e = np.eye(132, dtype=int)[np.r_[64:128, 0:64, 128:132]]
    e[-3:] *= -1
    reflection = np.kron([[0, 1], [1, 0]], e)
    assert np.array_equal(reflection@h, h@reflection)
    launch = np.kron(np.eye(2, dtype=int), block_diag(chi[:, None], chi[:, None],
                                                       np.zeros((4, 0), int)))
    chain = np.array([[9,-6,0,2],[-6,9,0,0],[0,0,9,-6],[2,0,-6,9]])
    assert np.array_equal(h@launch, launch@(12*chain))
    return h, scalar, chain/3


def algebra(generators, bound, prime=1009):
    """Dimension lower bound via independent matrix words modulo a prime."""
    basis = []
    pivots = []
    queue = [np.eye(21, dtype=int)]
    while queue:
        x = queue.pop()
        v = x.ravel().copy()
        for j, row in zip(pivots, basis):
            if v[j]:
                v = (v-v[j]*row) % prime
        if v.any():
            j = int(np.flatnonzero(v)[0])
            pivots.append(j)
            basis.append(v*pow(int(v[j]), -1, prime) % prime)
            if len(basis) == bound:
                break
            queue.extend(x@g % prime for g in generators)
    return len(basis)


def metadata():
    h, scalar, chain = symmetries()
    eye = np.eye(64, dtype=int)
    swap = act((0, 2, 1, 3))
    cycle = act((0, 3, 1, 2))
    fixed = eye + cycle + cycle@cycle
    a = 4*(c>>1)+2*(u>>1)+(k>>1)
    b = 4*(c&1)+2*(u&1)+(k&1)
    flip = ((a*b != 0) & (a != b) & (a != 7) & (b != 7) & ((a^b) != 7))
    heaven = np.where(flip[:,None], swap, eye)
    grade = np.kron(np.eye(4, dtype=int), np.ones((16,16), int)) - 4*np.kron(
        np.eye(16, dtype=int), np.ones((4,4), int))
    involutions = dict(orientation=8*heaven, grade=8*eye+grade)
    result = {}
    for name, q in frames().items():
        d = frame()[0]
        if name == 'grade':
            d[0] = -3
        assert np.array_equal(fixed@d, 3*d)
        # 3I+vv^T is the frame metric. Clear its inverse denominator.
        v = d[0]
        scale = 3+v@v
        dual = (scale*np.eye(21, dtype=int)-np.outer(v,v))@d.T
        den = 3*scale
        assert np.array_equal(dual@d, den*np.eye(21, dtype=int))
        projection = d@dual
        assert np.array_equal(projection@swap, swap@projection)
        assert np.array_equal(projection@chi, den*chi)
        odd = int(np.trace(projection@(eye-swap))//(2*den))
        assert odd == 7
        sizes = [1, odd-1, 21-odd]
        if name == 'grade':
            assert np.array_equal(scalar@projection, projection@scalar)
            trivial = int(np.trace(scalar@projection)//(24*den))
            sizes = [1, odd-1, trivial, 21-odd-trivial]
        shell = np.diag(chi**2)
        if name == 'orientation':
            assert np.array_equal(projection@shell, shell@projection)
            assert np.trace(projection@shell) == 8*den
        else:
            assert not np.array_equal(projection@shell, shell@projection)
        gate = involutions[name]
        assert np.array_equal(gate@gate, 64*eye)
        assert np.array_equal(projection@gate, gate@projection)
        assert np.trace(projection@gate) == 13*8*den
        response = int(chi@gate@chi//(8*24))
        assert np.array_equal(gate@chi, response*8*chi)
        x = np.zeros((264,21),int)
        x[64:128] = d
        gens = []
        prime = 1009
        for n in range(1, 9):
            x = h@x % prime
            gens.append(dual@x[132:196] % prime)
        bound = sum(i*i for i in sizes)
        pair = [sum(gens), sum((i+1)*g for i, g in enumerate(gens))]
        span = algebra(pair, bound, prime)
        assert span == bound, (name, span, bound)
        reads = []
        for t in (np.pi/4, 1.):
            raw = transfer(1, t)
            signed = expm(-1j*t*chain)[2,1]
            assert np.linalg.norm(raw@chi-signed*chi) < 1e-11
            m = q.T@raw@q
            neg = q.T@(8*eye-gate)@q/16
            cross = np.linalg.norm((np.eye(21)-neg)@m@neg)**2
            leak = np.linalg.norm(raw@q-q@m)**2
            assert min(cross, leak) > 1e-6
            reads.append(dict(t=t, signed=float(abs(signed)**2), cross=float(cross),
                              excluded=float(leak)))
        result[name] = dict(sectors=sizes, algebra=span, involution_trace=13,
                            signed_character=response, reads=reads)
    return result


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2))
