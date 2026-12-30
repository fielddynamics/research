"""Independent vortex-plane and receiver checks. See VORTEX_ENERGY.md."""
import itertools
import numpy as np
import sympy as sp
from scipy.linalg import block_diag, eigh
from memory_audit import js, matrix
from mass_audit import matrices
from reference.gfd64.model import act, T, full, surface, chi, contacts
from swirl import loop, tail

H = full()
pairs = np.vstack([contacts, contacts+64])


def certificate():
    """Exact S3 covariance of paired ports and contact-plane anisotropy."""
    for perm in itertools.permutations([1, 2, 3]):
        p = (0,) + perm
        r = T[list(p)].T @ T // 4
        g = block_diag(act(p), act(p), 1, r)
        w = block_diag(g, g)
        assert np.array_equal(g.T@g, np.eye(132))
        cp = {tuple(sorted(t)) for t in pairs}
        assert cp == {tuple(sorted(t)) for t in g.argmax(0)[pairs]}
        for law in ['resolved', 'uniform']:
            for j in range(4):
                assert np.array_equal(w@matrix(j, law)@w.T, matrix(p[j], law))
    # Use swirl.py's polynomial projection. The seed columns represent
    # the real and imaginary parts up to factors 2 and 2/sqrt(3).
    x = sp.Symbol('x')
    f = sp.Poly(x**5-9*x**4+3*x**3+161*x**2-464*x+356, x)
    assert f.is_irreducible
    h = sp.Matrix(surface())
    q = sp.Poly(h.charpoly(x).as_expr(), x).sqf_part().exquo(f)
    seed = sp.zeros(64, 2)
    seed[4, 0], seed[8, 0], seed[12, 0] = 2, -1, -1
    seed[8, 1], seed[12, 1] = 1, -1
    u = sp.zeros(64, 2)
    for c in q.all_coeffs():
        u = h*u + c*seed
    v, a = sp.zeros(64, 2), 0
    for c in f.all_coeffs()[:-1]:
        a = a*x + c
        v = h*v + a*u
    witness = sum(v[i, 0]**2 - 3*v[i, 1]**2 for i in (36, 52))
    assert not sp.Poly(witness, x).rem(f).is_zero
    print('Port and contact covariance verified. Pair (36,52) anisotropic by exact remainder.')


def run():
    certificate()
    ev, basis = eigh(H)
    idx = abs(ev-1.41348327054)<1e-8
    u = basis[:, idx]
    v = u@(u[[68,72,76]].T@np.exp(2j*np.pi*np.arange(3)/3))
    v /= np.linalg.norm(v)
    x, y = np.sqrt(2)*v.real, np.sqrt(2)*v.imag
    np.testing.assert_allclose(np.stack([x,y])@np.stack([x,y]).T, np.eye(2), atol=1e-12)
    p = (ev[idx][0]-1)/4
    matched = np.r_[(np.sqrt(1-p)-np.sqrt(p))*chi, (np.sqrt(1-p)+np.sqrt(p))*chi, np.zeros(4)]/np.sqrt(48)
    a = np.column_stack([v, v.conj(), x, y, matched])
    raw = js("""
    const {Engine,dot}=require('./engine'),M=require('./mass')
    const m=M.periodic(),q=M.ground(m),u=q.u.slice(0,132),d=M.curvature(m,q)
    const p=(new Engine({seed:'whirl'}).measure().energy-1)/4
    const rows=['whirl','reverseWhirl','x','y','signed'].map(name=>{
      const e=name==='signed'?require('./selection').mixture(p):
         new Engine({seed:name==='reverseWhirl'?name:'whirl'})
      if(name==='x')e.y.fill(0)
      if(name==='y')e.x.fill(0)
      const n=Math.sqrt(e.measure().norm)
      for(const a of [e.x,e.y])for(let i=0;i<132;i++)a[i]/=n
      const rho=e.x.map((v,i)=>v*v+e.y[i]**2)
      let j2=0
      for(let i=0;i<132;i++)for(let j=i+1;j<132;j++)j2+=e.current(i,j)**2
      const r=[0,1,2,3].map(port=>{
        const b=new Engine({count:2,port,seed:'origin'})
        b.x.set(e.x);b.y.set(e.y);b.step(1)
        return b.measure().cells[1]
      })
      const c=new Engine({seed:'origin',g:1})
      c.x.set(e.x);c.y.set(e.y)
      const E=e.measure().energy
      return [E,e.ring(0,1,0),j2,dot(u,rho)**2/d,c.measure().energy-E,...r]
    })
    console.log(JSON.stringify([d,rows]))
    """)
    d, data = raw
    _, w = eigh(matrices('resolved')(1,np.zeros(3)).real)
    ground = w[:132,0]
    rng = np.random.default_rng(572)
    ab = rng.normal(size=(2,70))+1j*rng.normal(size=(2,70))
    ab /= np.linalg.norm(ab,axis=0)
    h = 2*(ab[0].conj()*ab[1]).imag
    z = np.column_stack([a, np.column_stack([x,y])@ab])
    current = -2*H[loop,tail,None]*(z[loop].conj()*z[tail]).imag
    J = current.sum(axis=0)
    np.testing.assert_allclose(J[5:],J[0]*h,atol=2e-12)
    i,j=np.triu_indices(132,1)
    J2=np.sum((-2*H[i,j,None]*(z[i].conj()*z[j]).imag)**2,axis=0)
    rho=abs(z)**2
    r=np.sqrt(rho[pairs].mean(axis=1))
    cost=4*(-np.log1p(-r)-r-r*r/2).sum(axis=0)
    assert np.all(cost[5:]>cost[0])
    pole=(ground@rho)**2/d
    np.testing.assert_allclose(pole[5:],pole[0],atol=1e-12)
    signal = np.zeros((4,z.shape[1]))
    for t in (.25, 2., 1.):
        for k in range(4):
            e,b=eigh(matrix(k,'resolved'))
            signal[k]=np.sum(abs((b[132:]*np.exp(-1j*t*e))@(b[:132].T@z))**2,axis=0)
        diff=(signal[1,2]-signal[1,3])/2
        np.testing.assert_allclose(signal[0,5:],signal[0,0],atol=1e-12)
        np.testing.assert_allclose(signal[1:,5:].mean(axis=0),signal[1,0],atol=1e-12)
        np.testing.assert_allclose(signal[1:,5:].var(axis=0),diff**2*(1-h*h)/2,atol=1e-14)
    E=(z.conj()*(H@z)).sum(axis=0).real
    assert np.ptp(E)<1e-11
    np.testing.assert_allclose(data,np.vstack([E,J,J2,pole,cost,signal])[:,:5].T,atol=4e-11,rtol=0)
    n=np.zeros(132,dtype=complex)
    n[pairs.ravel()]=(r[:,0]/(1-r[:,0])).repeat(2)*v[pairs.ravel()]
    escape=np.linalg.norm(n-u@(u.T@n))
    assert escape>1e-3
    print('Contact residual outside linear triplet',escape)
    print('E, J, summed J², density pole, barrier, ports 0 through 3 at t=1')
    for name,row in zip(('whirl','reverse','X','Y','signed'),data):
        print(name,*(f'{v:.9f}' for v in row))
    print('70 complex mixtures at three read times passed')


if __name__ == '__main__':
    run()
