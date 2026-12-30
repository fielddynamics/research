"""Check the archive's balanced Hadamard flywheel against the resolved engine."""
import numpy as np
from scipy.linalg import eigh
from reference.gfd64.model import T as S,c,f
from tree21 import lattice,force,run,POWER
from gravity22 import moments,TIMES,labels,RING

G=np.array([[3,-1,0],[-1,3,0],[0,0,1.]])
BASE=np.array([[-2,1,-2],[0,1,0],[-6,2,-9.9]])
V=np.array([[0,-1,0],[-1,0,-2],[2,-6,2]])/2
CHI=59/308
T=S/2
P=np.zeros((64,4))
P[f==c,f[f==c]]=.5
CIRC=np.array([0.,1.,1j])/np.sqrt(2)
def lift(d,z):
    # c is the apex, f the omitted corner. Each parent has four equal children.
    u,v,w=d
    q=S@z
    side=np.where(f==c,w*q[c],u*q[c]+v*q[f])/np.sqrt(32)
    return np.r_[side,side,np.zeros(4)]

def core_checks():
    h=lattice(0)[2][:64,64:128]
    B=P.T@h@P
    np.testing.assert_array_equal(B,np.eye(4)-np.ones((4,4)))
    leak=h@P-P@B
    np.testing.assert_array_equal(leak.T@leak,9*np.eye(4))
    D=np.array([lift(e,CIRC) for e in np.eye(3)]).T
    np.testing.assert_allclose(D.conj().T@D,G,atol=1e-14)
    projected=np.linalg.solve(G,D.conj().T@(lattice(0)[2]@D))
    np.testing.assert_allclose(projected,[[-2,0,-1],[-1,1,-1],[-2,-2,1]],atol=1e-14)

def oscillator(r,branch=0):
    g=2*r/(1+r)
    H=BASE+g*V
    np.testing.assert_allclose(G@H,H.T@G,atol=1e-13)
    eig,v=eigh(G@H,G)
    d=v[:,branch]
    overlap=d@G@V@d/2
    if overlap<=0:return None
    N=CHI*r/overlap
    d=d*np.sqrt(N)
    U=d@G@V@d/2
    measured=2*U/(U+CHI)
    np.testing.assert_allclose(measured,g,atol=1e-13)
    assert np.linalg.norm((BASE+measured*V)@d-eig[branch]*d)<1e-11
    x=lift(d,CIRC)
    np.testing.assert_allclose(np.vdot(x,x),N)
    _,_,h,p=lattice(0)
    radii=np.sqrt(np.mean(abs(x[p])**2,axis=1))
    if radii.max()>=1:raise ValueError('outside resolved capacity')
    y=force(x[:,None],h,p)[:,0]
    # Smallest speed over every possible global phase frequency.
    rate=np.vdot(x,y).real/N
    residual=y-rate*x
    speed=np.linalg.norm(residual)/np.sqrt(N)
    # Within a quartet, the native contact force is diagonal. Check the
    # unequal-child residual independently of the phase frequency.
    tiles=y[:128].reshape(32,4)
    detail=np.linalg.norm(tiles-tiles.mean(axis=1,keepdims=True))/np.sqrt(N)
    assert speed>=detail>1e-3
    # A circular and a real polarization have identical gain and intensity.
    for z in (CIRC,np.array([0.,1.,0.])):
        pol=(-1j*np.cross(z.conj(),z)).real
        j=d[1]**2*(S@pol)/6
        np.testing.assert_allclose(1.5*S.T@j/d[1]**2,pol,atol=1e-13)
        assert np.isclose(np.linalg.norm(lift(d,z))**2,N)
    return dict(r=r,gain=measured,mu=measured/2,power=N,core=d[2]**2/N,
                detuning=speed,detail=detail,radius=radii.max())

def compare(x):
    h=lattice(0)[2][:64,64:128].toarray()
    # Sum physical currents between the f=c groups, with A rows and B columns.
    i,j=np.where((h!=0)&(f==c)[:,None]&(f==c)[None,:])
    J=np.zeros((4,4,x.shape[1]))
    np.add.at(J,(f[i],f[j]),-2*h[i,j,None]*(x[i].conj()*x[64+j]).imag/POWER)
    K=np.einsum('ia,ijw,jb->abw',T,J,T)
    fit=np.einsum('ia,abw,jb->ijw',T,(K-K.transpose(1,0,2))/2,T)
    norm=lambda y:np.linalg.norm(y,axis=(0,1))
    fraction=np.divide(norm(fit)**2,norm(J)**2,out=np.zeros(J.shape[-1]),where=norm(J)>1e-14)
    assert fraction.max()<1+1e-12
    return fraction

def metadata():
    core_checks()
    lower=[oscillator(r) for r in (.01,.1,.5,1.,2.,5.,10.)]
    upper=oscillator(1.,2)
    assert np.isclose(upper['power'],1) and oscillator(.1,2) is None
    assert abs(lower[3]['core']-.86773)<1e-5
    # A balanced circular lift is an exact positive control for the current shape.
    assert abs(compare(lift([0,0,1],CIRC)[:,None])[0]-1)<1e-12
    t,z=run(words=range(16))
    rows=[]
    for time in TIMES:
        x=z[np.argmin(abs(t-time))]
        row=moments(x,time,1.)
        fit=compare(x[0])
        v=x[0,RING]
        L,Q=v[0]-v[2],v[1]-v[3]
        intensity=(abs(L)**2+abs(Q)**2)/2
        odd=labels()!=0
        polarization=(L.conj()*Q).imag[odd]/intensity[odd]
        net=4*(v.conj()*np.roll(v,-1,axis=0)).imag.sum(axis=0)/POWER
        np.testing.assert_allclose(net[odd],4*intensity[odd]*polarization/POWER,atol=1e-13)
        row.update(fit1=fit[1],fit3=fit[7],pol1=polarization[0],net1=net[1])
        rows.append(row)
    return dict(lower=lower,upper=upper,rows=rows)

if __name__=='__main__':
    import json
    print(json.dumps(metadata(),indent=2))
