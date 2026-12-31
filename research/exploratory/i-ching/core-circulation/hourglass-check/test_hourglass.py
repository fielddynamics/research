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
def simulate(name,v,cut='full',contact=1,rtol=2e-11,swap=False):
    h=H.copy()
    if cut=='no bypass':h[:64,64:128]=h[64:128,:64]=0
    if cut=='no core':h[128:,:128]=h[:128,128:]=0
    if cut=='no corners':
        from transfer31 import B as base
        h[128:,:128]=base
        h[:128,128:]=base.T
    def rhs(t,y):
        F=h@y
        load=norm(y[pairs],axis=1)/np.sqrt(2)
        assert max(load)<1
        F[pairs]+=(contact*load/(1-load))[:,None]*y[pairs]
        return -1j*F
    ts=np.arange(1,401)/50
    init=np.zeros(134,complex)
    init[64:128] = .75*v if swap else 0
    if not swap: init[:64]=.75*v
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
    lo,hi=slice(131,134),slice(128,131)
    axial=flux(lo,hi)
    if name in ['plus','minus']:
        assert np.max(abs(axial+np.imag(np.sum(y[lo].conj()*y[hi],axis=0))))<1e-10
        orientation=1 if name=='plus' else -1
        for indices,curr in [(lo,bot),(hi,top)]:
            assert np.max(abs(curr-orientation*np.sqrt(3)/2*abs(y[indices])**2))<1e-10
    ta,tb=slice(0,16),slice(64,80)
    return np.array([ts,inlet,outlet,direct,axial,top.mean(axis=0),bot.mean(axis=0),a.min(axis=0),a.max(axis=0),b.min(axis=0),b.max(axis=0),flow,caps,rings,flux(ta,lo),flux(hi,tb),flux(A,lo),flux(hi,B),flux(ta,O),flux(O,tb),top.min(axis=0),top.max(axis=0),bot.min(axis=0),bot.max(axis=0)]).T

def linear_check():
    # 6 QJ and 2 W are integer. Check the cyclic spaces over integers.
    from transfer31 import J,axes,S as surf,W
    d=(6*np.eye(6,dtype=int)-np.ones((6,6),dtype=int)-3*axes@axes.T)@J
    a=np.rint(np.array([x.real*np.sqrt(192),x.imag*8]).T).astype(int)
    assert norm(a[:,0]/np.sqrt(192)+1j*a[:,1]/8-x)<1e-12
    v=np.column_stack((np.r_[a,np.zeros_like(a)],np.rint(2*W.T).astype(int))).astype(object)
    s=surf.astype(int).astype(object)
    assert np.array_equal(s,surf)
    for _ in range(128):
        assert not (d@v).any()
        v=s@v
    print('Exact zero extra-mode drive in the linear 111 release')

if __name__=='__main__':
    linear_check()
    from pathlib import Path
    out=Path(__file__).resolve().parent
    header='time,A_to_core,core_to_B,direct_A_to_B,negative_to_positive,positive_swirl,negative_swirl,A_TIME_min,A_TIME_max,B_TIME_min,B_TIME_max,chamber_sign,caps_sign,both_TIME_sign,A_TIME_to_negative,positive_to_B_TIME,A_to_negative,positive_to_B,A_TIME_to_core,core_to_B_TIME,positive_min,positive_max,negative_min,negative_max'
    def report(tag,y):
        np.savetxt(out/(tag+'.csv'),y,delimiter=',',header=header,comments='')
        print(tag, 'peak absolute waist current',np.max(abs(y[:,4])))
        for cols in [[1,4,2],[1,4,2,14,15]]:
            forward=(y[:,cols].min(axis=1)>1e-8)
            backward=(y[:,cols].max(axis=1)<-1e-8)
            turn=y[:,12]!=0
            print('columns',cols,'co-rotation, forward with swirl, reverse with swirl, both TIME loops same sign',sum(turn),sum(turn&forward),sum(turn&backward),sum(y[:,13]!=0))
    base=simulate('plus',x)
    report('plus',base)
    fine=simulate('plus',x,rtol=1e-12)
    print('tighter integration difference',np.max(abs(fine-base)))
    assert np.max(abs(fine-base))<1e-9
    minus=simulate('minus',x.conj())
    report('minus',minus)
    np.testing.assert_allclose(minus[:,1:5],base[:,1:5],atol=1e-10,rtol=0)
    np.testing.assert_allclose(minus[:,5:7],-base[:,5:7],atol=1e-10,rtol=0)
    mirror=simulate('plus',x,swap=True)
    report('parity',mirror)
    np.testing.assert_allclose(mirror[:,[1,2,3,4,5,6]],base[:,[2,1,3,4,6,5]]*[-1,-1,-1,-1,1,1],atol=1e-10,rtol=0)
    for tag,v in [('standing',Y[:,i]),('gate',g),('mixed',np.sqrt(alpha)*g+np.sqrt(1-alpha)*x)]:
        report(tag,simulate(tag,v))
    for cut,contact in [('full',0),('no bypass',1),('no corners',1)]:
        data=simulate('plus',x,cut,contact)
        report(cut.replace(' ','_') if contact else 'linear',data)
        if not contact or cut=='no corners':assert np.max(abs(data[:,4]))<1e-10
