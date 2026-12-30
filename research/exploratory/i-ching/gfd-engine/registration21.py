"""Symmetry-protected local agreement tests and residual source information."""
from itertools import combinations
import numpy as np
from reference.gfd64.model import T,act,f,c,u
from hold20 import lattice,POWER
from mirror20 import even
from relay21 import prepare,simulate

SITES=(0,3,13)
EPS=.005
FIXED=np.flatnonzero(np.tile((f>=2)&(c>=2)&(u>=2),2))

def check_symmetry(depth):
    xyz,_,h,contacts=lattice(depth)
    z=prepare(depth)
    lookup={tuple(x):i for i,x in enumerate(xyz)}
    H=(18*h).rint().astype('int64')
    assert abs(18*h-H).max()<1e-12
    edges={tuple(sorted(q)) for q in contacts}
    for p in ((1,0,2,3),(0,1,3,2)):
        O=T.T@T[list(p)]//4
        assert np.array_equal(T@O,T[list(p)])
        sites=np.array([lookup[tuple(x)] for x in xyz@O])
        assert sites[0]==0
        if p[0]==1:
            assert np.array_equal(sites[list(SITES)],SITES)
        perm=act(p).argmax(axis=0)
        local=np.r_[perm,64+perm,128,129+abs(O).argmax(axis=1)]
        if p[0]==1:
            assert np.array_equal(FIXED,np.where(local[:128]==np.arange(128))[0])
        ix=(132*sites[:,None]+local).ravel()
        signs=np.tile(np.r_[np.ones(129,int),O.sum(axis=1)],len(sites))
        assert {tuple(sorted(row)) for row in ix[contacts]}==edges
        a=H[ix,:][:,ix].tocoo()
        a.data*=signs[a.row]*signs[a.col]
        assert (a.tocsr()-H).nnz==0
        target=z[:,[0,2,1,3]] if p[0]==1 else z
        assert np.array_equal(signs[:,None]*z[ix],-target)

def series(q):
    tiles=q[:,:128]/np.sqrt(POWER)
    def dist(i,j):
        a,b=tiles[:,:,i],tiles[:,:,j]
        ip=np.sum(a.conj()*b,axis=1)
        phase=np.divide(ip.conj(),abs(ip),out=np.ones_like(ip),where=abs(ip)>1e-15)
        return np.linalg.norm(a-phase[:,None]*b,axis=1)
    allmsg=np.min([dist(i,j) for i,j in combinations(range(4),2)],axis=0)
    amp=even(q)
    odd=np.sqrt(np.maximum(0,np.sum(abs(tiles[:,:,1])**2,axis=1)-amp[:,1]**2))
    assert np.max(abs(dist(1,2)-2*np.minimum(amp[:,1],odd)))<1e-7
    fixed=tiles[:,FIXED]
    assert np.max(abs(fixed[:,:,[0,3]]))<1e-10
    assert np.max(abs(fixed[:,:,1]+fixed[:,:,2]))<1e-10
    assert amp[:,[0,3]].max()<1e-10
    assert np.max(abs(amp[:,1]-amp[:,2]))<1e-10
    return dict(fixed=np.linalg.norm(fixed[:,:,1],axis=1),even=amp[:,1],
                all=allmsg,order=dist(1,2),same=dist(0,3))

def windows(t,v,threshold):
    good=(v>threshold).astype(int)
    change=np.diff(np.r_[0,good,0])
    return [(float(t[a]),float(t[b-1])) for a,b in zip(np.flatnonzero(change==1),np.flatnonzero(change==-1))]

def analyze(t,z):
    out=[]
    for site in SITES:
        q=z[:,site]
        data=series(q)
        if site==0:
            face=q[:,:128].reshape(len(q),8,16,4).sum(axis=2)/4
            for k,a in [('face',face),('origin',q[:,128:])]:
                assert np.max(abs(a[:,:,[0,3]]))<1e-10
                assert np.max(abs(a[:,:,1]+a[:,:,2]))<1e-10
                data[k]=np.linalg.norm(a[:,:,1],axis=1)/np.sqrt(POWER)
        out.append(dict(site=site,**{k:v.tolist() for k,v in data.items()}))
    return dict(t=t.tolist(),sites=out,epsilon=EPS)

def metadata():
    return analyze(*simulate())

if __name__=='__main__':
    for depth in (2,3):
        check_symmetry(depth)
        t,z=simulate(depth=depth)
        obj=analyze(t,z)
        print('depth',depth,flush=True)
        for row in obj['sites']:
            for k,V in row.items():
                if k=='site':continue
                v=np.array(V)
                print(row['site'],k,'peak',round(float(v.max()),6),'windows',windows(t,v,2*EPS),flush=True)
        common=np.min([row['fixed'] for row in obj['sites']],axis=0)
        shared=windows(t,common,2*EPS)
        print('All fixed',shared,flush=True)
        assert len(shared)>1 and shared[-1][-1]==12
        assert abs(shared[0][0]-{2:9.35,3:8.45}[depth])<1e-8
        for row in obj['sites']:
            fixed=np.array(row['fixed'])
            assert np.all(fixed<=np.array(row['even'])+1e-9)
            assert np.all(np.array(row['all'])[fixed>2*EPS]>2*EPS)
            assert max(fixed)>2*EPS
    print('PASS exact equivariance and local read identities')
