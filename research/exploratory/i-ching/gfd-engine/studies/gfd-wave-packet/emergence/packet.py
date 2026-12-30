"""Lowest-band dispersion and propagation for the actual Field Lab cell and four port blocks."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import json, csv, subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy import sparse
from scipy.sparse.linalg import expm_multiply

ROOT=Path(__file__).resolve().parent
N=192  # periods of length 2 along x, zero transverse momentum
TIMES=np.arange(0,361,3)
X=np.arange(-N,N)
K=np.pi*np.fft.fftfreq(N)

def model(law):
    js="""const {Engine}=require('./engine')
const e=new Engine({count:5,kappa:1,omega:0,g:0,interface:process.argv[1]})
console.log(JSON.stringify([e.cells.sites.slice(1),[...e.H.v],[...e.H.j],[...e.H.ptr]]))"""
    t,v,j,p=json.loads(subprocess.check_output(['node','-e',js,law],cwd=ROOT.parent))
    h=sparse.csr_matrix((v,j,p),shape=(660,660)).toarray()
    assert np.array_equal(h,h.T)
    return np.array(t),h[:132,:132],np.array([h[:132,i*132:(i+1)*132] for i in range(1,5)])

def blocks(h,z):
    return np.block([[h,z],[z.conj().T,h]])

def study(law):
    t,h,m=model(law)
    def cross(a):
        return np.einsum('i,ijk->jk',a,m)
    def bloch(k):
        return blocks(h,cross(np.exp(1j*(t@k))))
    # Analytic derivatives of the Bloch matrix, second order perturbation theory.
    e,u=eigh(bloch(np.zeros(3)))
    u0=u[:,0]
    assert e[1]-e[0]>.1
    z=np.zeros_like(h)
    deriv=np.array([blocks(z,cross(1j*a)) for a in t.T])
    assert np.max(abs(deriv@u0@u0.conj()))<1e-12
    coupling=(deriv@u0)@u[:,1:].conj()
    D=np.empty((3,3))
    for a,b in np.ndindex(3,3):
        dd=blocks(z,cross(-t[:,a]*t[:,b]))
        D[a,b]=(.5*np.vdot(u0,dd@u0)+np.sum(coupling[a].conj()*coupling[b]/(e[0]-e[1:]))).real
    d=D.trace()/3
    assert d>0 and np.max(abs(D-np.eye(3)*d))<1e-12
    def band(k):
        v,y=eigh(bloch(k),subset_by_index=(0,0))
        return float(v[0]-e[0]),y[:,0]
    rays=[]
    for r in [.005,.02,.05,.1,.2,.4,.8]:
        c=[band(r*np.array(a)/np.linalg.norm(a))[0]/r**2 for a in ([1,0,0],[1,1,0],[1,1,1])]
        rays.append([r,*c])
    assert max(abs(np.array(rays[0][1:])-d))<5e-7
    print(law,'E0',round(e[0],10),'gap',round(e[1]-e[0],9),'D',round(d,10),'effective mass',round(1/(2*d),9),flush=True)
    # Actual lowest eigenvectors in the physical-position phase convention.
    # At |k|>1.45 the widest momentum distribution is below 1e-11 in amplitude.
    energy=np.zeros(N)
    states=np.zeros((N,264),complex)
    for j in range(N//2):
        if K[j]>1.45:continue
        energy[j],v=band([K[j],0,0])
        v*=np.exp(-1j*np.angle(np.vdot(u0,v)))
        states[j]=v
        if j:
            energy[-j]=energy[j]
            states[-j]=v.conj()
    states[:,132:]*=np.exp(1j*K[:,None])
    def position(a):
        return np.fft.fftshift(np.fft.ifft(a,axis=0,norm='ortho'),axes=0).reshape(2*N,132)
    # Independent real-space check. A_n couples to B_n and B_(n-1).
    onsite=blocks(h,cross(t[:,0]==1))
    shift=np.zeros((264,264))
    shift[:132,132:]=cross(t[:,0]==-1)
    off=sparse.kron(sparse.csr_matrix(np.roll(np.eye(N),1,axis=0)),shift,format='csr')
    H=sparse.kron(sparse.eye(N),onsite,format='csr')+off+off.T
    runs=[]
    for sigma in (4,8,12):
        for k0 in (0,.18):
            a=states*np.exp(-(sigma*(K-k0))**2)[:,None]
            a/=np.linalg.norm(a)
            def psi(time):
                return position(a*np.exp(-1j*time*energy)[:,None])
            if sigma==4 and k0:
                p=psi(0).ravel()
                tt=2.
                ref=expm_multiply((-1j*tt)*H,p)*np.exp(1j*tt*e[0])
                err=np.linalg.norm(ref-psi(tt).ravel())
                print('full spatial evolution L2 error at t=2',err,flush=True)
                assert err<1e-11
            frames=[]
            for time in TIMES:
                y=np.sum(abs(psi(time))**2,axis=1)
                assert abs(y.sum()-1)<1e-12
                mu=X@y
                sd=np.sqrt((X-mu)**2@y)
                # Continuum prediction has no parameters taken from simulated trajectories.
                pred=2*d*k0*time
                width=np.hypot(sigma,d*time/sigma)
                normal=np.exp(-.5*((X-pred)/width)**2)/(np.sqrt(2*np.pi)*width)
                tv=.5*np.sum(abs(y-normal))
                assert y[abs(X)>120].sum()<1e-8
                frames.append([mu,sd,pred,width,tv,np.round(y[96:289],10).tolist()])
            print(sigma,k0,'width at t=0',round(frames[0][1],6),'last',np.round(frames[-1][:5],7),flush=True)
            runs.append(dict(sigma=sigma,k0=k0,frames=frames))
    return dict(law=law,D=d,e0=e[0],gap=e[1]-e[0],mass=1/(2*d),rays=rays,runs=runs)

if __name__=='__main__':
    results=[study(s) for s in ('resolved','uniform')]
    with (ROOT/'packets.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['law','sigma','k0','time','center','width','predicted_center','predicted_width','total_variation'])
        for r in results:
            for run in r['runs']:
                for time,frame in zip(TIMES,run['frames']):
                    w.writerow([r['law'],run['sigma'],run['k0'],time,*frame[:5]])
    with (ROOT/'dispersion.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['law','E0','gap_at_origin','D','m_eff','k','edge_D','face_D','body_D'])
        for r in results:
            for row in r['rays']:
                w.writerow([r['law'],r['e0'],r['gap'],r['D'],r['mass'],*row])
    template=ROOT/'viewer.html'
    if template.exists():
        (ROOT/'wave-packet.html').write_text(template.read_text().replace('/*DATA*/',json.dumps(results,separators=(',',':'))))
