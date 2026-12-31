"""Run with PYTHONPATH pointing at the GFD Study 36 engine source."""
import numpy as np
from scipy.integrate import solve_ivp
from classical36 import G, q, Y, bulk, R, I, E, S, D, T, pairs, linear_cell, block_diag, expm
from gravity_units import alpha
from swirl import loop, tail
z=np.exp(2j*np.pi/3)
P=(I+z.conjugate()*R+z*R.T)/3
r=np.sqrt(2)*P@Y
H=linear_cell()
Rc=np.eye(6)[:,[2,0,1,5,3,4]]
rot=block_diag(R,R,Rc)
norm=np.linalg.norm
assert norm(rot@H-H@rot)<1e-12 and norm(R@r-z*r)<1e-12
assert norm(r.conj().T@r-np.eye(19))<1e-12
assert norm(E@r-r.conj()@(G[:,bulk].T@E@G[:,bulk]))<1e-12
print('Direct core read singular values',np.linalg.svd(H[128:,:64]@r,compute_uv=False))
i=bulk.index(q.index((1,1,1)))
x=r[:,i]
g=G[:,bulk[i]]
print('111 target on face 0',norm(x[:16]),'core',H[128:,:64]@x)
def hybrid(a):
    L=(np.cos(a)*Y+1j*np.sin(a)*np.sqrt(2)*r.imag)@G[:,bulk].T
    h=1j*(L-L.conj().T)
    h2=block_diag(h,h)+np.kron([[0,-1j],[1j,0]],T)
    for A in [S,I-2*D]:
        b=block_diag(A,A)
        assert norm(h2@b-b@h2)<1e-12
    for s in [0,-1]:
        d=I+(s-1)*D
        theta,phi=np.arccos(np.sqrt(alpha)),0.19
        U=expm(-1j*(theta*h2+phi*block_diag(d,d)))
        det=np.linalg.det(G.T@U[:64,:64]@G)
        assert abs(det/(np.cos(theta)**21*np.exp(-1j*phi*(17+4*s)))-1)<1e-11
        assert norm(U[64:,:64]@G[:,bulk])<1e-12
        assert norm(U[:64,:64]@g-np.exp(-1j*phi*s)*(np.cos(theta)*g+np.sin(theta)*L@g))<1e-12
for a in [-np.pi/4,0,np.pi/4]:hybrid(a)
def simulate(name,v,cut='full',contact=1,rtol=2e-11):
    h=H.copy()
    if cut=='no bypass':h[:64,64:128]=h[64:128,:64]=0
    if cut=='no core':h[128:,:128]=h[:128,128:]=0
    def rhs(t,y):
        F=h@y
        load=norm(y[pairs],axis=1)/np.sqrt(2)
        assert max(load)<1
        F[pairs]+=(contact*load/(1-load))[:,None]*y[pairs]
        return -1j*F
    ts=np.arange(1,401)/50
    init=np.zeros(134,complex)
    init[:64]=.75*v
    sol=solve_ivp(rhs,(0,8),init,method='DOP853',t_eval=ts,rtol=rtol,atol=.001*rtol)
    assert sol.success
    y=sol.y
    assert np.max(abs(norm(y,axis=0)**2-.75**2))<1e-9
    if name in ['plus','minus']:assert norm(rot@y-(z if name=='plus' else z.conjugate())*y)<1e-8
    A,B,O=slice(0,64),slice(64,128),slice(128,134)
    def flux(a,b):return -2*(y[a].conj()*(h[a,b]@y[b])).sum(axis=0).imag
    inlet,outlet,direct=flux(A,O),flux(O,B),flux(A,B)
    def bond(u,v):return -2*h[u,v,None]*(y[u].conj()*y[v]).imag
    a,b=bond(loop-64,tail-64),bond(loop,tail)
    plus=np.arange(128,131)
    minus=plus+3
    top=bond(plus,np.roll(plus,-1))
    bot=bond(minus,np.roll(minus,-1))
    eps=1e-8
    def sign(j):return (j.min(axis=0)>eps)*1-(j.max(axis=0)<-eps)*1
    flow=sign(np.array([inlet,outlet]))
    caps=sign(np.vstack([top,bot]))
    rings=sign(np.vstack([a,b]))
    ok=(flow!=0)&(caps!=0)&(rings!=0)
    print(name,cut,contact,'caps, through+, through-, both caps and through+, through-, TIME pair, all',np.count_nonzero(caps),sum(flow>0),sum(flow<0),sum((caps!=0)&(flow>0)),sum((caps!=0)&(flow<0)),np.count_nonzero(rings),sum(ok))
    if ok.any():
        idx=np.argmax(np.min(abs(np.vstack([a,b,top,bot,inlet,outlet])),axis=0)*ok)
        print('best',ts[idx],inlet[idx],outlet[idx],direct[idx],top[0,idx],bot[0,idx],a[:,idx].min(),b[:,idx].min(),a[:,idx].max(),b[:,idx].max())
    lo,hi=slice(131,134),slice(128,131)
    axial=flux(lo,hi)
    assert np.max(abs(axial+np.imag(np.sum(y[lo].conj()*y[hi],axis=0))))<1e-10 if name in ['plus','minus'] else True
    ta,tb=slice(0,16),slice(64,80)
    return np.array([ts,inlet,outlet,direct,flux(slice(131,134),slice(128,131)),top.mean(axis=0),bot.mean(axis=0),a.min(axis=0),a.max(axis=0),b.min(axis=0),b.max(axis=0),flow,caps,rings,flux(ta,lo),flux(hi,tb),flux(A,lo),flux(hi,B),flux(ta,O),flux(O,tb),top.min(axis=0),top.max(axis=0),bot.min(axis=0),bot.max(axis=0)]).T
if __name__=='__main__':
    for cut in ['full','no bypass','no core']:
        for label,v in [('plus',x),('minus',x.conj()),('standing',Y[:,i]),('gate',g),('mixed',np.sqrt(alpha)*g+np.sqrt(1-alpha)*x)]:
            rows=simulate(label,v,cut)
            if cut=='full' and label=='plus':
                print('t=1',rows[49])
                fine=simulate(label,v,cut,rtol=1e-12)
                print('max difference',np.max(abs(fine-rows)))
            if cut=='full' and label=='minus':
                print('t=1',rows[49])
