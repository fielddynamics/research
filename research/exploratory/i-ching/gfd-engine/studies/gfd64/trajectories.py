from model import *
from sweeps import N
from scipy.sparse import block_diag
from scipy.integrate import solve_ivp
from scipy.sparse import csr_matrix
H=full()
K=csr_matrix(H)
clock=block_diag([N,N,np.zeros((4,4))],format="csr")
loop=np.array([4,6,3,9,8,11,1,14,12,13,2,7])
def flow(x):
    z=loop
    w=np.roll(z,-1)
    return -2*np.imag(np.conj(x[z])*H[z,w].reshape((12,)+(1,)*(x.ndim-1))*x[w])
cp=np.vstack([contacts,64+contacts])
def radii(x):
    return np.sqrt(np.mean(abs(x[cp])**2,axis=1))
def excess(r):
    return -np.log1p(-r)-r-r*r/2
def energy(x,omega=0):
    return (x.conj()*((K+omega*clock)@x)).sum(axis=0).real +4*np.sum(excess(radii(x)),axis=0)
def rhs(t,x,omega=0):
    r=radii(x)
    assert np.max(r)<1
    out=K@x
    if omega: out+=omega*(clock@x)
    out[cp]+=x[cp]*(r/(1-r))[:,None]
    return -1j*out
def trial(end,tol,omega):
    x=np.r_[np.zeros(64),standard(),np.zeros(4)].astype(complex)
    y=solve_ivp(lambda t,w:rhs(t,w,omega),[0,end],x,rtol=tol,atol=tol*.01,method='DOP853',t_eval=np.linspace(0,end,round(end*100)+1))
    assert y.success
    z=y.y
    print('error N,E',np.max(abs((abs(z)**2).sum(axis=0)-8)),np.max(abs(energy(z,omega)-energy(x,omega))))
    a=chi@z[:64]/24
    b=chi@z[64:128]/24
    signed=3*(abs(a)**2+abs(b)**2)
    print('standard N,E,r0',np.vdot(x,x),energy(x,omega),max(radii(x)))
    print('peak signed power fraction, time',signed.max(),y.t[signed.argmax()])
    print('peak radius',np.max(radii(z)),'peak read',np.max(abs(read(z[:64]))),np.max(abs(read(z[64:128]))))
    print('max loop A',np.max(abs(flow(z).sum(axis=0))))
    return z
if __name__=='__main__':
    samples=[]
    for omega in (0,1):
        print('clock coefficient',omega)
        z=trial(32,1e-10,omega)
        w=trial(32,2e-12,omega)
        samples.append(300*(abs(chi@w[:64]/24)**2+abs(chi@w[64:128]/24)**2))
        print('max difference',np.max(abs(w-z)))
        assert np.max(abs(w-z))<1e-5
        assert np.max(abs(energy(w,omega)-energy(w[:,0],omega)))<1e-7
        assert np.max(abs(read(w[64:128])))<1e-8
    from pathlib import Path
    np.savetxt(Path(__file__).with_name('power.csv'),np.column_stack([np.arange(len(samples[0]))*.01,*samples]),delimiter=',',header='time,percent_omega0,percent_omega1',comments='',fmt='%.10g')
