"""Study 29. Exact signed interface solution and an unstable tangent direction."""
import json
from fractions import Fraction as Q
from math import sqrt

import numpy as np
from scipy.linalg import block_diag

from vortex17 import chi, h, pairs, shift, tangent


def metadata():
    # Columns ordered A0 B0 A1 B1, with both Field Origins zero.
    c, o = chi[:, None], np.zeros((4, 0), dtype=int)
    X = block_diag(c, c, o, c, c, o)
    K3 = np.array([[9,-6,0,2],[-6,9,0,0],[0,0,9,-6],[2,0,-6,9]])
    H36 = np.rint(36*h).astype(int)
    assert np.max(abs(36*h-H36)) < 1e-12
    assert np.array_equal(H36@X, 12*X@K3)
    assert np.array_equal(X.T@X, 24*np.eye(4))
    assert np.array_equal(np.sort(pairs.ravel()), np.flatnonzero(np.any(X, axis=1)))
    assert np.array_equal(X[pairs[:, 0]], -X[pairs[:, 1]])
    cut = block_diag(h[:132,:132], h[132:,132:])

    def measure(v, H):
        z = X@v
        F = H@z+shift(z)[1]*z
        power = z@z
        mu = (z@F)/power
        defect = np.linalg.norm(F-mu*z)
        return dict(mu=float(mu), residual=float(defect), power=float(power))

    same = [.5]*4
    isolated = measure(same, cut)
    joined = measure(same, h)
    mismatch = measure([.5,.5,1/3,1/3], cut)
    assert isolated['residual'] < 1e-13 and abs(isolated['mu']-2)<1e-13
    assert abs(joined['residual']**2-8/3)<1e-13 and abs(joined['mu']-7/3)<1e-13
    assert abs(mismatch['residual']**2-12/13)<1e-13

    # Clear denominators in f(t*a)-f(a)=d and isolate the smaller root.
    t = Q(9,8)
    d = 2/t-2*t+Q(2,3)
    assert [x*56/d for x in (d*t, -d*(1+t)-(t-1), d)] == [63,-155,56]
    poly = lambda u: 63*u*u-155*u+56
    assert poly(Q(2,5))>0>poly(Q(1,2))
    a = (155-sqrt(155**2-4*63*56))/126
    b = float(t)*a
    v = [a,b,b,a]
    settled = measure(v, h)
    assert settled['residual']<1e-13
    equal = [sqrt((a*a+b*b)/2)]*4
    samePowerCut, samePowerJoined = measure(equal,cut), measure(equal,h)
    assert abs(samePowerCut['power']-settled['power'])<1e-13
    assert samePowerCut['residual']<1e-13 and samePowerJoined['residual']>1
    mu = settled['mu']
    z = X@v
    link = (h-cut)@z
    local = cut@z+(shift(z)[1]-mu)*z
    assert np.linalg.norm(local+link)<1e-13 and np.linalg.norm(link)>1
    flipped = measure([a,b,-b,-a], h)
    assert flipped['residual']>1

    # Odd perturbations (u,v,-v,-u) remain in a four-real-dimensional subspace.
    m, n = 2*t-Q(4,3), 2/t
    assert m*n<4 and (m+Q(10,9))*(n+Q(10,9))>4 and m>0
    M = np.array([[float(m),-2],[-2,float(n)]])
    r = np.array([a,b])
    P = M+np.diag(r/(1-r)**2)
    U = X[:,:2]-X[:,::-1][:,:2]
    V = block_diag(U,U)
    assert np.linalg.norm(tangent(z,mu)@V-V@block_diag(P,M))<1e-12
    growth = sqrt(np.linalg.eigvals(-M@P).max())
    return dict(isolated=isolated, joined=joined, mismatch=mismatch,
                samePowerCut=samePowerCut, samePowerJoined=samePowerJoined,
                settled=settled, amplitudes=v, linkNorm=float(np.linalg.norm(link)),
                cutAfterSettlement=measure(v,cut), flipped=flipped, growth=growth)


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2, allow_nan=False))
