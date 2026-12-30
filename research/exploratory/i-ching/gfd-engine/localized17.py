"""Signed localized branch at high carrier frequency. See PERSISTENT.md."""
import numpy as np
from lattice_scale import build
from reference.gfd64.model import chi, full

def nonlinear(x,ij):
    v=x[ij]
    r=np.sqrt((abs(v)**2).mean(axis=1))
    assert r.max()<1
    return v*(r/(1-r))[:,None]

def localized(depth=2,mu=24.):
    if mu<24:
        raise ValueError('Use mu >= 24 for the contraction test')
    xyz,l,h,ij=build(depth)
    x=np.zeros(h.shape[0])
    x[64:128]=chi*(1-1/(mu-2))
    for it in range(100):
        a,b=x[:64]@chi/24,x[64:128]@chi/24
        y=h@x
        y[ij]+=nonlinear(x,ij)
        y/=mu
        y[64:128]=chi*(1-1/(mu-2+2*a/b))
        delta=abs(y-x).max()
        x=y
        if it>=64 and delta<1e-15:
            break
    res=h@x-mu*x
    res[ij]+=nonlinear(x,ij)
    assert np.linalg.norm(res)<1e-11
    return xyz,l,h,ij,x

def shells(depth,mu):
    xyz,l,h,ij,x=localized(depth,mu)
    power=(x.reshape(-1,132)**2).sum(axis=1)
    rows=[]
    for d in range(depth+1):
        amp=np.sqrt(power[l==d].sum())
        bound=np.linalg.norm(x)/(mu-11)**d
        assert amp<=bound
        rows.append(dict(d=d,amp=amp,bound=bound,sites=int(np.sum(l==d))))
    return rows

def metadata():
    return [dict(mu=m,rows=shells(6,m)) for m in [24,30,36,48]]

def verify():
    assert abs(np.linalg.eigvalsh(full())).max()<10
    for run in metadata():
        print(run)
    print('PASS unforced signed stationary fields and shell bounds')

def tangent(depth=2,mu=24.):
    from scipy.sparse import coo_matrix, diags
    _,_,h,ij,x=localized(depth,mu)
    a=x[ij]
    r=np.linalg.norm(a,axis=1)/np.sqrt(2)
    shift=np.zeros_like(x)
    shift[ij]=(r/(1-r))[:,None]
    v=a[:,:,None]*a[:,None,:]/(2*np.maximum(r,1.e-100)*(1-r)**2)[:,None,None]
    D=coo_matrix((v.ravel(),(ij.repeat(2,axis=1).ravel(),np.tile(ij,(1,2)).ravel())),shape=h.shape).tocsr()
    B=h+diags(shift-mu)
    return B+D,B,x


if __name__=='__main__':
    from scipy.linalg import eigvals
    verify()
    for mu in [24,30,36,48]:
        A,B,x=tangent(1,mu)
        w=np.sqrt(eigvals((-B@A).toarray()))
        assert np.linalg.norm(B@x)<1e-10
        growth=max(w.real)
        assert (growth>3 if mu<=30 else growth<1.e-4)
        print('Five-site growth at',mu,growth)
