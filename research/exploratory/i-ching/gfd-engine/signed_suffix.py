"""Certify the Pascal suffix and orientation-dependent parent response. No fitting."""
from itertools import product
from pathlib import Path
import subprocess
import json
import os
os.environ['OPENBLAS_NUM_THREADS'] = '1'
import numpy as np
import sympy as sp
from reference.gfd64.model import full, grid, chi, f, index, parity, T

ROOT = Path(__file__).resolve().parent
D = range(4)
H4 = np.column_stack([np.ones(4, int), T])
X = np.array([[parity((i,j,k,a)) for a in D] for i,j,k in grid])
tiles = [index[i^j^k,i,j] for i,j,k in grid]
U = np.column_stack([chi*(f==a) for a in D])
assert np.array_equal(U[tiles], X)
tri = np.array([[sum(parity((i,j,t,l)) for l in D) for t in D]
                for i,j in product(D, repeat=2)])
A = (2*full()).astype(int)
assert np.array_equal(A, 2*full())
P2 = np.zeros((36,132), int)
P2[:32,:128] = np.kron(np.eye(32, dtype=int), np.ones((1,4), int))
P2[32:,128:] = 2*np.eye(4, dtype=int)
J = np.ones((4,4), int)
B = 4*np.eye(4,dtype=int)-J
r = sp.symbols('r')


def suffix():
    for m in range(6):
        state = np.zeros((4,)*(3+m), int)
        for p, t in zip(*np.nonzero(X)):
            state[grid[p]+(t,)*m] = X[p,t]
        # Integer Walsh transform without the denominator 2**(3+m).
        for axis in range(3+m):
            state = np.moveaxis(np.tensordot(H4, state, axes=(1,axis)),0,axis)
        tau = np.zeros(4**m, int)
        for j in range(m):
            tau ^= (np.arange(4**m) >> (2*j)) & 3
        out = state.reshape(64,-1)
        assert np.array_equal(out,-16*X[:,tau])
        if m:
            assert np.all(np.bincount(tau)==4**(m-1))
            assert np.array_equal(out@out.T, 256*4**(m-1)*X@X.T)
    print('PASS depth 3 through 8, exact Walsh amplitudes and reduced densities')


def chambers(sign):
    return np.vstack([U,sign*U,np.zeros((4,4),int)])


def exact(sign):
    V = chambers(sign)
    G = np.vstack([tri,sign*tri,np.zeros((4,4),int)])
    assert np.array_equal(V.T@V,12*np.eye(4,dtype=int))
    assert np.array_equal(G.T@G,4*B)
    assert np.array_equal(A@V@J, 2*(3-2*sign)*V@J)
    if sign==-1:
        Q = sp.Poly(r**6-10*r**5+12*r**4+166*r**3-665*r**2+844*r-284,r)
        N = (r-5)*(r-4)*(r-3)**2
    else:
        L = sp.Poly(r**5-9*r**4+3*r**3+161*r**2-464*r+356,r)
        Q = L*sp.Poly(r-5,r)
        N = (r-5)*(r-4)*(r-3)*(r+1)
    assert Q.eval(2) and Q.eval(6) and Q.gcd(Q.diff()).degree()==0
    blocks = [V]
    for _ in range(6):
        w = A@blocks[-1]
        assert not np.any(w%2)
        blocks.append(w//2)
    assert not np.any(sum(int(Q.nth(j))*v@B for j,v in enumerate(blocks)))
    # Independent 3-channel, 6-step Krylov witness.
    basis = sp.Matrix(np.hstack([v[:,:3]-v[:,3:] for v in blocks[:6]]))
    assert (basis.T*basis).det() != 0
    # Numerator formed from Q times the Laurent series of the parent resolvent.
    moments = []
    for v in blocks[:6]:
        y = P2@v
        a = int(y[G==1][0])//2
        assert np.array_equal(y,2*a*G)
        moments.append(a)
    numerator = sum(moments[k]*Q.nth(j)*r**(j-k-1)
                    for j in range(1,7) for k in range(j))
    assert sp.expand(numerator-N)==0
    if sign==1:
        # L(H)/L(5) is the energy-5 projector on the contrast space.
        raw = sum(int(L.nth(j))*v@B for j,v in enumerate(blocks[:6]))
        assert np.array_equal(A@raw,10*raw)
        assert not np.any(P2@raw)
        assert np.array_equal(12*(raw.T@raw),int(L.eval(5))**2*((V@B).T@(V@B)))
    print('PASS chamber sign', sign, '18 transverse dimensions, moments', moments,
          'transfer', sp.factor(N/Q.as_expr()))
    return G,Q,N


DRIVER = """
const {Engine}=require('./engine'),{project}=require('./memory')
const {launches,times}=JSON.parse(require('fs').readFileSync(0,'utf8'))
const values=launches.map(v=>{
  const e=new Engine({mode:'fine',count:1,g:0,omega:0})
  e.x.set(v);e.y.fill(0);e.reference=e.measure()
  return times.map(t=>{
    if(t>0)e.step(t-e.time)
    const p=project(e)
    return [[...p.x],[...p.y]]
  })
})
console.log(JSON.stringify(values))
"""


def numerical(sign, G, Q, N):
    # Apply scalar residues to six different unit input vectors.
    vectors = np.vstack([np.eye(4),[1,1,1,1],[0,1,-1,0]])
    vectors /= np.linalg.norm(vectors,axis=1)[:,None]
    launches = (vectors@chambers(sign).T)/np.sqrt(12)
    times = np.linspace(0,4,81)
    request = json.dumps(dict(launches=launches.tolist(),times=times.tolist()))
    out = np.array(json.loads(subprocess.check_output(
        ['node','-e',DRIVER],cwd=ROOT,input=request.encode())))
    actual = out[:,:,0]+1j*out[:,:,1]
    F = np.zeros(len(times),complex)
    for a in Q.nroots(n=30):
        F += float(N.subs(r,a)/Q.diff().eval(a))*np.exp(-1j*float(a)*times)
    expected = (vectors@G.T)[:,None,:]*F[None,:,None]/np.sqrt(12)
    err = np.linalg.norm(actual-expected,axis=2).max()
    assert err < 1e-10
    probs = np.linalg.norm(actual,axis=2)**2
    assert np.max(abs(probs[:4]-abs(F)**2)) < 1e-10
    assert np.max(abs(probs[4])) < 1e-20
    assert np.max(abs(probs[5]-4*abs(F)**2/3)) < 1e-10
    print('PASS native JS, sign',sign,'6 launches × 81 times, max parent norm error',
          f'{err:.3g}', 'face power at t=1',f'{probs[0,20]:.9f}')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    suffix()
    for sign in (-1,1):
        numerical(sign,*exact(sign))
