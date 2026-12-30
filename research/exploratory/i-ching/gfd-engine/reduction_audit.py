"""Independent support ranks, projectors and readout tests for reduction.js."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import json
import subprocess
import numpy as np
from scipy.linalg import eigh, svd
from interface_audit import addresses, sections, overlap, ROOT
from reference.gfd64.model import full, chi

TARGETS = ('parent','mean','instant')
TIMES = [0,.037,.43,1.,3.15,12.]
LOOP = np.array([4,6,3,9,8,11,1,14,12,13,2,7])


def geometry(count,law,port):
    """Build the raw GFD64 cell and ports independently of the reduced solver."""
    h = np.kron(np.eye(count),full())
    if count==2:
        w = overlap(sections(port))/9
        if law=='uniform':
            # Equalize all sixteen child-to-child links under a parent pair.
            w = np.kron(w.reshape(4,4,4,4).mean((1,3)),np.ones((4,4)))
        p = addresses(port,0)
        q = 132+addresses(port,1)
        h[np.ix_(p,q)] = -w
        h[np.ix_(q,p)] = -w.T
    e = np.zeros((132,36))
    e[:128,:32] = np.kron(np.eye(32),np.full((4,1),.5))
    e[128:,32:] = np.eye(4)
    e = np.kron(np.eye(count),e)
    i = np.array([132*c+64*s+(LOOP^(21*f))
                  for c in range(count) for s in range(2) for f in range(4)])
    j = np.roll(i,-1,axis=1)
    w = -2*h[i,j]
    assert np.all(w!=0)
    r = np.zeros((len(i),len(h),len(h)))
    ix = np.arange(len(i))[:,None]
    r[ix,i,j] = w
    r[ix,j,i] = -w

    def currents(z):
        return np.sum(w*(z[...,i].conj()*z[...,j]).imag,axis=-1)

    return h,e,r,currents


def spectral(h,e,r):
    """Per-energy supports for the parent, parent+mean, parent+instant outputs."""
    d,v = eigh(h,driver='evd')
    gaps = np.diff(d)
    split = np.flatnonzero(gaps>1e-8)+1
    assert max(gaps[gaps<=1e-8])<1e-11 and min(gaps[gaps>1e-8])>1e-6
    blocks = np.split(v,split,axis=1)
    supports = {k:[] for k in TARGETS}
    retained = []
    for u in blocks:
        p = e.T@u
        b = r@u
        mean = (u.T@b).reshape(-1,u.shape[1])
        instant = b.reshape(-1,u.shape[1])
        for target,m in zip(TARGETS,(p,np.vstack([p,mean]),np.vstack([p,instant]))):
            _,s,vh = svd(m,full_matrices=False)
            keep = s>1e-8
            assert np.all(s[~keep]<1e-10) and np.all(s[keep]>1e-4)
            retained.extend(s[keep])
            supports[target].append(u@vh[keep].T)
    bases = {k:np.column_stack(a) for k,a in supports.items()}
    print(f'  {len(blocks)} energies, closest gap {min(gaps[gaps>1e-8]):.4g}, '
          f'smallest retained singular value {min(retained):.4g}')
    return d,v,blocks,bases


def launches(h,e,r,bases,law,port):
    rng = np.random.default_rng(90210)
    def random(n):
        return rng.normal(size=n)+1j*rng.normal(size=n)
    # Select the current-carrying hidden direction from the actual pair
    # spectrum. A one-cell seed need not stay hidden across a resolved link.
    u = bases['parent']
    _,a = eigh(np.eye(len(h))-u@u.T)
    hidden = a[:,u.shape[1]:]
    # Uniform and isolated models have an additional hidden energy-1 sector.
    energies,rot = eigh(hidden.T@h@hidden)
    n1 = len(h)//132 if len(h)==132 or law=='uniform' else 0
    expected = np.r_[np.ones(n1),np.full(len(energies)-n1,5)]
    np.testing.assert_allclose(energies,expected,atol=1e-11,rtol=0)
    hidden = hidden@rot[:,abs(energies-5)<1e-8]
    if len(h)==264 and law=='resolved':
        # The two face loops selected by the open link vanish on this
        # globally parent-invisible subspace. Other loops can survive.
        strengths = np.array([np.linalg.norm(hidden.T@R@hidden,2)/2 for R in r])
        assert np.array_equal(np.flatnonzero(strengths<1e-10),[4+port,8+port])
    vals,vecs = eigh(-.5j*(hidden.T@r[0]@hidden))
    witness = hidden@vecs[:,-1]
    assert vals[-1]>.01 and np.linalg.norm(e.T@witness)<1e-10
    signed = np.zeros(len(h))
    signed[:128] = np.r_[chi,-chi]
    signed /= np.linalg.norm(signed)
    assert np.count_nonzero(signed)==48 and np.max(abs(e.T@signed))==0
    # A quadrature relative to another energy can expose a transient current
    # even for the stationary-loop-null Pascal direction.
    cross = r[4].T@signed
    # The v5 hidden-current launch is a local, isolated-cell preparation.
    # Its initial hidden character can be lost on opening the resolved link.
    d,v = eigh(full())
    v = v[:,abs(d-5)<1e-8]
    local = np.zeros(len(h),complex)
    local[:132] = v@(v[70]+1j*v[67])
    z = {'local':local, 'complex':random(len(h)), 'uniform':e@random(e.shape[1]),
         'real':rng.normal(size=len(h)), 'hidden':witness, 'reverse':witness.conj(),
         'Pascal':signed, 'mixed':signed+1j*cross/np.linalg.norm(cross)}
    return {k:a/np.linalg.norm(a) for k,a in z.items()}


def outputs(z,d,v,blocks,e,currents):
    # Use the complete projectors. Squaring individual eigenmodes first would
    # suppress the cross terms within a degenerate energy.
    field = (np.exp(-1j*np.outer(TIMES,d))*(v.T@z))@v.T
    mean = currents(np.array([u@(u.T@z) for u in blocks])).sum(axis=0)
    return dict(field=field,parent=field@e,loops=currents(field),mean=mean)


DRIVER = r"""
const {build}=require('./reduction')
const {cfg,times,launches,targets,compactInputs}=JSON.parse(require('fs').readFileSync(0,'utf8'))
const xy=z=>[[...z.x],[...z.y]]
const results={}
for(const target of targets){
  const m=build(cfg,target)
  const n=132*cfg.count
  // Reconstruct every column of the compression/expansion projector.
  const projector=Array.from({length:n},(_,j)=>{
    const x=new Float64Array(n),y=new Float64Array(n)
    x[j]=1
    return xy(m.decode(m.encode({x,y})))
  })
  const trials={}
  for(const [key,[a,b]] of Object.entries(launches)){
    const z=m.encode({x:Float64Array.from(a),y:Float64Array.from(b)})
    if(z.x.length!==m.dimension||z.y.length!==m.dimension)throw Error('Encoded dimension')
    trials[key]=times.map((t,j)=>{
      if(j)m.step(z,t-times[j-1])
      const p=m.read(z)
      return {field:xy(m.decode(z)),detail:xy(m.decode(z,true)),parent:xy(p),loops:[...p.loops],mean:[...m.mean(z)]}
    })
  }
  results[target]={dimension:m.dimension,projector,trials}
}
if(compactInputs){
  const bank=require('./effective').compact(cfg,20,.05)
  const toState=([a,b])=>({x:Float64Array.from(a),y:Float64Array.from(b)})
  let rejected=false
  try{bank.encode(toState(launches.complex))}catch(e){
    if(!/detail/.test(e.message))throw e
    rejected=true
  }
  const trials=compactInputs.map(pair=>{
    const code=bank.encode(toState(pair))
    if(code.x.length!==bank.dimension||code.y.length!==bank.dimension)throw Error('Compact launch dimension')
    return bank.solve(code).map(row=>({p:xy(row.p),loops:[...row.loops],without:[...row.without]}))
  })
  results.bank={dimension:bank.dimension,rejected,trials}
}
console.log(JSON.stringify(results))
"""


def run_js(count,law,port,launches,compact):
    payload = dict(cfg=dict(count=count,interface=law,port=port),times=TIMES,
                   launches={k:[a.real.tolist(),a.imag.tolist()] for k,a in launches.items()},
                   targets=TARGETS,
                   compactInputs=[[a.real.tolist(),a.imag.tolist()] for a in compact])
    return json.loads(subprocess.check_output(['node','-e',DRIVER],cwd=ROOT,
                                             input=json.dumps(payload).encode()))


def audit_compact(bank,compact,d,v,e,currents,dim):
    # Both signs have identical parent histories. An incoherent sum of the
    # visible and hidden currents would miss their difference.
    assert bank['dimension']==dim and bank['rejected']
    t = np.arange(21)/20
    transform = np.exp(-1j*np.outer(t,d))
    def field(z):
        return (transform*(v.T@z))@v.T
    errors = []
    for rows,z in zip(bank['trials'],compact,strict=True):
        ref = field(z)
        free = field(e@(e.T@z))
        assert len(rows)==len(t)
        p = np.array([r['p'] for r in rows])
        for actual,target in [(p[:,0]+1j*p[:,1],ref@e),
                              ([r['loops'] for r in rows],currents(ref)),
                              ([r['without'] for r in rows],currents(free))]:
            errors.append(np.linalg.norm(actual-target,axis=-1).max())
    separation = abs(currents(field(compact[0]))-currents(field(compact[1]))).max()
    assert separation>1e-4 and max(errors)<1e-10
    print(f'PASS compact launch, {dim} amplitudes, worst error {max(errors):.3g}, '
          f'sign reversal changes a loop by {separation:.4g}')


def audit(count,law,port):
    print('Reduction',count,law,port)
    h,e,r,currents = geometry(count,law,port)
    d,v,blocks,bases = spectral(h,e,r)
    dims = tuple(bases[k].shape[1] for k in TARGETS)
    expected = (125,130,132) if count==1 else ((250,260,264) if law=='uniform' else (258,264,264))
    assert dims==expected
    initial = launches(h,e,r,bases,law,port)
    def predict(z):
        return outputs(z,d,v,blocks,e,currents)
    full_outputs = {k:predict(z) for k,z in initial.items()}
    hidden = full_outputs['hidden']
    assert np.max(abs(hidden['parent']))<1e-10
    assert hidden['mean'][0]>.01
    assert np.max(abs(hidden['loops']-hidden['mean']))<1e-10
    assert np.max(abs(hidden['mean']+full_outputs['reverse']['mean']))<1e-10
    assert np.max(abs(full_outputs['real']['mean']))<1e-12
    assert np.max(abs(full_outputs['real']['loops']))>1e-4
    mixed = full_outputs['mixed']
    assert abs(mixed['loops'][0,4]-np.sqrt(5)/2)<1e-10
    if count==1 or law=='uniform':
        assert np.max(abs(mixed['mean']))<1e-10
    print(f"  ranks {dims}, hidden stationary A0 current {hidden['mean'][0]:.8f}, "
          f"mixed Pascal initial {full_outputs['mixed']['loops'][0,4]:.8f}")
    u = bases['parent']
    dark = initial['complex']-u@(u.T@initial['complex'])
    dark /= np.linalg.norm(dark)
    light = initial['uniform']
    compact = [(light+dark)/np.sqrt(2),(light-dark)/np.sqrt(2),dark,light]
    result = run_js(count,law,port,initial,compact)
    audit_compact(result['bank'],compact,d,v,e,currents,len(h)-dims[0]+e.shape[1])
    def complex_rows(rows):
        a = np.array(rows)
        return a[:,0]+1j*a[:,1]
    for k,target in enumerate(TARGETS):
        model = result[target]
        assert model['dimension']==dims[k]
        projector = bases[target]@bases[target].T
        err = {'projector':np.linalg.norm(complex_rows(model['projector']).T-projector,2)}
        gaps = {}
        for name,z in initial.items():
            projected = predict(projector@z)
            vis = bases['parent']
            projected['detail'] = projected['field']-(projected['field']@vis)@vis.T
            original = full_outputs[name]
            rows = model['trials'][name]
            for key,ref in projected.items():
                values = [row[key] for row in rows]
                actual = complex_rows(values) if key in ('field','parent','detail') else np.array(values)
                # Compare all reduced readouts with their projected trajectories.
                # Also require agreement with the original wherever promised.
                error = np.linalg.norm(actual-ref,axis=-1).max()
                gap = np.linalg.norm(actual-original.get(key,ref),axis=-1).max()
                gaps[name,key] = gap
                if key=='parent' or (key=='mean' and k>=1) or k==2:
                    error = max(error,gap)
                err[key] = max(err.get(key,0),error)
        print(f'  {target:7s}',', '.join(f'{key} {a:.3g}' for key,a in err.items()))
        assert max(err.values())<1e-9,err
        if target=='parent':
            assert gaps['hidden','mean']>.01
            local = full_outputs['local']['mean']
            approx = np.array(model['trials']['local'][0]['mean'])
            print(f'  local launch, B0 mean, original {local[4]:.12g}, parent {approx[4]:.12g}')
            if count==2 and law=='resolved':
                gap = abs(local-approx)
                power = np.linalg.norm(initial['local']-projector@initial['local'])**2
                print(f'  local launch, hidden power {power:.9g}, max mean discrepancy {max(gap):.9g}')
                if port==0:
                    assert max(gap)<1e-10 and power>.2
                if port==3:
                    assert gap.argmax()==3 and gap[3]>.09 and local[5]>0>approx[5]
                    for j in (3,5):
                        print(f'  loop {j}, original {local[j]:.12g}, parent {approx[j]:.12g}')
        if target=='mean' and dims[1]<len(h):
            assert gaps['mixed','loops']>.01
    print('PASS all parent amplitudes, all loops, eight launches, complete spectral means')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('This audit requires assertions')
    audit(1,'resolved',0)
    for law in ('uniform','resolved'):
        for port in range(4):
            audit(2,law,port)
