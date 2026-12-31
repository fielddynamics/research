"""Separate the change in AQUAL shell flux due to the three off-axis cores."""
import argparse
import json
from pathlib import Path
import subprocess
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
from scipy.integrate import solve_ivp
from scipy.sparse import csr_matrix
from scipy.optimize import root
from aqual25 import Cuts

ROOT = Path(__file__).resolve().parent

def sample(depth, active, g):
    js = """
    const e=require('./cluster35').start(JSON.parse(process.argv[1]))
    console.log(JSON.stringify({...e.cells,ptr:Array.from(e.H.ptr),j:Array.from(e.H.j),
      v:Array.from(e.H.v),pairs:e.pairs,x:Array.from(e.x)}))
    """
    d=json.loads(subprocess.check_output(['node','-e',js,json.dumps(
        dict(depth=depth,active=active,g=g))],cwd=ROOT))
    xyz=np.asarray(d['sites'])
    cuts=Cuts(xyz,np.asarray(d['layer']))
    np.testing.assert_array_equal(xyz[2:5],[[1,-1,-1],[-1,1,-1],[-1,-1,1]])
    assert set(zip(cuts.i,cuts.j))=={tuple(sorted(b[:2])) for b in d['bonds']}
    z0=np.asarray(d['x'],complex)
    pairs=np.asarray(d['pairs'])
    H=csr_matrix((d['v'],d['j'],d['ptr']),shape=(len(z0),len(z0)))
    assert (H-H.T).nnz==0
    def rhs(_,z):
        f=H@z
        if g:
            a=z[pairs]
            r=np.sqrt(np.sum(abs(a)**2,axis=1)/2)
            f[pairs]+=g*(r/(1-r))[:,None]*a
        return -1j*f
    sol=solve_ivp(rhs,[0,8],z0,method='DOP853',rtol=1e-10,atol=1e-13,t_eval=np.arange(129)/16)
    assert sol.success
    power=abs(sol.y.T.reshape(129,len(xyz),134))**2
    drift=np.max(abs(power.sum(axis=(1,2))-.75**2))
    assert drift<1e-8
    r=np.sqrt((power[:,:,[6,13,11]]+power[:,:,[54,45,27]])/2)
    rates=1-g*r/(2*(1-r))
    assert rates.min()>0
    return np.log(rates),cuts,float(drift)


def native_sample(depth, active, g):
    js = """
    const {start}=require('./cluster35'),{read}=require('./lapse33')
    const e=start(JSON.parse(process.argv[1]))
    let drift=0
    const rows=[]
    for(let n=0;n<=128;n++){
      if(n)e.step(1/16)
      const v=e.measure()
      drift=Math.max(drift,Math.abs(v.norm-e.reference.norm),Math.abs(v.energy-e.reference.energy))
      rows.push(e.cells.sites.map((_,cell)=>{
        const b=cell*134
        const rate=i=>{
          const j=i===6?54:i===13?45:27
          const r=Math.hypot(e.x[b+i],e.y[b+i],e.x[b+j],e.y[b+j])/Math.SQRT2
          return 1-e.config.g*r/(2*(1-r))
        }
        const R=read(e,cell)
        if(Math.abs(R.sensitive-rate(6))>1e-12||R.reference!==1)throw Error('Incorrect rate')
        return [R.sensitive,rate(13),rate(11)]
      }))
    }
    console.log(JSON.stringify({rows,drift,...e.cells}))
    """
    data=json.loads(subprocess.check_output(['node','-e',js,json.dumps(
        dict(depth=depth,active=active,g=g))],cwd=ROOT))
    assert data['drift']<1e-8
    rates=np.asarray(data['rows'])
    assert rates.min()>0
    cuts=Cuts(np.asarray(data['sites']),np.array(data['layer']))
    assert set(zip(cuts.i,cuts.j))=={tuple(sorted(b[:2])) for b in data['bonds']}
    return np.log(rates),cuts,data['drift']


def calibration(cuts, depth):
    # One third of a unit on each off-axis neighbor. Pin outermost boundary to zero.
    phi = np.zeros(cuts.n)
    charge = np.zeros(cuts.n)
    charge[[2, 3, 4]] = 1/3
    def residual(inner):
        phi[cuts.inner] = inner
        return (cuts.divergence(cuts.flux(phi, True))-charge)[cuts.inner]
    sol = root(residual, cuts.guess, tol=1e-11)
    err = abs(residual(sol.x)).max()
    assert err < 1e-10, (sol.message, err)
    f = cuts.measure(phi, True)[:depth]
    np.testing.assert_allclose(f, np.r_[0.,np.ones(depth-1)], atol=1e-10)
    return f.tolist()


def mean(x):
    return (.5*x[:-1]+.5*x[1:]).mean(axis=0)


def assess(phi,cuts,depth):
    # Avoid the outermost cut, whose endpoints would need samples outside the ball.
    sl = slice(1,depth-1)
    f = np.asarray([cuts.measure(row,True)[sl] for row in phi])
    linear = np.asarray([cuts.measure(row,False)[sl] for row in phi])
    return dict(instant=f[32::32].tolist(),timeMean=mean(f).tolist(),
                coarseMean=mean(f[::2]).tolist(),fluxOfMean=cuts.measure(mean(phi),True)[sl].tolist(),
                linearMean=mean(linear).tolist())


def order_test(phi,cuts):
    # Test F(cut 1) - F(cut 2) by sorting endpoint drives.
    d=phi[cuts.j]-phi[cuts.i]
    g=cuts.drive(phi,d)
    delta=.5*(cuts.crossing[1]-cuts.crossing[2])*d
    take=delta!=0
    w=np.tile(delta[take],2)
    v=g[np.r_[cuts.i[take],cuts.j[take]]]
    prefix=w[np.argsort(-v)].cumsum()
    return [float(prefix.min()),float(prefix.max())]


def experiment(depth=4, sample=sample):
    full,cuts,drift=sample(depth,7,1)
    cut,_,drift0=sample(depth,0,1)
    source=full.mean(axis=2)
    reference=cut.mean(axis=2)
    out=dict(depth=depth, cells=cuts.n, times=[2,4,6,8], maxDrift=max(drift,drift0),
             calibration=calibration(cuts,depth), bonds=abs(cuts.crossing[1:depth-1]).sum(axis=1).tolist(),
             active=assess(source,cuts,depth), disabled=assess(reference,cuts,depth),
             logDifference=assess(source-reference,cuts,depth), single=assess(full[:,:,0],cuts,depth),
             prefixes=[order_test(row,cuts) for row in source[32::32]])
    if depth==4:
        linear,_,driftL=sample(depth,7,0)
        assert np.max(abs(linear))==0
        out['linearClockControl']=assess(linear.mean(axis=2),cuts,depth)
        out['maxDrift']=max(out['maxDrift'],driftL)
    a,b=out['active']['timeMean'][:2]
    assert a>4*b>0
    assert out['active']['coarseMean'][0]>4*out['active']['coarseMean'][1]>0
    assert out['active']['fluxOfMean'][0]>2*out['active']['fluxOfMean'][1]>0
    assert all(p[0]>0 for p in out['prefixes'][:2])
    assert out['logDifference']['timeMean'][0]<0<out['logDifference']['timeMean'][1]
    return out

if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--depth', type=int, choices=[4,5], default=4)
    parser.add_argument('--native', action='store_true')
    args = parser.parse_args()
    result = experiment(args.depth, native_sample if args.native else sample)
    print(json.dumps(result, allow_nan=False, indent=2))
