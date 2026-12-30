"""Which physical edges deliver the synchronized agreement signal?"""
from fractions import Fraction
from math import factorial
import numpy as np
from scipy.integrate import solve_ivp
from hold20 import lattice,force,budgets,block
from mirror20 import SWAP,even
from reference.gfd64.model import chi,c

# Symmetry under 0<->1 keeps both equal launches reflection-odd.
# The two unequal messages have the same reflection-even norm.
TRUNK=((0,3),)
LAST=((3,13),)
SIDES=((13,25),(13,32),(13,37))
ROUTES={'intact':(),'cut03':TRUNK,'cut313':LAST,'direct':SIDES}

def operator(depth,cut):
    _,_,h,p=lattice(depth)
    q=h.tocoo(copy=True)
    a,b=q.row//132,q.col//132
    for i,j in cut:
        mask=((a==i)&(b==j))|((a==j)&(b==i))
        assert mask.any()
        q.data[mask]=0
    H=q.tocsr()
    H.eliminate_zeros()
    assert (H-H.T).nnz==0
    return H,p

def launch01(n):
    u=np.zeros(n,dtype=int)
    u[132:196]=chi*np.where(c==1,-1,1)
    u[264:328]=chi
    assert u@u==48
    return u

def fronts(depth,cut=(),limit=14,fixed_only=False):
    """Breadth-first expansion of the shortest-hop coefficients using integers."""
    h,_=operator(depth,cut)
    h=h.tocsc()
    weights=np.rint(18*h.data).astype(int)
    assert np.max(abs(18*h.data-weights))<1e-12
    x=launch01(h.shape[0])
    layer={int(i):int(x[i]) for i in np.flatnonzero(x)}
    seen=set(layer)
    out={}
    for k in range(limit+1):
        if not layer: break
        for site in (0,3,13):
            origin=132*site
            targets=FIXED if fixed_only else range(128)
            if site in out or not any(origin+i in layer for i in targets):
                continue
            v=[layer.get(origin+i,0)+layer.get(origin+64*(i//64)+int(SWAP[i%64]),0)
               for i in range(128)]
            den=4*48*(18**k*factorial(k))**2
            out[site]=(k,Fraction(sum(v[i]**2 for i in targets),den),v)
        if len(out)==3:break
        nex={}
        for i,a in layer.items():
            for j in range(h.indptr[i],h.indptr[i+1]):
                u=int(h.indices[j])
                if u not in seen:
                    nex[u]=nex.get(u,0)+int(weights[j])*a
        layer=nex
        seen.update(layer)
    return out

FIXED=np.flatnonzero(SWAP==np.arange(64))
assert len(FIXED)==8
FIXED=np.r_[FIXED,64+FIXED]
def fixed(q):
    return np.linalg.norm(q[:,FIXED],axis=1)/np.sqrt(6)

def run(depth,cut=(),g=1,duration=12):
    """Independent single-column solve, including the original contact law."""
    h,p=operator(depth,cut)
    init=launch01(h.shape[0]).astype(complex)[:,None]/np.sqrt(8)
    times=np.linspace(0,duration,round(duration*20)+1)
    def rhs(t,x):
        return -1j*force(x[:,None],h,p,g).ravel()
    sol=solve_ivp(rhs,(0,duration),init.ravel(),t_eval=times,method='DOP853',
                  atol=1.e-13,rtol=2.e-10)
    assert sol.success
    P,E,_=budgets(init,h,p,g)
    for i in range(0,len(times),20):
        x,y,_=budgets(sol.y[:,i:i+1],h,p,g)
        assert abs(x[0]-P[0])<1e-7 and abs(y[0]-E[0])<2e-6
    out={}
    for j in (0,3,13):
        y=sol.y[block(j)].T[:,:,None]
        out[j]=np.stack((even(y)[:,0],fixed(y)[:,0]))
        assert np.all(out[j][1]<=out[j][0]+1e-12)
    return times,out

def metadata():
    runs={}
    for tag,cut in ROUTES.items():
        t,runs[tag]=run(3,cut)
    _,tree=run(2)
    _,linear=run(3,g=0)
    _,small=run(2,TRUNK,duration=1)
    assert np.max(small[3])==np.max(small[13])==0
    scans=dict(tree=tree[13],linear=linear[13],onward=runs['intact'][3],
               onwardCut=runs['cut03'][3],**{k:v[13] for k,v in runs.items()})
    fixed_reads={'fixed'+k[0].upper()+k[1:]:v[1].tolist() for k,v in scans.items()}
    return dict(t=t.tolist(),**fixed_reads,**{k:v[0].tolist() for k,v in scans.items()})

def audit():
    from relay21 import prepare,simulate,operator as relay_operator
    for depth in [2,3]:
        assert np.allclose(prepare(depth)[:,1],launch01(132*len(lattice(depth)[0]))/np.sqrt(8))
    for cut in ROUTES.values():
        assert (operator(3,cut)[0]-relay_operator(3,cut)[0]).nnz==0
    tree=fronts(2)
    assert [tree[j][0] for j in (0,3,13)]==[2,5,8]
    assert 3 not in fronts(2,TRUNK) and 13 not in fronts(2,LAST)
    paths={key:fronts(3,cut) for key,cut in ROUTES.items()}
    tiles={key:fronts(3,cut,fixed_only=True) for key,cut in ROUTES.items()}
    for site,k,q in [(0,2,Fraction(7,108)),(3,5,Fraction(7,157464)),(13,8,Fraction(8047,404983551168))]:
        assert paths['intact'][site][:2]==(k,q)
    for site,k,q in [(0,3,Fraction(98,2187)),(3,5,Fraction(97,8857350)),(13,8,Fraction(49,20662426080))]:
        assert tiles['intact'][site][:2]==(k,q)
    assert paths['direct'][13]==tree[13]
    assert paths['cut03'][13]==paths['cut313'][13]
    assert tiles['cut03'][13][:2]==tiles['cut313'][13][:2]==(9,Fraction(13793,41004584555760))
    assert paths['cut03'][3][0]==11
    x,y,z=[np.array(paths[key][13][2],dtype=object) for key in ('direct','cut03','intact')]
    assert np.array_equal(x+y,z) and x@y==0 and not any(y[FIXED])
    print('PASS exact shortest powers, fixed-tile delay and orthogonal decomposition',flush=True)
    d=metadata()
    for key in ['tree','intact','direct','cut03','cut313','onward','onwardCut','linear']:
        for name in [key,'fixed'+key[0].upper()+key[1:]]:
            y=np.asarray(d[name])
            idx=np.flatnonzero(y>.01)
            print(name,'peak',y.max(),'first',d['t'][idx[0]] if idx.size else None,flush=True)
    assert max(d['fixedCut03'])<.01<max(d['fixedDirect'])
    assert max(d['fixedCut313'][:-1])<.01<d['fixedCut313'][-1]
    t,z=simulate(depth=2,duration=12,rtol=2e-11)
    for func,key in [(even,'tree'),(fixed,'fixedTree')]:
        obs=func(z[:,13])
        assert np.max(obs[:,[0,3]])<1.e-9
        assert np.max(abs(obs[:,[1,2]]-np.array(d[key])[:,None]))<1.e-7
    print('PASS four-word independent integration and route controls')

if __name__=='__main__':
    audit()
