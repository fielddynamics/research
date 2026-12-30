"""Exact mode/current certificates and live Engine trajectories for CORE_DYNAMICS.md."""
import json
from pathlib import Path
import subprocess

import numpy as np
import sympy as sp
from folded import H, F
from reference.gfd64.model import f, c, u, chi
from ranks import LOOP

h = (f == c)*(1+2*(u == f))
M = np.array([np.r_[v, s*v, np.zeros(4, int)]
              for s, v in ((1, chi), (-1, chi), (-1, h))]).T
norms = np.array([48, 48, 96])
U = M/np.sqrt(norms)


def certify():
    H2 = (2*H).astype(int)
    assert np.array_equal(H2, 2*H)
    assert np.array_equal(M.T @ M, np.diag(norms))
    assert np.array_equal(H2 @ M, M*[2, 10, 4])
    assert np.array_equal(M.T @ (M*np.repeat([1,-1,0], [64,64,4])[:, None]),
                          [[0,48,0],[48,0,0],[0,0,0]])
    for side, s in enumerate((1,-1)):
        for face in range(4):
            i = 64*side+(LOOP ^ (21*face))
            j = np.roll(i, -1)
            R = np.zeros_like(H2)
            R[i,j] = -H2[i,j]
            R -= R.T.copy()
            assert np.array_equal(M.T @ R @ M,
                                  np.array([[0,0,-s],[0,0,-1],[s,1,0]])*24)
    print('PASS exact energy 1,5,2 triple and signed currents for both chambers, four faces')
    ratio = sp.Symbol('ratio')
    theta = sp.Symbol('theta')
    trace = ratio*sp.cos(theta)+sp.sqrt(2)*(sp.cos(4*theta)-1)
    assert sp.solve(trace.subs(theta,sp.pi/4),ratio) == [4]
    taps = [sp.simplify(trace.subs({theta:n*sp.pi/4,ratio:4})/sp.sqrt(2)**n)
            for n in range(8)]
    assert taps == [4,0,0,-2,-1,-1,0,0]
    print('PASS symbolic silent slot 2 fixes ratio 4. Attenuated taps', taps)


def launch(a=1,b=1,d=4):
    return U @ np.array([a,b,-1j*d])/np.sqrt(a*a+b*b+d*d)


def run(z, times, g=0, tolerance=2e-11):
    code = r"""
    const {Engine}=require('./engine.js')
    const {x,y,times,g}=JSON.parse(require('fs').readFileSync(0,'utf8'))
    const e=new Engine({mode:'fine',count:1,g,omega:0})
    e.x.set(x); e.y.set(y); e.reference=e.measure()
    const samples=times.map(t=>{
      e.step(t-e.time)
      const {power,norm,energy}=e.measure()
      const loops=[0,1,2,3].map(face=>e.ring(0,0,face)-e.ring(0,1,face))
      return [power[0]-power[1],...loops,norm,energy,...e.x,...e.y]
    })
    process.stdout.write(JSON.stringify(samples))
    """
    request = dict(x=z.real.tolist(),y=z.imag.tolist(),times=times.tolist(),g=g)
    out = subprocess.check_output(['node','-e',code],input=json.dumps(request),
                                  text=True,cwd=Path(__file__).resolve().parent)
    rows = np.array(json.loads(out))
    np.testing.assert_allclose(rows[:,5:7],np.tile(rows[0,5:7],(len(times),1)),atol=tolerance,rtol=0)
    return rows[:,0], rows[:,1:5], rows[:,7:139]+1j*rows[:,139:]


def verify_preset():
    code = r"""
    const {Engine}=require('./engine.js')
    const e=new Engine({seed:'bbp'})
    process.stdout.write(JSON.stringify([Array.from(e.x),Array.from(e.y)]))
    """
    data = subprocess.check_output(['node','-e',code],cwd=Path(__file__).resolve().parent)
    x,y = np.array(json.loads(data))
    np.testing.assert_allclose(x+1j*y,launch(),atol=1e-15,rtol=0)
    print('PASS bbp engine preset matches all three signed eigenvectors')


def trajectory():
    slots = np.arange(17)*np.pi/4
    t = np.sort(np.r_[slots,.13,.37,2.09])
    for a,b,d in ((1,1,4),(2,1,4),(-3,2,8),(1,1,3),(1,1,0)):
        N = a*a+b*b+d*d
        D, J, z = run(launch(a,b,d),t)
        exact = (np.exp(-1j*np.outer(t,[1,5,2]))*[a,b,-1j*d]) @ U.T/np.sqrt(N)
        np.testing.assert_allclose(z,exact,atol=2e-12,rtol=0)
        np.testing.assert_allclose(D,2*a*b*np.cos(4*t)/N,atol=2e-12,rtol=0)
        Jexact = a*d*np.cos(t)/np.sqrt(2)/N
        np.testing.assert_allclose(J,np.tile(Jexact[:,None],(1,4)),atol=2e-12,rtol=0)
        trace = np.sqrt(2)*(2*J[:,0]+D-D[0])/D[0]
        expected = (d/b)*np.cos(t)+np.sqrt(2)*(np.cos(4*t)-1)
        np.testing.assert_allclose(trace,expected,atol=2e-11,rtol=0)
        taps = trace[np.searchsorted(t,slots)]/np.sqrt(2)**np.arange(len(slots))
        target = np.resize([4,0,0,-2,-1,-1,0,0],len(slots))/16.**(np.arange(len(slots))//8)
        if d == 4*b:
            np.testing.assert_allclose(taps,target,atol=2e-11,rtol=0)
        else:
            assert abs(taps[1]) > .49
    print('PASS live JS states, powers, currents and two turns. Ratio 3 leaves tap 2 = -1/2')
    D, J, _ = run(launch(),slots[:9],g=1)
    trace = np.sqrt(2)*(2*J[:,0]+D-D[0])/D[0]
    error = np.max(abs(trace-(4*np.cos(slots[:9])+np.sqrt(2)*(np.cos(4*slots[:9])-1))))
    assert error > 1e-5
    print(f'CONTROL g=1. Maximum normalized trace drift over one turn {error:.8g}')


def controls():
    # Odd, permutation-invariant, base-only states have only two orbit values.
    P = ((f == c) & (u == f)).astype(int)
    Q = ((f == c) & (u != f)).astype(int)
    V = np.array([np.r_[w,-w,np.zeros(4,int)] for w in (P,Q)]).T
    assert np.array_equal(H @ V, V @ [[3,-3],[-1,5]])
    assert np.array_equal(V @ [3,1],M[:,2])
    v = V @ [1,-1]
    assert v @ v == 32 and np.array_equal(H @ v,6*v)
    t = np.arange(9)*np.pi/4
    D, J, _ = run((U[:,0]+U[:,1]-4j*v/np.sqrt(32))/np.sqrt(18),t)
    np.testing.assert_allclose(2*np.sqrt(2)*J[:,0]/D[0],-4*np.sqrt(3)*np.cos(5*t),
                               atol=2e-11,rtol=0)
    # Initial state of Engine's transfer preset, with the barrier enabled.
    _, J, z = run(np.r_[np.zeros(64),chi/2,np.zeros(4)],t,g=1,tolerance=1e-7)
    residual = z-(z @ U[:,:2]) @ U[:,:2].T
    assert np.max(abs(residual))+np.max(abs(J)) < 2e-11
    print('PASS wrong auxiliary gives gap 5. Nonlinear transfer alone never feeds the base')


def folded():
    t = np.arange(9)*np.pi/16
    D, J, z = run(F[:,0].astype(complex),t)
    assert np.max(abs(D))+np.max(abs(J)) < 1e-12
    p = abs(z @ F[:,0])**2
    dp = 2*np.real((z @ F[:,0]).conj()*(-1j*(z @ (H @ F[:,0]))))
    C = (8*p-5)/3
    np.testing.assert_allclose(C+2*dp/3,np.cos(4*t)-np.sin(4*t),atol=2e-12,rtol=0)
    trace = 4*C-8*np.sqrt(2)*C*C*(1-C*C)
    np.testing.assert_allclose(trace,4*np.cos(4*t)+np.sqrt(2)*(np.cos(16*t)-1),atol=2e-11,rtol=0)
    print('PASS live folded quadratures and nonlinear read on a fourfold faster sampling grid')


if __name__ == '__main__':
    certify()
    verify_preset()
    trajectory()
    controls()
    folded()
