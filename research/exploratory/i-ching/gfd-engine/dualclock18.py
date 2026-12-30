"""Simultaneous exchange and reference clocks at fixed power and energy."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.sparse import csr_matrix
from reference.gfd64.model import f,c,u,chi,contacts,full
from ticks18 import row

H=full()
def odd(v):
    return np.r_[v,-v,np.zeros(4,dtype=int)]

D2=odd((f==c)*(1+2*(f==u)))
D6=odd((f==c)*(2*(f==u)-1))
SA=np.r_[chi,np.zeros(68,dtype=int)]
SB=np.r_[np.zeros(64,dtype=int),chi,np.zeros(4,dtype=int)]
pairs=np.vstack((contacts,contacts+64))

def setup(R):
    if not .05<=R<=.93:
        raise ValueError('Outside fixed-energy demonstration')
    P=24*R**2
    E=3*P+48*(-np.log1p(-R)-R-R**2/2)
    six=(152-E-2*(32-P))/4
    two=32-P-six
    assert min(two,six)>0
    a,b=np.sqrt(two/96),np.sqrt(six/32)
    x=R*SB+a*D2+b*D6
    assert abs(x@x-32)<1e-12 and abs(x@H@x+E-3*P-152)<1e-10
    return x,a,b

def reference(R,duration=4,steps=160,scale=1.):
    x,a,b=setup(R)
    h=csr_matrix(H)
    def rhs(_,z):
        y=h@z
        q=z[pairs]
        r=np.linalg.norm(q,axis=1)/np.sqrt(2)
        assert r.max()<1
        y[pairs]+=q*(r/(1-r))[:,None]
        return -1j*scale*y
    t=np.linspace(0,duration,steps+1)
    sol=solve_ivp(rhs,(0,duration),x.astype(complex),method='DOP853',rtol=2e-12,atol=1e-14,t_eval=t)
    assert sol.success
    q=sol.y
    ref=((3*a+b)**2-abs(q[0])**2)/(12*a*b)
    assert max(abs(ref-np.sin(2*scale*t)**2))<1e-9
    arr=abs(SA@q/(24*R))**2
    stay=abs(SB@q/(24*R))**2
    assert max(abs(arr+stay-1))<1e-9
    return [dict(t=v,ref=s,arr=w) for v,s,w in zip(t,ref,arr)]

def metadata():
    return [dict(R=r,rows=reference(r)) for r in [.5,.9,.925,.92566,.92568,.93]]

def audit():
    h2=(2*H).astype(int)
    assert np.array_equal(h2,2*H)
    assert np.array_equal(h2@D2,4*D2) and np.array_equal(h2@D6,12*D6)
    assert not np.any(D2[pairs]) and not np.any(D6[pairs])
    V=np.column_stack((SA,SB,D2,D6))
    assert np.array_equal(V.T@V,np.diag([24,24,96,32]))
    assert np.array_equal(h2@SA,6*SA-4*SB) and np.array_equal(h2@SB,6*SB-4*SA)
    for case in metadata():
        r=case['R']
        target=row(r)
        end=reference(r,duration=target['peak'],steps=1)[-1]
        print('R, peak, A share, reference',r,end['t'],end['arr'],end['ref'])
        assert abs(end['arr']-target['share'])<1e-7
    base=reference(.9,duration=2)
    control=reference(.9,duration=4,scale=.5)
    for key in ('arr','ref'):
        assert max(abs(a[key]-b[key]) for a,b in zip(base,control))<1e-9
    print('PASS integer modes, P=32 E=152, native clocks and uniform rescaling control')

if __name__=='__main__':
    audit()
