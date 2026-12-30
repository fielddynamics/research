"""Phase and cycle averages of the unforced weak-packet experiment."""
import numpy as np
from scipy.integrate import solve_ivp
from probe17 import MU
from equivalence import packet
from localized17 import localized,tangent

def periods(depth=2,cycles=8):
    sites,_,h,_,_=localized(depth,MU)
    A,B,_=tangent(depth,MU)
    n=h.shape[0]
    axis=np.repeat(sites@sites[5]/np.sqrt(8),132)
    w=packet(h)[:,2:4]
    # Two quadratures per packet suffice to reconstruct any phase.
    Y=np.column_stack((w,1j*w))
    v=np.vstack((Y.real,Y.imag,Y.real,Y.imag))
    def rhs(_,x):
        p,q,r,s=np.split(x.reshape(-1,4),4)
        return np.vstack((B@q,-A@p,h@s,-h@r)).ravel()
    ts=np.arange(cycles+1)*(2*np.pi/MU)
    sol=solve_ivp(rhs,(0,ts[-1]),v.ravel(),t_eval=ts,method='DOP853',rtol=1e-10,atol=1e-13)
    assert sol.success
    rows=[]
    for j,(t,y) in enumerate(zip(ts,sol.y.T)):
        if j==0:continue
        x=y.reshape(2,2,n,2,2)
        dx=rhs(None,y).reshape(x.shape)
        def average(N):
            ang=np.arange(N)*np.pi/N
            weights=np.stack((np.cos(ang),np.sin(ang)))
            # 2x2 quadratic forms per preparation. Normalize each centroid
            # before averaging, including the derivative of the norm.
            def product(left,right,measure):
                gram=np.einsum('dqnap,dqnbp,n->dpab',left,right,measure,optimize=True)
                return np.einsum('dpab,aj,bj->dpj',gram,weights,weights)
            one=np.ones(n)
            norm=product(x,x,one)
            pos=product(x,x,axis)/norm
            vel=2*(product(x,dx,axis)-pos*product(x,dx,one))/norm
            return np.mean(vel[0]-vel[1],axis=-1)/t
        result=average(32)
        assert np.max(abs(result-average(16)))<1e-9
        rows.append(dict(cycles=j,t=t,a=float(result[0]),b=float(result[1])))
    return rows

def metadata():
    rows=periods()
    assert rows[3]['a']<rows[3]['b']<0 and rows[-1]['a']>0>rows[-1]['b']
    return rows

if __name__=='__main__':
    a=metadata()
    for depth in (2,3,4):
        rows=a if depth==2 else periods(depth)
        for x,y in zip(a,rows):
            assert max(abs(x[k]-y[k]) for k in ('a','b'))<3e-5
            print(depth,y,flush=True)
    print('PASS phase quadrature, cycle averages and three cluster sizes')
