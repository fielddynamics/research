"""Offline exact area and dynamics tests for the resolved interface.

Run python -B interface_audit.py with the same dependencies as audit_physics.py.
"""
import json
import subprocess
from fractions import Fraction
from itertools import permutations, product

from audit_physics import A, D, ROOT, cell, chi, close, pairs, state
import numpy as np
from scipy import sparse
from scipy.integrate import solve_ivp
from scipy.sparse.linalg import expm_multiply

# Integer barycentric coordinates on the source triangle. Twelve units cover
# both the 1/4 child grid and the 2/3 translation under midpoint inversion.
UNIT = 12
CORNERS = UNIT*np.eye(3, dtype=int)
W9 = np.array([[0,2,2,1], [2,0,2,1], [2,2,0,1], [1,1,1,6]])
# Exact centroids, scaled by three, of all 144 unit triangles.
CENTROIDS = np.array([(3*x+r, 3*y+r)
                      for r in (1,2) for x in range(UNIT) for y in range(UNIT)
                      if x+y+r <= UNIT])
assert len(CENTROIDS)==144


def sub(t, k):
    """Three corner triangles, then the inverted middle triangle."""
    return (t+t[k])//2 if k < 3 else (t.sum(0)-t)//2


def contains(t):
    """Test each centroid by orientation against all three edges in the x,y chart."""
    p = 3*t[:, :2]
    dx, dy = (np.roll(p,-1,axis=0)-p).T
    z = CENTROIDS[:,None,:]-p
    turn = dx*z[:,:,1]-dy*z[:,:,0]
    assert np.all(turn != 0)
    return np.all(turn>0,axis=1) | np.all(turn<0,axis=1)


def overlap(tiles):
    # All tile boundaries follow this grid, so centroid classification gives
    # the exact integer count. No clipping or numerical quadrature is needed.
    src = np.array([contains(t) for t in tiles],dtype=int)
    dst = np.array([contains(8-t) for t in tiles],dtype=int)
    assert np.all(src.sum(0)==1)
    assert np.all(src.sum(1)*len(tiles)==144)
    return src@dst.T


def labels(i):
    return [j for j in D if j != i]+[i]


def slots(i):
    return list(product(labels(i), D))


def sections(i, swap=True):
    """Index each section tile by its sender's physical face and child."""
    order = labels(i)
    result = []
    for j, u in slots(i):
        parent = sub(CORNERS, order.index(j))
        # Holding the shared base edge pointwise fixes both remaining labels.
        v = u^i^j if swap or u in (i, j) else u
        result.append(sub(parent, order.index(v)))
    return result


def addresses(i, side):
    return np.array([64*(side^(j==i))+16*j+4*i+u for j,u in slots(i)])


def determinant(m):
    """Exact Gaussian elimination for the nonzero principal minor."""
    a = np.array([[Fraction(int(v)) for v in row] for row in m], dtype=object)
    value = 1
    for k in range(len(a)):
        p = next(j for j in range(k, len(a)) if a[j,k])
        if p != k:
            a[[p,k]] = a[[k,p]]
            value *= -1
        value *= a[k,k]
        a[k] /= a[k,k]
        a[k+1:] -= a[k+1:, [k]] * a[k]
    return value


def exact():
    assert overlap([CORNERS])[0,0] == 96
    assert np.array_equal(overlap([sub(CORNERS,k) for k in D]), 4*W9)
    kernels, alternatives = [], []
    for i in D:
        m = overlap(sections(i))
        assert np.array_equal(m, m.T) and m.sum() == 96
        assert np.array_equal(m.reshape(4,4,4,4).sum((1,3)), 4*W9)
        assert np.count_nonzero(m) == 49
        keep = m.any(axis=1)
        assert sum(keep) == 13 and determinant(m[np.ix_(keep,keep)]) == 10201788
        alternate = overlap(sections(i, False))
        assert np.count_nonzero(m-alternate) == 36
        assert abs(m-alternate).max() == 6
        assert np.array_equal(alternate.reshape(4,4,4,4).sum((1,3)), 4*W9)
        assert np.array_equal(np.sort(m.ravel()), np.sort(alternate.ravel()))
        # Signed chamber load has exact zero parent means on the port.
        witness = chi[addresses(i,0)%64]
        assert not witness.reshape(4,4).sum(1).any()
        assert np.array_equal(m@witness, -6*witness)
        kernels.append(m)
        alternatives.append(alternate)
        for k in D:
            if k!=i:
                bridge = m[12+i]-m[12+k]
                assert bridge@bridge == 34
    assert kernels[0][2,5] == 6 and alternatives[0][2,5] == 0
    assert kernels[0][2,10] == 0 and alternatives[0][2,10] == 6
    for p in permutations(D):
        for i in D:
            q = [slots(p[i]).index((p[j], p[u])) for j,u in slots(i)]
            for family in [kernels, alternatives]:
                assert np.array_equal(family[i], family[p[i]][np.ix_(q,q)])
    print('PASS exact 2/3 overlap, parent compression, rank 13, 49 links, 24 symmetries')
    return kernels


def geometry(i, nodes):
    """Compare physical triangles after unfolding against the section coordinates."""
    labels3 = labels(i)[:3]
    s = A[i]
    b = {j:(s+A[j])//2 for j in labels3}
    q8 = 5*s+3*A[labels3]
    assert np.all(q8@s == 12)
    assert np.array_equal(q8, 2*s+6*np.array(list(b.values())))
    # Refold the planar section into the actual 3D lateral and base faces.
    # A lateral's apex has barycentric coordinate 1 at j, the hinge has 1/2.
    def fold12(j, t):
        flat = -t@A[labels3]
        if j==i:
            return flat
        apex12 = 2*t[:,labels3.index(j)]-12
        return flat+np.outer(apex12,s+A[j])
    for t, (j,u) in enumerate(slots(i)):
        src = np.array(nodes[addresses(i,0)[t]]['tri'])
        dst = np.array(nodes[addresses(i,1)[t]]['tri'])
        close(src, -dst, 0)
        folded = fold12(j,sections(i)[t])
        assert set(map(tuple,12*src)) == set(map(tuple,folded))
    for j in labels3:
        k,l = [a for a in labels3 if a!=j]
        assert np.array_equal(b[k]+b[l]-b[j],-A[j])
        # Both sides of the hinge must agree at the endpoints and midpoint.
        a,d = [CORNERS[labels3.index(v)] for v in (k,l)]
        e = CORNERS[labels3.index(j)]
        edge = np.array([(e+a)//2, (2*e+a+d)//4, (e+d)//2])
        close(fold12(j,edge),fold12(i,edge),0)
        close(fold12(j,edge),12*np.array([b[l],(b[k]+b[l])/2,b[k]]),0)
        # Three separate section corners refold to a single physical apex.
        close(fold12(j,e[None])[0],12*s,0)


DRIVER = r"""
const {Engine}=require('./engine')
const {cfg,x,y,times}=JSON.parse(require('fs').readFileSync(0,'utf8'))
const e=new Engine(cfg)
e.x.set(x)
e.y.set(y)
const {ptr,j,v}=e.H
const out={H:[[...v],[...j],[...ptr]],nodes:e.local.nodes,links:e.interfaces,
           weights:[0,1,2,3].map(i=>e.portWeights(i)),cells:e.cells,steps:[]}
for(const t of times) {
    e.step(t-e.time)
    out.steps.push({z:e.snapshot(),m:e.measure()})
}
console.log(JSON.stringify(out))
"""


def run(cfg,z,times):
    payload = dict(cfg=cfg,x=z.real.tolist(),y=z.imag.tolist(),times=times)
    return json.loads(subprocess.check_output(['node','-e',DRIVER],cwd=ROOT,
                                             input=json.dumps(payload).encode()))


def matrix(r,cfg,kernels):
    """Assemble the full sparse matrix and identify every directed link."""
    count = cfg['count']
    sites = np.array(r['cells']['sites'])
    if count==2:
        close(sites, np.vstack([np.zeros(3),A[cfg['port']]]), 0)
    edges = {(i,j,k) for i,j in product(range(count),repeat=2)
             for k in D if np.array_equal(sites[j]-sites[i],A[k])}
    assert set(map(tuple,r['cells']['bonds']))==edges and len(edges)==count-1
    local,_ = cell(r['nodes'],4,cfg['omega'])
    h = sparse.kron(sparse.eye(count),sparse.csr_matrix(local),format='lil')
    links = []
    uniform = cfg.get('interface')=='uniform'
    for k in D:
        geometry(k,r['nodes'])
        m = np.kron(W9,np.ones((4,4)))/36 if uniform else kernels[k]/9
        close(r['weights'][k],m,2e-15)
    for (i,j,k), observed in zip(r['cells']['bonds'],r['links'],strict=True):
        src = i*132+addresses(k,0)
        dst = j*132+addresses(k,1)
        w = -cfg['kappa']*(np.kron(W9,np.ones((4,4)))/36 if uniform else kernels[k]/9)
        expected = {(src[a],dst[b]):w[a,b] for a,b in zip(*np.nonzero(w))}
        assert len(observed)==len(expected)
        assert {(a,b) for a,b,_ in observed}==set(expected)
        for a,b,v in observed:
            close(v,expected[a,b],2e-15)
            h[a,b]=h[b,a]=expected[a,b]
        links.append((src,dst,w))
    h = h.tocsr()
    diff = sparse.csr_matrix(tuple(r['H']),shape=h.shape)-h
    close(diff.data,0,2e-15)
    return h,links


def trial(kernels,count,port=0,g=0,uniform=False):
    cfg = dict(mode='fine',count=count,port=port,g=g,kappa=1.375,omega=.75)
    if uniform:
        cfg['interface']='uniform'
    rng = np.random.default_rng(2026+port+count)
    z = .11*(rng.standard_normal(count*132)+1j*rng.standard_normal(count*132))
    times = [0,.125,.375,.625]
    r = run(cfg,z,times)
    h,links = matrix(r,cfg,kernels)
    cp = np.vstack([np.array(pairs)+off for i in range(count) for off in (132*i,132*i+64)])

    def radii(x):
        rho = np.sqrt(np.mean(abs(x[cp])**2,axis=1))
        assert np.max(rho)<1
        return rho

    def rhs(_,x):
        d = h@x
        if g:
            rho = radii(x)
            d[cp] += g*x[cp]*(rho/(1-rho))[:,None]
        return -1j*d

    def energy(x):
        rho = radii(x)
        return np.vdot(x,h@x).real+4*g*np.sum(-np.log1p(-rho)-rho-rho**2/2)

    if g:
        ref = solve_ivp(rhs,[0,times[-1]],z,t_eval=times,
                        method='DOP853',rtol=2e-13,atol=2e-15,
                        max_step=.003 if count==2 else np.inf)
        assert ref.success
        states = ref.y.T
    else:
        states = [expm_multiply(-1j*t*h,z) for t in times]
    err = drift = continuity = 0.
    for sample,ref in zip(r['steps'],states,strict=True):
        x = state(sample['z'])
        m = sample['m']
        err = max(err,max(abs(x-ref)))
        drift = max(drift,abs(energy(x)-energy(z)))
        close(energy(x),m['energy'])
        close(np.vdot(z,z).real,m['norm'],2e-10)
        balance = np.zeros(count)
        for (src,dst,w),flux in zip(links,m['flux'],strict=True):
            close(-2*np.vdot(x[src],w@x[dst]).imag,flux)
            balance[src[0]//132] -= flux
            balance[dst[0]//132] += flux
        rate = 2*(x.conj()*rhs(0,x)).real.reshape(count,132).sum(1)
        continuity = max(continuity,max(abs(balance-rate)))
    if count==2 and port==2 and g:
        refined = run(cfg,z,(np.arange(161)/256).tolist())['steps']
        err2 = max(abs(state(refined[-1]['z'])-states[-1]))
        drift2 = max(abs(a['m']['energy']-energy(z)) for a in refined)
        close(err2,0,1e-11)
        close(drift2,0,1e-10)
        print(f'PASS finer output intervals on port 2  final error {err2:.3g}  energy drift {drift2:.3g}')
    close(err,0,5e-11 if g else 2e-12)
    close(drift,0,5e-10 if g else 2e-11)
    close(continuity,0,2e-12)
    mode = 'uniform' if uniform else 'resolved'
    label = f'port {port}' if count==2 else f'{count} cells'
    print(f'PASS {mode} {label}  g={g}  state {err:.3g}  energy drift {drift:.3g}  '
          f'continuity {continuity:.3g}')


def distinguish():
    """An amplitude and a power test that distinguish the interface choices."""
    code = r"""
const {Engine}=require('./engine')
console.log(JSON.stringify(['resolved','uniform'].map(kind=>
  [0,1,2,3].map(port=>{
    const e=new Engine({mode:'fine',count:2,port,interface:kind,seed:'opposite'})
    e.step(1e-5)
    const first=e.measure().cells[1]
    e.step(1-e.time)
    return [first,e.measure().cells[1]]
  }))))
"""
    resolved,uniform = np.array(json.loads(subprocess.check_output(['node','-e',code],cwd=ROOT)))
    close(resolved[:,0]/1e-10,2/3,1e-8)
    close(uniform,0,1e-22)
    close(resolved[:,1],resolved[0,1])
    assert min(resolved[:,1])>.01
    print(f'PASS opposite seed  P1/t² → 2/3  P1(1)={resolved[0,1]:.10f}  uniform P1(1)≈0')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    kernels = exact()
    for port in D:
        trial(kernels,2,port)
        trial(kernels,2,port,g=1.25)
    trial(kernels,2,3,uniform=True)
    trial(kernels,5)
    trial(kernels,17,g=1.25)
    distinguish()
