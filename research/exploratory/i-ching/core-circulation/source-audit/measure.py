from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from classical36 import G,Y,q,bulk,R,I,D,linear_cell,pairs
from reference.gfd64.model import chi
out=Path(__file__).resolve().parent
j=q.index((1,1,1))
t=G[:,j]
a=np.r_[t,np.zeros(70)]
b=np.r_[np.zeros(64),t,np.zeros(6)]
H=linear_cell()
zeta=np.exp(2j*np.pi/3)
v=np.sqrt(2)*(I+zeta.conjugate()*R+zeta*R.T)@Y[:,bulk.index(j)]/3
assert np.linalg.norm(R@v-zeta*v)<1e-12
print('Within surface [H_AA, extended cube parity] Frobenius norm',np.linalg.norm(H[:64,:64]@(I-2*D)-(I-2*D)@H[:64,:64]))
def rhs(_,y):
    h=H@y
    x=y[pairs]
    r=np.linalg.norm(x,axis=1)/np.sqrt(2)
    assert max(r)<1
    h[pairs]+=x*(r/(1-r))[:,None]
    return -1j*h
def run(tag,y0,end=8):
    y0=np.asarray(y0,dtype=complex)
    dy=rhs(0,y0)
    derivative=2*np.real(np.vdot(a,y0).conjugate()*(a@dy)-np.vdot(b,y0).conjugate()*(b@dy))
    ts=np.arange(round(100*end)+1)*.01
    sol=solve_ivp(rhs,[0,end],y0,t_eval=ts,method='DOP853',rtol=2e-12,atol=2e-15)
    assert sol.success
    y=sol.y
    x,z=a@y,b@y
    total=np.sum(abs(y)**2,axis=0)
    assert np.ptp(total)<1e-8
    M=abs(x)**2+abs(z)**2
    Q=abs(x)**2-abs(z)**2
    X=2*(x.conj()*z).real
    Yp=2*(x.conj()*z).imag
    assert max(abs(M*M-Q*Q-X*X-Yp*Yp))<1e-12
    core=y[128:]
    cap=(core.conj()*core[[1,2,0,4,5,3]]).imag
    turn=(np.min(cap,axis=0)>1e-8)|(np.max(cap,axis=0)<-1e-8)
    print(tag,'Qdot(0)',round(derivative,10),'Q range',min(Q),max(Q),'M range',min(M),max(M),'total',total[0],'co-rotations',sum(turn))
    np.savetxt(out/(tag+'.csv'),np.column_stack([ts,total,M,Q,X,Yp,turn]),delimiter=',',header='time,totalPower,TIME_sum,TIME_difference,coherence_real,coherence_imag,both_caps',comments='')
    return derivative,Q,M,turn
if __name__=='__main__':
    d,q1,m1,_=run('quarter',(a+1j*b)/np.sqrt(2))
    h,q2,m2,_=run('opposite',(a-1j*b)/np.sqrt(2))
    assert abs(d-2)<1e-12 and abs(h+2)<1e-12
    assert max(abs(q1+q2))<1e-10 and max(abs(m1-m2))<1e-10
    d,q0,m0,_=run('inphase',(a+b)/np.sqrt(2))
    assert max(abs(q0))<1e-11
    d,qq,mm,turn=run('chiral',np.r_[v*.75,np.zeros(70)])
    assert max(mm)<1e-20 and sum(turn[::2])==400
    d,qq,mm,_=run('pascal',.4*np.r_[chi,chi,np.zeros(6)])
    assert max(mm)<1e-20
