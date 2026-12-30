"""Independent, offline cross-checks. Run python -B audit_physics.py with NumPy, SciPy and Node."""
from pathlib import Path
from itertools import combinations, product
import argparse
import csv
import json
import runpy
import os
import subprocess

os.environ['OPENBLAS_NUM_THREADS'] = '1'
import numpy as np
from scipy.linalg import block_diag, expm
from scipy.integrate import solve_ivp
from scipy import sparse
from scipy.sparse.linalg import expm_multiply

ROOT = Path(__file__).resolve().parent
D = range(4)
A = np.array([s for s in product([1, -1], repeat=3) if np.prod(s) == 1])
F = np.vstack([np.eye(3), -np.eye(3)])
H4 = np.column_stack([np.ones(4), A])/2
cycle = [0, 2, 3, 1]
words = list(product(D, repeat=3))
rot = np.eye(64)[[words.index(tuple(cycle[i] for i in w)) for w in words]]
Q = (np.eye(64) + rot + rot@rot)/3
I = np.eye(64)
prefix = [np.kron(np.eye(n), np.ones((64//n,)*2)*n/64) for n in [1, 4, 16, 64]]
grades = [prefix[0]] + list(np.diff(prefix, axis=0))
clock = grades[2]+2*grades[3]
chi = np.array([round(np.linalg.det(np.eye(4)[[c,u,f^c^u,f]])) for f,c,u in words])
pairs = [[words.index((f,c,u)) for f in D if f not in [c,u]]
         for c,u in product(D, repeat=2) if c != u]
loop = np.array([4,6,3,9,8,11,1,14,12,13,2,7])

DRIVER = r"""
const {Engine,read64,walsh}=require('./engine')
const {invariant}=require('./diagnostics')
const {cfg,x,y,dt}=JSON.parse(require('fs').readFileSync(0,'utf8'))
const e=new Engine(cfg)
e.x.set(x);e.y.set(y)
const {j,v,ptr}=e.H
const r={H:[[...v],[...j],[...ptr]],cells:e.cells,nodes:e.local.nodes,
         pairs:e.pairs,m:e.measure(),registers:[]}
if(cfg.mode!=='return') {
  const n=(e.stride-4)/2
  for(let s=0;s<2;s++){
    const off=e.length-e.stride+s*n
    const a=x.slice(off,off+n)
    const w=[1,2,...(n===64?[3]:[])].map(k=>walsh(a,k))
    r.registers.push(n===64?{w,p:read64(x,y,off),q:invariant(x,y,off),
        rings:[0,1,2,3].map(f=>e.ring(cfg.count-1,s,f))}:{w})
  }
}
e.step(dt)
r.z=e.snapshot()
r.after=e.measure()
e.step(-dt)
r.back=e.snapshot()
console.log(JSON.stringify(r))
"""

def sample(cfg,z,t):
    payload = dict(cfg=cfg, x=z.real.tolist(), y=z.imag.tolist(), dt=t)
    return json.loads(subprocess.check_output(['node','-e',DRIVER], cwd=ROOT,
                                             input=json.dumps(payload).encode()))

def close(x,y,tol=2e-12):
    np.testing.assert_allclose(x,y,atol=tol,rtol=0)

def state(d):
    return np.array(d['x'])+1j*np.array(d['y'])

def proof31():
    """Recover the three signed border entries from the even scalar spectrum."""
    a = 3/np.sqrt(2)
    b,V = np.linalg.eigh([[-1,-a,-a],[-a,0,0],[-a,0,2]])
    V *= np.sign(V[0])
    residue = -(b+4)*b*(b-2)*(b-4)/(3*b*b-2*b-11)
    links = V@([-1,1,1]*np.sqrt(residue))/np.sqrt([6,4,4])
    h = np.diag([1.]*7+[0.]*4+[2.]*4)
    h[0,1:] = np.repeat(links,[6,4,4])
    h[1:7,1:7] -= (F@F.T==0)/2
    h[1:7,7:] = -(np.sqrt(3)/2)*(F@np.vstack([A,-A]).T==1)
    h = np.triu(h)+np.triu(h,1).T
    close(np.linalg.eigvalsh(h),[-4]+[-1]*3+[0]+[1]*3+[2]*3+[3]*3+[4])
    R = np.ones((4,4))/2-np.eye(4)
    close(expm(-1j*np.pi*h),block_diag(1,(F@F.T==-1),R,R))
    return h

def cell(nodes,n,omega):
    """Use integer corner coordinates and unordered vertex intersections."""
    triangles = []
    for i,node in enumerate(nodes[:-4]):
        side,fc = divmod(i//n,16)
        f,c = divmod(fc,4)
        u = i%n
        assert (side,f,c,u)==tuple(node[k] for k in ('side','f','c','u'))
        corners = {j:4*((-1)**side)*A[j] for j in D if j!=f}
        for k in ([c,u] if n==4 else [c]):
            if k==f:
                corners={j:(sum(corners.values())-v)//2 for j,v in corners.items()}
            else:
                corners={j:(v+corners[k])//2 for j,v in corners.items()}
        tri = frozenset(map(tuple,corners.values()))
        assert tri==frozenset(map(tuple,4*np.asarray(node['tri'])))
        close(np.mean(list(tri),axis=0)/4,node['pos'])
        triangles.append(tri)
        if n==4:
            assert node['chi']==chi[i%64]
    h = np.zeros((len(nodes),)*2)
    for i,j in combinations(range(32*n),2):
        if len(triangles[i]&triangles[j])==2:
            if i//n==j//n:
                h[i,i]+=1
                h[j,j]+=1
                h[i,j]=h[j,i]=-1
            else:
                h[i,j]=h[j,i]=-np.sqrt(n)
    # Recover each physical port from the primary triangle's spatial location.
    primary = [set.union(*(set(t) for t in triangles[i:i+n])) for i in range(0,32*n,n)]
    ports = []
    for tip in np.vstack([A,-A]):
        lateral = [j for j,t in enumerate(primary) if tuple(4*tip) in t]
        base, = [j for j,t in enumerate(primary) if np.allclose(3*np.mean(list(t),axis=0),4*tip)]
        h[n*base:n*(base+1),-4:] = -np.r_[1,tip]/np.sqrt(n)
        p = np.zeros((len(h),4))
        for k,j in enumerate(lateral+[base]):
            p[j*n:(j+1)*n,k] = 1/np.sqrt(n)
        ports.append(p)
    h[-4:,:-4]=h[:-4,-4:].T
    if n==4:
        h[:128,:128] += omega*block_diag(clock,clock)
    return h,ports

def cluster(r,cfg):
    n = 4 if cfg['mode']=='fine' else 1
    local,ports = cell(r['nodes'],n,cfg['omega'])
    sites = np.array(r['cells']['sites'])
    count = cfg['count']
    expected = {(0,0,0)}
    if count>1:
        expected.update(map(tuple,A[:1 if count==2 else 4]))
    if count==17:
        expected.update(tuple(a-b) for a in A for b in A)
    assert set(map(tuple,sites))==expected and len(expected)==count
    edges = {(i,j,k) for i,j in product(range(count),repeat=2)
             for k in D if np.array_equal(sites[j]-sites[i],A[k])}
    assert edges==set(map(tuple,r['cells']['bonds'])) and len(edges)==count-1
    W = np.array([[0,2,2,1],[2,0,2,1],[2,2,0,1],[1,1,1,6]])/9
    blocks = [[None]*count for _ in range(count)]
    for i in range(count):
        blocks[i][i]=sparse.csr_matrix(local)
    for i,j,k in edges:
        blocks[i][j]=sparse.csr_matrix(-cfg['kappa']*ports[k]@W@ports[k+4].T)
        blocks[j][i]=blocks[i][j].T
    return sparse.bmat(blocks,format='csr')

def registers(r,h,z,count,n):
    for side,reg in enumerate(r['registers']):
        off = (count-1)*n+side*((n-4)//2)
        x = z[off:off+(n-4)//2]
        for j,w in enumerate(reg['w'],1):
            U = np.eye(len(x)//4**j)
            for _ in range(j):
                U = np.kron(H4,U)
            close(U@x.real,w)
        if n==132:
            for field,key in [(x,'p'),(Q@x,'q')]:
                close([np.linalg.norm(g@field)**2 for g in grades],reg[key])
            for f in D:
                a = off+(loop^(21*f))
                b = np.roll(a,-1)
                k = np.asarray(h[a,b]).ravel()
                assert np.all(k<0)
                close(-2*np.imag(np.vdot(z[a],k*z[b])),reg['rings'][f])

def check(mode,count,g=0,omega=0,t=.375):
    n = {'fine':132, 'coarse':36, 'return':15}[mode]
    rng = np.random.default_rng(101*n+count)
    z = .12*(rng.standard_normal(n*count)+1j*rng.standard_normal(n*count))
    cfg = dict(mode=mode,count=count,g=g,omega=omega,kappa=1.375,
               seed='corner' if n==15 else 'pulse')
    # Preserve the baseline experiment. The resolved model has separate checks.
    if n==132:
        cfg['interface'] = 'uniform'
    r = sample(cfg,z,t)
    if n==15:
        h = sparse.csr_matrix(proof31())
        close([node['pos'] for node in r['nodes']],np.vstack([np.zeros(3),F,A,-A]))
    else:
        h = cluster(r,cfg)
        registers(r,h,z,count,n)
    diff = h-sparse.csr_matrix(tuple(r['H']),shape=h.shape)
    close(diff.data,0)
    m = r['m']
    close(np.vdot(z,z).real,m['norm'])
    close((abs(z.reshape(count,n))**2).sum(1),m['cells'])
    a,b = ((7,11) if n==15 else (0,(n-4)//2))
    w = z.reshape(count,n)[:,a:a+2*(b-a)].reshape(-1,2,b-a)
    p = (abs(w)**2).sum((0,2))
    close(np.r_[p,m['norm']-p.sum()],m['power'])
    energy = np.vdot(z,h@z).real
    if n==132:
        cp = np.vstack([np.array(pairs)+off for i in range(count) for off in (n*i,n*i+64)])
        close(cp,r['pairs'])
        close(np.sum(abs(w@chi)**2)/24,m['signed'])
        def radii(y):
            return np.sqrt(np.mean(abs(y[cp])**2,axis=1))
        radius = radii(z)
        close(max(radius),m['maxR'])
        energy += 4*g*np.sum(-np.log1p(-radius)-radius-radius**2/2)
    close(energy,m['energy'])
    def rhs(_,y):
        d = h@y
        if g:
            radius = radii(y)
            assert max(radius)<1
            d[cp]+=g*(radius/(1-radius))[:,None]*y[cp]
        return -1j*d
    balance = np.zeros(count)
    for (i,j,_),flow in zip(r['cells']['bonds'],m['flux'],strict=True):
        balance[i]-=flow
        balance[j]+=flow
    close(2*(z.conj()*rhs(0,z)).real.reshape(count,n).sum(1),balance)
    if g:
        ref = solve_ivp(rhs,[0,t],z,method='DOP853',rtol=1e-12,atol=1e-14)
        assert ref.success
        expected = ref.y[:,-1]
    else:
        expected = expm_multiply(-1j*t*h,z)
    err = max(abs(expected-state(r['z'])))
    drift = abs(r['after']['energy']-energy)
    close(err,0,5e-10 if g else 2e-12)
    close(drift,0,5e-9 if g else 2e-11)
    close(r['after']['norm'],m['norm'],2e-11)
    close(state(r['back']),z,2e-11)
    print(f'PASS {mode:6} {count:2} cells  g={g}  max amplitude error {err:.3g}  energy drift {drift:.3g}')

def signed_orbit():
    # Odd chamber parity has bare eigenvalue 5, finest detail has depth 2.
    rho,t = .975,.15
    z = np.r_[chi,-chi,np.zeros(4)]*rho+0j
    cfg = dict(mode='fine',count=1,g=1.25,omega=.75,seed='opposite')
    r = sample(cfg,z,t)
    freq = 5+2*cfg['omega']+cfg['g']*rho/(1-rho)
    error = max(abs(state(r['z'])-np.exp(-1j*freq*t)*z))
    close(error,0,2e-9)
    print(f'PASS signed orbit  r={rho}  max amplitude error {error:.3g}')
    # Force an extremely stiff, but initially admissible state. A step that
    # runs out of accuracy budget must leave every amplitude and time intact.
    guard = r"""
const {Engine}=require('./engine')
const e=new Engine({g:1.25,omega:.75,seed:'opposite'})
for(let i=0;i<e.length;i++)e.x[i]*=2*(1-1e-10)
const before=JSON.stringify(e.snapshot())
try { e.step(.15) } catch(err) {
    if(!/capacity|accuracy/i.test(err.message)) throw err
    if(JSON.stringify(e.snapshot())!==before)throw Error('Partial state left after rejection')
    process.exit(0)
}
throw Error('Unexpected acceptance arbitrarily close to the singular radius')
"""
    subprocess.run(['node','-e',guard],cwd=ROOT,check=True)
    print('PASS rollback after step budget exhaustion')


def references(research,gfd64):
    """Optional comparisons with trusted local Python source trees."""
    if research:
        m = runpy.run_path(str(research/'research/gravity/paired-core/native_cell.py'))
        cfg = dict(mode='coarse',count=5,kappa=1)
        r = sample(cfg,np.zeros(180,complex),0)
        h = sparse.csr_matrix(tuple(r['H']),shape=(180,180)).toarray()
        # Primary upstream order has reversed faces and the base first within each face.
        order = [1+side*16+4*(3-f)+([f]+[j for j in D if j!=f]).index(c)
                 for side,f,c in product(range(2),D,D)]+list(m['O'])
        close(h[:36,:36],m['H'][np.ix_(order,order)])
        # Recover all four complex Bloch coefficients from the real-space star.
        for k in np.vstack([np.zeros(3),np.eye(3)*np.pi/2]):
            reference = m['bloch'](k,filtered=False)[:36,36:]
            assembled = sum(np.exp(1j*np.dot(site,k))*h[:36,i*36:(i+1)*36]
                            for i,site in enumerate(r['cells']['sites'][1:],1))
            close(assembled,reference[np.ix_(order,order)])
        print('PASS Stage IX cell and four unfiltered Bloch channels')
    if gfd64:
        m = runpy.run_path(str(gfd64/'model.py'))
        cfg = dict(mode='fine',count=1)
        r = sample(cfg,np.zeros(132,complex),0)
        close(m['full'](),sparse.csr_matrix(tuple(r['H']),shape=(132,132)).toarray())
        close(m['contacts'],pairs)
        close(m['chi'],chi)
        seen = set()
        with (gfd64/'atlas.csv').open() as f:
            for row in csv.DictReader(f):
                c,u,k = map(int,row['address'])
                i = words.index((c^u^k,c,u))
                assert r['nodes'][i]['chi']==int(row['chi'])
                assert row['lower_bits']==''.join(str(x//2) for x in (c,u,k))
                assert row['upper_bits']==''.join(str(x%2) for x in (c,u,k))
                seen.add(i)
        assert len(seen)==64
        print('PASS GFD64 matrix, ordered contacts and 64 atlas labels')
        baseline = np.loadtxt(gfd64/'power.csv',delimiter=',',skiprows=1)
        close(baseline[:,0],np.arange(3201)*.01)
        experiment = r"""
const {Engine}=require('./engine')
const traces=[0,1].map(omega=>{
  const e=new Engine({omega,g:1,seed:'pulse'})
  let peakLoop=0
  const signed=Array.from({length:3201},(_,i)=>{
    if(i)e.step(.01)
    const m=e.measure()
    for(const side of [0,1])for(const face of [0,1,2,3])
      peakLoop=Math.max(peakLoop,Math.abs(e.ring(0,side,face)))
    return 100*m.signed/m.norm
  })
  return {signed,peakLoop}
})
console.log(JSON.stringify(traces))
"""
        runs = json.loads(subprocess.check_output(['node','-e',experiment],cwd=ROOT))
        traces = np.array([run['signed'] for run in runs])
        peak = max(run['peakLoop'] for run in runs)
        close(peak,0,1e-10)
        print(f'PASS GFD64 unbiased runs, largest absolute face-loop sum {peak:.3g}')
        close(traces,baseline[:,1:].T,1e-7)
        for w,y in enumerate(traces):
            delta = max(abs(y-baseline[:,1+w]))
            print(f'PASS GFD64 omega={w}  peak {max(y):.8f}% at {y.argmax()/100:.2f}  '
                  f'max error {delta:.3g} percentage points')


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--research',type=Path,help='trusted fielddynamics/research checkout')
    parser.add_argument('--gfd64',type=Path,help='trusted GFD64 folder with model.py, atlas.csv and power.csv')
    args = parser.parse_args()
    check('return',1)
    for count in (1,2,5,17):
        check('coarse',count)
        check('fine',count,omega=.75)
    check('fine',17,g=1.25,omega=.75)
    signed_orbit()
    references(args.research,args.gfd64)
