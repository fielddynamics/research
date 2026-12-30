"""A balanced four-leaf experiment, using the same native cells and diamond bonds."""
import numpy as np
from scipy.integrate import solve_ivp
from relay21 import lattice,operator,block,force,chi,c,budgets,POWER
from reference.gfd64.model import act

LEAVES=(11,12,14,15)
REPS=(0,1,3,5,6,7,15)
def seed(depth,words,phase=0.):
    x=np.zeros((lattice(depth)[2].shape[0],len(words)),complex)
    for j,i in enumerate(LEAVES):
        mark=1-2*((c[:,None]==1-j%2)*((np.array(words)[None,:]>>j)&1))
        x[block(i)][64:128]=mark*chi[:,None]*np.exp(1j*phase*(j>=2))/4
    return x

def run(depth=2,words=REPS,phase=0.,g=1.,duration=12,rtol=2e-10,cut=(),keep=None):
    h,p=operator(depth,cut)
    if keep is not None:
        # Diagnostic only. Filter the two last links symmetrically.
        if depth!=2 or keep not in (1,-1):raise ValueError('Tree only')
        s=act([1,0,2,3])
        proj=np.eye(132)
        proj[:64,:64]=proj[64:128,64:128]=(np.eye(64)+keep*s)/2
        h=h.tolil()
        for i in (3,4):
            link=h[:132,block(i)].toarray()@proj
            h[:132,block(i)]=link
            h[block(i),:132]=link.T
        h=h.tocsr()
        assert (h-h.T).nnz==0
    x=seed(depth,words,phase)
    pw,en,_=budgets(x,h,p,g)
    assert np.ptp(en)<1e-10 and np.max(abs(pw-POWER))<1e-10
    def rhs(t,z):
        return -1j*force(z.reshape(x.shape),h,p,g).ravel()
    t=np.linspace(0,duration,round(duration*20)+1)
    sol=solve_ivp(rhs,(0,duration),x.ravel(),method='DOP853',rtol=rtol,atol=rtol*.001,t_eval=t)
    assert sol.success
    z=sol.y.T.reshape(len(t),-1,132,len(words))
    for q in z[::20]:
        a,b,_=budgets(q.reshape(x.shape),h,p,g)
        assert max(abs(a-pw))<1e-6 and max(abs(b-en))<2e-6
    return t,z

def origin(z):
    a,x,y,w=z[:,0,128:].transpose(1,0,2)/np.sqrt(POWER)
    return np.stack([np.hypot(abs(a),abs(x)),abs(y+w)/np.sqrt(2),abs(y-w)/np.sqrt(2)],axis=-1)

def projections(z):
    y=z[:,0,:128].reshape(len(z),2,64,-1)
    s=act([1,0,2,3]).argmax(axis=0)
    u=act([0,1,3,2]).argmax(axis=0)
    return np.stack([np.linalg.norm(((y+a*y[:,:,s]+b*y[:,:,u]+a*b*y[:,:,s[u]])/4).reshape(len(z),128,-1),axis=1)/np.sqrt(POWER)
        for a,b in [(1,1),(-1,1),(1,-1)]],axis=-1)
if __name__=='__main__':
    t,z=run()
    for curves in (origin(z),projections(z)):
        print('peaks',curves.max(axis=0),'minima peak',curves.min(axis=2).max(axis=0))
        print(curves[::20,1])
