"""Exact identities and numerical controls for the conditional AQUAL theorem."""
import numpy as np
import sympy as sp
from scipy.linalg import expm
from scipy.optimize import brentq
from verify_currents import S, model, currents, spinor


def exact():
    I = sp.eye(3)
    T = S / 2
    P = sp.eye(4) - sp.ones(4)/4
    assert T.T*T == I and T*T.T == P
    a, b, c = sp.symbols('a b c', real=True)
    h = sp.Matrix([a,b,c])
    N = sp.Matrix.hstack(*(h.cross(e) for e in I.columnspace()))
    norm = h.dot(h)
    assert N*N == h*h.T-norm*I and N*h == sp.zeros(3,1)
    # Homogeneous identities before setting the norm to one.
    A = T*N*T.T
    Q = T*h*h.T*T.T
    assert (A*A-Q+norm*P).expand() == sp.zeros(4) and (A*Q).expand() == sp.zeros(4)
    for sign in (-1, 1):
        B = (A+sign*Q)*T
        assert (B.T*B-norm*I-(norm-1)*h*h.T).expand() == sp.zeros(3)
        assert sp.expand((T.T*B).det()-sign*norm**2) == 0
    print('Frame, transverse null, two completions and determinants verified.')

    n = sp.ones(3,1)/sp.sqrt(3)
    p = sp.Matrix(sp.symbols('p1:4', real=True))
    z = n.dot(p)
    transverse = n.cross(p)
    rotated = transverse+n*z
    zonal = z*(5*z**2-3*p.dot(p))/(6*sp.sqrt(3))
    assert sp.expand(sp.prod(rotated)-sp.prod(transverse)-zonal) == 0
    assert sp.prod(n.cross(n)) == 0 and sp.simplify(sp.prod(n)-1/(3*sp.sqrt(3))) == 0
    assert sp.expand(sum(sp.diff(sp.prod(rotated),v,2) for v in p)) == 0
    print('Projected and rotated cubics differ exactly by the zonal harmonic.')

    r, t = sp.symbols('r t', positive=True)
    W = -t-sp.log(1-t)
    L = r-sp.log(1+r)
    mu = r/(1+r)
    assert sp.simplify(sp.diff(W,t).subs(t,mu)-r) == 0
    assert sp.simplify((r*mu-W.subs(t,mu)-L).expand(log=True)) == 0
    assert sp.simplify(sp.diff(r**2/2-L,r)-r*mu) == 0
    assert sp.simplify(sp.diff(r*mu,r)-r*(r+2)/(1+r)**2) == 0
    assert sp.simplify(sp.diff(W,t,2)-(1-t)**-2) == 0
    q = (sp.sqrt(1+4*r)-1)/2
    assert sp.simplify(q+q*q-r) == 0
    assert sp.simplify(r*(q/r)**2-(1-q/r)) == 0
    print('Vacancy conjugate, energy, tangent and unbounded branch verified.')

    # Rebuild the full stationary triplet with rational graph weights.
    H = sp.Matrix(model.H).applyfunc(lambda x: sp.Rational(str(x)))
    V = sp.Matrix(model.V).applyfunc(lambda x: sp.Rational(str(x)))
    modes = sp.zeros(33,3)
    for (_,i,j), k in model.outer.items():
        modes[k,:] = S.row(i)/3 + S.row(j)
    for (_,i), k in model.inner.items():
        modes[k,:] = -4*S.row(i)/15
    gram = (modes.T*modes)[0,0]
    assert modes.T*modes == gram*I and H*modes == sp.Rational(11,10)*modes
    assert modes[24:32,:].T*modes[24:32,:] == gram*sp.Rational(2,77)*I
    assert modes.T*V*modes == 2*gram*sp.Rational(59,308)*I
    # V takes the ray out of the spatial triplet for every polarization.
    residual = V*modes-2*sp.Rational(59,308)*modes
    leakage = (residual.T*residual)[0,0]/gram
    assert residual.T*residual == gram*leakage*I and leakage > 0
    print('Exact 33-site triplet, occupation 2/77, overlap 59/308.')
    print('Squared transverse leakage per unit squared gain change:',leakage)


def numeric():
    T = model.S/2
    rng = np.random.default_rng(20261213)
    max_error = 0.
    trials = 0
    for axis in ([1,1,1],[0,0,1],[1,2,3],[-1,-1,-1]):
        n = np.array(axis)/np.linalg.norm(axis)
        state = model.embed(spinor(n))@model.X
        state /= np.linalg.norm(state)
        J = currents(state)
        A = -77*J
        B = (A+T@np.outer(n,n)@T.T)@T
        np.testing.assert_allclose(expm(-77*np.pi/2*J)@T,B,atol=1e-13)
        np.testing.assert_allclose(A@T@n,0.,atol=1e-14)
        for r in (1e-4, .2, 1., 4., 100.):
            psi = np.sqrt(r)*state
            overlap = np.vdot(psi, model.V@psi).real/2
            np.testing.assert_allclose(model.gain(overlap)/2,r/(1+r))
            drift = model.rhs(psi)+1.1j*psi
            assert (np.linalg.norm(drift)<1e-12) == (r==1.)
            # An admissible alternate cost W+b^4 changes the settlement.
            alt = brentq(lambda w:w/(1-w)+4*w**3-r,0.,1.-1e-14,xtol=1e-16)
            assert alt < r/(1+r)
            for angle in (0., .37, np.pi/2, np.pi):
                F = expm(-77*angle*J)@T
                np.testing.assert_allclose(F.T@F,np.eye(3),atol=1e-13)
                for direction in (n, *rng.normal(size=(9,3))):
                    x = r*direction/np.linalg.norm(direction)
                    y = F@x
                    s = np.linalg.norm(y)
                    # Compute minimizer by independent inversion of W' and test flux.
                    mag = brentq(lambda w:w/(1-w)-s,0.,1.-1e-14,xtol=1e-16)
                    flux = x-F.T@(mag*y/s)
                    err = np.linalg.norm(flux-x*r/(1+r))
                    max_error = max(max_error,err)
                    assert err<1e-12
                    tangent = np.eye(3)-F.T@(T@T.T/(1+s)-np.outer(y,y)/(s*(1+s)**2))@F
                    np.testing.assert_allclose(np.linalg.eigvalsh(tangent),
                        [r/(1+r)]*2+[r*(2+r)/(1+r)**2],atol=1e-13)
                    trials += 1
    print(trials,'static flux and tangent checks. Max flux error',max_error)
    print('Alternate cost and off-stationary scaling controls passed.')


if __name__ == '__main__':
    exact()
    numeric()
