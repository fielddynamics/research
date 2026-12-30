"""Physical outgoing drives and a bound for all passive linear norm reads."""
import numpy as np
from tree21 import lattice, run, seed, chi, c, POWER
from tree21_audit import swap
from reference.gfd64.model import act
from scipy.sparse.linalg import expm_multiply

ODD=np.array([w.bit_count()%2==1 for w in range(16)])
SIGN=(2*ODD-1)/8

def ports():
    H=lattice(2)[2]
    links=H[132:396,:132].toarray()
    rows=np.flatnonzero(np.any(links!=0,axis=1))
    B=links[rows]
    assert B.shape==(26,132)
    for i,h in enumerate(np.split(B,2)):
        idx=np.flatnonzero(np.any(h!=0,axis=0))
        assert len(idx)==13 and np.all(c[idx%64]==i)
        assert np.linalg.matrix_rank(h)==13
    a=np.r_[chi,np.zeros(68)]
    b=np.r_[np.zeros(64),chi,np.zeros(4)]
    p=B@a
    q=B@(a*np.r_[1-2*(c==0),np.ones(68)])
    assert np.linalg.norm(B@b)==0
    assert np.allclose(q,p*np.repeat([-1,1],13)) and abs(p@q)<1e-12
    return B,rows,p/np.linalg.norm(p),q/np.linalg.norm(q)

def bounds(y):
    delta=(y*SIGN)@y.conj().transpose(0,2,1)
    eig=np.linalg.eigvalsh(delta)
    return np.sqrt(np.maximum(eig.clip(0).sum(1),(-eig).clip(0).sum(1)))

def distances(y):
    i,j=np.triu_indices(16,1)
    cross=ODD[i]!=ODD[j]
    gram=abs(y.conj().transpose(0,2,1)@y)
    p=gram.diagonal(axis1=1,axis2=2)
    d=np.sqrt((p[:,i]+p[:,j]-2*gram[:,i,j]).clip(0))
    return dict(between=d[:,cross].min(1),within=d[:,~cross].max(1),
                all=d.min(1),bound=bounds(y))

def analyze(t,x):
    B,rows,p,q=ports()
    y=B@x/np.sqrt(POWER)
    for n,perm in enumerate(([1,0,2,3],[0,1,3,2]),1):
        u=act(perm).argmax(0)
        a=np.r_[u,u+64,np.arange(128,132)]
        ix=np.r_[a+132,a] if n==1 else np.r_[a,a+132]
        assert set(ix[rows])==set(rows)
        assert np.max(abs(y[:,rows.searchsorted(ix[rows])]+y[:,:,[swap(w,n) for w in range(16)]]))<1e-10
    norm=np.linalg.norm(y,axis=1)
    overlap=abs(q@y)/np.maximum(norm,1e-30)
    assert overlap.max()<.292 and np.max(abs(y[:, :, 0]@q))<1e-12
    out=dict(t=t.tolist(),marked=overlap.max(1).tolist())
    for name,v in [('single',y[:,:13]),('both',y)]:
        data=distances(v)
        assert np.all(data['within']>=data['between']-1e-12)
        assert data['all'][-1]>.01 and data['bound'].max()<.01
        out[name]={k:a.tolist() for k,a in data.items()}
    return out

def metadata(rtol=2e-10):
    t,z=run(words=range(16),rtol=rtol)
    return analyze(t,z[:,0])

def audit():
    m=metadata()
    n=metadata(2e-11)
    for name in ('single','both'):
        for k,v in m[name].items():
            np.testing.assert_allclose(v,n[name][k],atol=1e-8,rtol=1e-5)
            print(name,k,'peak',max(v),'last',v[-1],flush=True)
    print('marked peak',max(m['marked']))
    h=lattice(2)[2]
    x=expm_multiply(-12j*h,seed(2,range(16)))
    B=ports()[0]
    assert bounds((B@x[:132])[None]/np.sqrt(POWER))[0]<1e-8
    print('PASS port support, symmetry, parity bounds, tolerance and linear control')

if __name__=='__main__':
    audit()
