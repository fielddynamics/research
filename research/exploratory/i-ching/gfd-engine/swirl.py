"""Independent TIME-face vortex certificate. See SWIRL.md."""
import json
from pathlib import Path
import subprocess
import numpy as np
import sympy as sp
from scipy.optimize import brentq
from reference.gfd64.model import full, surface, chi

H = full()
loop = np.array([4, 6, 3, 9, 8, 11, 1, 14, 12, 13, 2, 7]) + 64
tail = np.roll(loop, -1)


def exact():
    """Polynomial eigenvector at a real root. Test edge signs over rational bounds."""
    x = sp.Symbol('x')
    f = sp.Poly(x**5-9*x**4+3*x**3+161*x**2-464*x+356, x)
    lo, hi = sp.Rational(14134832705, 10**10), sp.Rational(14134832706, 10**10)
    assert f.count_roots(lo, hi) == 1
    lo, hi = f.refine_root(lo, hi, eps=sp.Rational(1, 10**35))
    h = sp.Matrix(surface(1))
    poly = sp.Poly(h.charpoly(x).as_expr(), x)
    assert poly.rem(f**3).is_zero and not poly.rem(f**4).is_zero
    q = poly.sqf_part().exquo(f)
    # Seed 1, exp(2pi i /3), exp(-2pi i /3) with real, imaginary
    # columns scaled by 2 and 2/sqrt(3), respectively.
    seed = sp.zeros(64, 2)
    seed[4, 0], seed[8, 0], seed[12, 0] = 2, -1, -1
    seed[8, 1], seed[12, 1] = 1, -1
    u = sp.zeros(64, 2)
    for a in q.all_coeffs():
        u = h*u+a*seed
    # Apply (f(h)-f(x))/(h-x) by polynomial divided differences.
    v, a = sp.zeros(64, 2), 0
    for k in f.all_coeffs()[:-1]:
        a = x*a+k
        v = h*v+a*u
    fullv = v.col_join(v).col_join(sp.zeros(4, 2))
    def red(t):
        return sp.Poly(t, x).rem(f)
    for t in (sp.Matrix((2*H).astype(int))-2*x*sp.eye(132))*fullv:
        assert red(t).is_zero
    assert all(red(t).is_zero for t in fullv[64, :])
    assert all(red(t).is_zero for t in sp.Matrix(chi).T*v)
    def positive(t):
        low, high = 0, 0
        for k in red(t).all_coeffs():
            low, high = min(low*lo, low*hi)+k, max(high*lo, high*hi)+k
        return low > 0
    for i, j in zip(loop, tail):
        a, b = fullv[int(i), :]
        c, d = fullv[int(j), :]
        assert H[i, j] < 0 and positive(a*d-b*c) and positive(a*c+3*b*d)
    # Three repeats, each spans +120 degrees modulo a turn, with four
    # increments strictly between zero and a quarter-turn.
    for i, j in zip(loop, np.roll(loop, -4)):
        a, b = fullv[int(i), :]
        c, d = fullv[int(j), :]
        assert red(2*c+a+3*b).is_zero and red(2*d-a+b).is_zero
    print('Exact nonzero loop amplitudes, central node, 12 positive currents, winding +1')


def read(z):
    c = z[loop].conj()*z[tail]
    currents = -2*H[loop, tail]*c.imag
    assert min(abs(c)) > 1e-6
    return np.angle(c).sum()/(2*np.pi), currents.sum(), (currents > 0).sum()


def check():
    exact()
    vals, vec = np.linalg.eigh(H)
    u = vec[:, np.abs(vals-1.41348327054)<1e-9]
    assert u.shape == (132, 3)
    z = u @ (u[[68, 72, 76]].T @ np.exp(2j*np.pi*np.arange(3)/3))
    z /= np.linalg.norm(z)
    assert np.linalg.norm(H@z-1.41348327054*z) < 1e-10
    assert np.linalg.norm((H*(z.conj()[:, None]*z).imag).sum(axis=1)) < 1e-12
    transient = vec @ (np.exp(-2.9j*vals)*vec[91])
    pulse = vec @ (np.exp(-7.6j*vals)*vec[116])
    assert chi[52]==-1
    assert read(vec @ (np.exp(-7.7j*vals)*vec[116]))[2] == 11
    currents = -2*H[loop,tail]*(pulse[loop].conj()*pulse[tail]).imag
    assert min(currents)>0.00217 and abs(pulse[64])**2>.005
    def edges(ts):
        q = (vec[loop]*vec[116])@np.exp(-1j*np.outer(vals, ts))
        return -2*H[loop,tail,None]*(q.conj()*np.roll(q, -1, axis=0)).imag
    left, right = [brentq(lambda t: edges([t]).min(), a, b)
                   for a, b in [(7.47, 7.48), (7.64, 7.65)]]
    mesh = np.linspace(left+1e-6, right-1e-6, 20001)
    bound = 4*(np.linalg.norm(H@H[:,116])+np.linalg.norm(H[:,116])**2)
    assert edges(mesh).min() > bound*(mesh[1]-mesh[0])**2/8 + 1e-9
    assert np.all(edges([left-1e-6,right+1e-6]).min(axis=0) < -1e-9)
    print(f'All forward near 7.6 from {left:.10f} to {right:.10f}')
    script = """
const {Engine}=require('./engine')
const a=['whirl','reverseWhirl','tile230','tile102'].map(seed=>{
  const e=new Engine({seed})
  e.step(seed==='tile102'?7.6:2.9)
  return [[...e.x],[...e.y],e.ring(0,1,0)]
})
console.log(JSON.stringify(a))
"""
    data = subprocess.check_output(['node', '-e', script], cwd=Path(__file__).parent)
    for (a,b,current),s,targets in zip(json.loads(data), (z,z.conj(),transient,pulse),
                                        [(1,12),(-1,0),(2,8),(3,12)], strict=True):
        js = np.array(a)+1j*np.array(b)
        w, j, n = read(s)
        assert np.linalg.norm(js-s*np.vdot(s, js)) < 1e-10
        assert abs(np.linalg.norm(js)-1) < 1e-10
        assert abs(j-current)<1e-10 and abs(w-targets[0])<1e-10 and n==targets[1]
        print(f'Winding {w:+.0f}   J {j:+.12f}   positive edges {n}/12')
    print('Stationary conjugates and transient tile launches match live solver')


if __name__ == '__main__':
    check()
