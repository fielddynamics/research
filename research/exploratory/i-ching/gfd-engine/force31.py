"""Check link work for circulating states of a two-cell engine."""
import json
from pathlib import Path
from subprocess import check_output
import numpy as np
from scipy.optimize import root


def engine(model):
    js = """
    const core=require('./core31')
    const e=core.launch("off",2,1,process.argv[1])
    console.log(JSON.stringify({edges:Array.from(e.x,(_,i)=>Array.from(e.x,(_,j)=>e.weight(i,j))),pairs:e.pairs}))
    """
    data=json.loads(check_output(['node','-e',js,model],cwd=Path(__file__).parent))
    H=np.array(data['edges'])
    V=H.copy()
    V[:134,:134]=V[134:,134:]=0
    return H,V,np.array(data['pairs'])


def project():
    # Cyclic permutation of axes takes tip 1 -> 2 -> 3 -> 1.
    P=np.array([0,2,3,1])
    idx=[]
    for i in range(268):
        t=i%134
        if t<128:
            f,c,u=(t//16)%4,(t//4)%4,t%4
            idx.append(i-t+(t//64)*64+16*P[f]+4*P[c]+P[u])
        else:
            idx.append(i+1 if (t-128)%3<2 else i-2)
    basis=[]
    for i,j in enumerate(idx):
        k=idx[j]
        if i<min(j,k):
            b=np.zeros(268,complex)
            b[[i,j,k]]=np.exp(2j*np.pi*np.arange(3)/3)/np.sqrt(3)
            basis.append(b)
    return np.array(basis).T


def shift(z,pairs):
    r=np.linalg.norm(z[pairs],axis=1)/np.sqrt(2)
    assert np.max(r)<1
    N=np.zeros_like(z)
    N[pairs]=(r/(1-r))[:,None]*z[pairs]
    return N


def solve(B,H,pairs,v,w,g=1):
    bh=B.conj().T
    def residual(x):
        a,b=np.split(x[:-2],2)
        u=a+1j*b
        z=B@u
        f=bh@(H@z+g*shift(z,pairs))-x[-2]*u+1j*x[-1]*v
        return np.r_[f.real,f.imag,np.vdot(u,u).real-1,np.vdot(v,u).imag]
    d=np.column_stack((B,1j*B))
    def jac(x):
        a,b=np.split(x[:-2],2)
        u=a+1j*b
        z=(B@u)[pairs]
        r=np.linalg.norm(z,axis=1)/np.sqrt(2)
        dz=d[pairs]
        dr=(z.conj()[:,:,None]*dz).real.sum(axis=1)/(2*np.maximum(r[:,None],1e-100))
        shiftJac=np.zeros_like(d)
        shiftJac[pairs]=(r/(1-r))[:,None,None]*dz + z[:,:,None]*dr[:,None,:]/(1-r[:,None,None])**2
        J=np.column_stack((bh@(H@d+g*shiftJac)-x[-2]*np.column_stack((np.eye(len(v)),1j*np.eye(len(v)))),-u,1j*v))
        return np.vstack((J.real,J.imag,np.r_[2*a,2*b,0,0],np.r_[-v.imag,v.real,0,0]))
    res=root(residual,np.r_[v.real,v.imag,w,0],jac=jac,tol=1e-12)
    if np.linalg.norm(residual(res.x))>1e-11:
        res=root(residual,res.x,method='lm',jac=jac,tol=1e-13)
    a,b=np.split(res.x[:-2],2)
    u=a+1j*b
    z=B@u
    mu=res.x[-2]
    err=np.linalg.norm(H@z+g*shift(z,pairs)-mu*z)
    assert err<1e-10 and abs(np.linalg.norm(z)-1)<1e-11,(err,mu)
    return u,z,mu,err


def observe(model,fields):
    js="""
    const c=require('./core31'), obs=require('./observe31')
    const results=[]
    for(const [x,y] of JSON.parse(require('fs').readFileSync(0,'utf8'))){
      const e=c.launch("off",2,1,process.argv[1])
      e.x.set(x);e.y.set(y)
      const r=obs.read(e)
      e.step(2)
      const s=obs.read(e)
      results.push([r,s])
    }
    console.log(JSON.stringify(results))
    """
    values=[[z.real.tolist(),z.imag.tolist()] for z in fields]
    return json.loads(check_output(['node','-e',js,model],cwd=Path(__file__).parent,input=json.dumps(values).encode()))


def energy(z,H,pairs):
    r=np.linalg.norm(z[pairs],axis=1)/np.sqrt(2)
    return np.vdot(z,H@z).real+4*np.sum(-np.log1p(-r)-r-r*r/2)


def metadata(saved=None):
    out={}
    B=project()
    for model,modes in [('oct',[16,17]),('corner',[26,27])]:
        H,V,pairs=engine(model)
        w,L=np.linalg.eigh(B.conj().T@H@B)
        rows=[]
        fields=[]
        for i in modes:
            v,mu=L[:,i],w[i]
            for g in ([1.] if i!=27 else [.25,.5,.75,1.]):
                v,z,mu,err=solve(B,H,pairs,v,mu,g)
            D=np.vdot(z,V@z).real
            delta=1e-4
            energies=[]
            for k in [-delta,delta]:
                h=H+k*V
                _,a,rate,_=solve(B,h,pairs,v,mu)
                energies.append(energy(a,h,pairs)-rate*(np.vdot(a,a).real-1))
            finite=(energies[1]-energies[0])/(2*delta)
            assert abs(finite-D)<1e-8
            rows.append(dict(index=i,rate=mu,residual=err,work=D,finite=finite))
            fields.extend([z,z.conj()])
        if saved is not None:
            saved[model]=[dict(x=z.real.tolist(), y=z.imag.tolist()) for z in fields[::2]]
        records=observe(model,fields)
        for j,row in enumerate(rows):
            a,b=records[2*j:2*j+2]
            for r in a+b:
                assert r['shapeSpeed']<1e-10 and r['cycle']>.1
                assert abs(r['cycle']-a[0]['cycle'])<1e-10
            assert abs(a[0]['J01']+b[0]['J01'])<1e-10
            assert a[0]['J01']>.03
            row.update(cycle=a[0]['cycle'],corePower=a[0]['corePower'],current=a[0]['J01'],
                       shapeAtTwo=a[1]['shapeSpeed'])
        assert rows[0]['work']<0<rows[1]['work']
        out[model]=rows
    return out


if __name__=='__main__':
    import sys
    saved={}
    result=metadata(saved)
    if '--write' in sys.argv:
        Path(__file__).with_name('stationary31.js').write_text('const Stationary31='+json.dumps(saved,separators=(',',':'))+"\nif(typeof module!=='undefined')module.exports=Stationary31\n")
    print(json.dumps(result,indent=2))
