"""Carrier energy and power response with common phase isolated. See ENERGY17.md."""
import numpy as np
from scipy.linalg import solve, block_diag
from acoustic import H, zero
from reference.gfd64.model import T
from pattern17 import background, matrix
from vortex17 import carrier, tangent

# Walsh inversion recovers the four individual port matrices.
ports=np.array([(H(1,zero).real-H(0,zero).real+
                 sum(c*H(1,n*np.pi/2).imag for c,n in zip(s,np.eye(3))))[:132,132:]/4 for s in T])


class Response:
    def __init__(self,name):
        self.name=name
        if name=='vortex':
            self.mu=30.
            z=carrier(self.mu)
            M=tangent(z,self.mu)
            self.W=ports
        elif name=='pattern':
            u,self.mu,L,D=background(6.)
            z=u*np.sqrt(6.)
            B=matrix().real+L
            M=block_diag(B+D,B)
            self.W=-T[:,0,None,None]*ports
        else:
            raise ValueError(name)
        self.w=np.r_[z.real,z.imag]
        self.e=e=np.r_[-z.imag,z.real]/np.linalg.norm(z)
        # Keep the perpendicular block intact. Correct only the phase residual.
        err=M@e
        assert np.linalg.norm(err)<1e-9
        self.M=M-np.outer(err,e)-np.outer(e,err)+np.outer(e,e)*(e@err)

    def change(self,k):
        w=np.einsum('i,ijk->jk',np.expm1(1j*(T@k)),self.W)
        delta=np.zeros((264,264),complex)
        delta[:132,132:]=w
        delta[132:,:132]=w.conj().T
        return block_diag(delta,delta)

    def sample(self,k,direction=(1,0,0),check=False):
        D=self.change(k*np.asarray(direction)/np.linalg.norm(direction))
        e=self.e
        d=D@e
        p=2*self.w
        h=D@self.w
        records=np.column_stack((p,self.mu*p+h,h))
        aug=np.zeros((529,529),complex)
        aug[:-1,:-1]=self.M+D
        aug[:-1,-1]=aug[-1,:-1]=e
        rhs=np.zeros((529,4),complex)
        rhs[:-1]=np.column_stack((d,records))
        sol=solve(aug,rhs,assume_a='her')
        assert np.linalg.norm(aug@sol-rhs)<1e-8
        Gd=sol[:-1,0]
        Gs=sol[:-1,1:]
        den=(e@d-np.vdot(d,Gd)).real
        eta=e@records-d.conj()@Gs
        susceptibility=np.diag(records.conj().T@Gs).real+abs(eta)**2/den
        power,energy,reduced=map(float,susceptibility)
        if check:
            # Direct solve only at moderate wave number. The small-k
            # inverse would lose resolution of the weak phase stiffness.
            both=np.column_stack((records,e))
            direct=solve(self.M+D,both,assume_a='her')
            vals=np.diag(both.conj().T@direct).real
            assert np.allclose(vals,np.r_[susceptibility,1/den],rtol=1e-3,atol=1e-9),vals
        return dict(k=k,power=power,energy=energy,reduced=reduced,
                    pole=k*k*energy,phase=float(k*k/den))


def metadata():
    out={}
    for name in ['vortex','pattern']:
        model=Response(name)
        out[name]=[model.sample(k,check=k==.1) for k in [.001,.002,.005,.01,.02,.05,.1]]
    vortex=Response('vortex')
    out['flow']=[dict(k=k,parallel=vortex.sample(k,[1,1,1])['reduced'],
                      transverse=vortex.sample(k,[1,-1,0])['reduced'])
                 for k in [1.e-6,1.e-5,1.e-4,.001,.01]]
    return out


def slab(m):
    """Check both conjugate energy derivatives in physical space."""
    from acoustic_geometry import periodic, pairs
    N=8
    k=2*np.pi/N
    H8=periodic(N)
    ij=np.vstack([pairs+264*i for i in range(N//2)])
    rng=np.random.default_rng(1704)
    v=rng.normal(size=528)+1j*rng.normal(size=528)
    x,y=np.split(v,2)
    phase=np.repeat(np.exp(1j*k*np.arange(N)),132)
    z=m.w[:264]+1j*m.w[264:]
    signs=np.repeat(np.tile([1,-1,-1,1],N//4),132) if m.name=='pattern' else 1
    base=signs*np.tile(z,N//2)
    dz=signs*((phase*np.tile(x,N//2)).real+1j*(phase*np.tile(y,N//2)).real)

    def read(u):
        energy=(u.conj()*(H8@u)).real
        r=np.linalg.norm(u[ij],axis=1)/np.sqrt(2)
        energy[ij]+=2*(-np.log1p(-r)-r-r*r/2)[:,None]
        return (4/N)*np.array([phase.conj()@(abs(u)**2),phase.conj()@energy])

    p=2*m.w
    pred=np.array([p@v,np.vdot(m.mu*p+m.change(np.array([k,0.,0.]))@m.w,v)])
    eps=2e-6
    deriv=(read(base+eps*dz)-read(base-eps*dz))/(2*eps)
    print(m.name,'physical site derivatives, maximum absolute discrepancy',max(abs(pred-deriv)))
    assert np.allclose(pred,deriv,rtol=1e-7,atol=1e-7)


def audit():
    data=metadata()
    for name in ['vortex','pattern']:
        m=Response(name)
        slab(m)
        for row in data[name]:
            print(name,row)
        for direction in [[1,0,0],[0,1,0],[1,1,1],[1,-1,0],[1,2,3]]:
            a,b=[m.sample(k,direction) for k in (.001,.002)]
            assert abs(a['pole']/b['pole']-.25)<1.e-4
            assert abs(a['phase']/b['phase']-1)<1.e-4
            assert abs(a['energy']/a['power']-m.mu**2)<.01
    z=carrier(30.)
    j=-2*np.array([(z[:132].conj()@w@z[132:]).imag for w in ports])
    print('Port currents',j,'directed sum',j@T)
    assert abs(sum(j))<1e-14
    assert -1.13e-8<j[0]<-1.12e-8 and np.ptp(j[1:])<1e-14
    for row in data['flow']:
        print('reduced',row)
    for n,label in [([1,1,1],'parallel'),([1,-1,0],'transverse')]:
        n=n/np.linalg.norm(n)
        result=data['flow'][0][label]
        coeff=Response('vortex').sample(1e-6,n)['phase']
        prediction=(j@T@n)**2*coeff/np.linalg.norm(z)**2
        assert abs(result-prediction)<2e-15
    print('PASS energy and power gradients, static kernels, pole controls and directed current limit')


if __name__=='__main__':
    audit()
