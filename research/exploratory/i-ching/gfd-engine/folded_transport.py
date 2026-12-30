"""Single resolved bond. Exact angular selection, weak coupling and native trajectories."""
import os
os.environ['OPENBLAS_NUM_THREADS'] = '1'
import json
import subprocess
import numpy as np
import sympy as sp
from scipy.linalg import eigh

from folded import G, F, H
from port_spectrum import native, integral, eigenspace, ROOT
from ranks import LOOP

# Coordinates in G. The last pair spans the marked transverse doublet.
BASIS = sp.Matrix.hstack(*(sp.Matrix(q) for q in [
    [1,1,1,1], [3,-1,-1,-1], [0,2,-1,-1], [0,0,1,-1]]))
TWO = integral(native(2,'resolved'))
BOND = TWO[132:,:132]
PINS = [0,sp.Rational(4,13),sp.Rational(8,11),sp.Rational(8,11)]
RATES = [sp.Rational(1,12),sp.Rational(13,48),sp.Rational(11,288),sp.Rational(11,288)]


def exact():
    assert not np.any(integral(native(2,'uniform'))[132:,:132] @ G)
    # The reflection fixing port 0 maps the two windings into each other.
    from reference.gfd64.model import grid, index
    perm = [0,1,3,2]
    tiles = np.array([index[tuple(perm[i] for i in row)] for row in grid])
    swap = np.r_[tiles,64+tiles,[128,129,131,130]]
    assert np.array_equal(G[swap],-G[:,perm])
    assert any(
        np.array_equal(swap[LOOP],np.roll(LOOP[::-1],i)) for i in range(12))
    both=np.r_[swap,132+swap]
    assert not (TWO[both,:][:,both]-TWO).nnz
    X = sp.Matrix(G)*BASIS
    gram = X.T*X
    T = sp.Matrix(BOND.toarray())/36
    U = T*X
    V = eigenspace(5)
    from reference.gfd64.model import chi
    s = sp.Matrix(np.r_[chi,chi,np.zeros(4,dtype=int)])
    assert X[:,0] == 2*s
    D = V*(V.T*V).inv()*V.T
    assert (s.T*T*s)[0] / s.dot(s) == RATES[0]
    # Prove the resonant kernel sits inside the exact port kernel.
    L = D*T*V
    Z = V*sp.Matrix.hstack(*L.nullspace())
    assert Z.cols==3 and T*Z==sp.zeros(132,3)
    frozen = Z*(Z.T*Z).inv()*Z.T
    assert X.T*frozen*X == gram*sp.diag(*PINS)
    for j in range(1,4):
        x = X[:,j]
        assert D*x==x
        # (D T D)^* (D T D) on the source eigenspace.
        assert D*T.T*D*T*x == RATES[j]**2*(x-frozen*x)
    # Immediate power transfers.
    g = np.array(BOND@G)
    p = g[:128].reshape(32,4,4).sum(axis=1)
    assert not np.any(g[128:])
    assert np.array_equal(g.T@g, np.diag([13824,480,480,480]) -
                          160*np.outer([0,1,1,1],[0,1,1,1]))
    assert np.array_equal(G.T@g, np.diag([576,24,24,24]) -
                          8*np.outer([0,1,1,1],[0,1,1,1]))
    assert np.array_equal(p.T@p, np.diag([0,768,768,768]) -
                          256*np.outer([0,1,1,1],[0,1,1,1]))
    assert (U.T*U)[2:,2:]==gram[2:,2:]*sp.Rational(5,864)
    assert X.T*X == sp.diag(192,768,384,128)
    # Taylor coefficients of the actual receiver TetA TIME loop.
    raw = np.vstack([G,np.zeros_like(G)])
    derivatives=[]
    for j in range(4):
        v = sp.Matrix(raw[132:,:])*BASIS
        derivatives.append((v[:,2]+sp.I*sp.sqrt(3)*v[:,3])*(-sp.I)**j / (36**j*sp.factorial(j)))
        raw=TWO@raw
    for n,expected in [(2,0),(3,0),(4,-5*sp.sqrt(3)/1296)]:
        coefficient = sum(-2*int(H[i,j])*sp.im(sp.conjugate(derivatives[k][i])*derivatives[n-k][j])
                          for i,j in zip(LOOP,np.roll(LOOP,-1)) for k in range(1,n))/768
        assert sp.simplify(coefficient-expected)==0
    print('PASS exact port kernel, frozen fractions', PINS, 'resonant rates', RATES)
    print('PASS immediate transfer forms and receiver A0 current coefficient -5 sqrt(3)/1296')


def compare():
    driver = """
    const {Engine}=require('./engine')
    const {times,x,y}=JSON.parse(require('fs').readFileSync(0,'utf8'))
    const output=[]
    for(const sign of [1,-1]){
      const e=new Engine({count:2,port:0,interface:'resolved',kappa:1,g:0,omega:0})
      e.x.fill(0);e.y.fill(0);e.x.set(x);e.y.set(y.map(a=>sign*a))
      output.push(times.map(t=>{
        e.step(t-e.time)
        return [[...e.x],[...e.y],e.ring(1,0,0)]
      }))
    }
    console.log(JSON.stringify(output))
    """
    q = np.exp(2j*np.pi/3)
    x = F @ np.array([0,1,q,q*q]) / np.sqrt(3)
    times=np.array([.1,.5,1,5,10,25,50])
    req=json.dumps(dict(times=times.tolist(),x=x.real.tolist(),y=x.imag.tolist()))
    results=json.loads(subprocess.check_output(['node','-e',driver],cwd=ROOT,input=req.encode()))
    E,V=eigh(TWO.toarray()/36)
    data=[]
    for state,obs in zip((x,x.conj()),results):
        pred=(np.exp(-1j*np.outer(times,E))*(V[:132].T@state))@V.T
        z=np.array([np.array(a)+1j*np.array(b) for a,b,_ in obs])
        assert np.max(np.linalg.norm(pred-z,axis=1))<1e-10
        r=z[:,132:]
        power=np.sum(abs(r)**2,axis=1)
        assert np.max(power)<3/11
        j=np.array([v[2] for v in obs])
        data.append([power,j])
    np.testing.assert_allclose(data[0][0],data[1][0],atol=1e-11,rtol=0)
    np.testing.assert_allclose(data[0][1],-data[1][1],atol=1e-11,rtol=0)
    print('PASS engine and independent full pair solve. Time, received power, receiver A0 current')
    for t,p,j in zip(times,*data[0]):
        print(f'{t:g} {p:.10g} {j:.10g}')


def weak():
    initial=G@np.array(BASIS[:,:3],float)
    initial/=np.linalg.norm(initial,axis=0)
    for k in [1,.25,.1,.025]:
        E,V=eigh(native(2,'resolved',k).toarray())
        line=[]
        for i in range(3):
            t=np.pi/(2*k*float(RATES[i]))
            z=V[132:]@(np.exp(-1j*t*E)*(V[:132].T@initial[:,i]))
            p=np.vdot(z,z).real
            line.append(p)
            assert p<=1-float(PINS[i])+1e-10
            if k==.025:
                assert abs(p-1+float(PINS[i]))<5e-4
        print('First weak-limit maximum, kappa',k,'powers',*map('{:.9f}'.format,line))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Use assertions')
    exact()
    compare()
    weak()
