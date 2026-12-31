"""One concrete embedding, in units with hbar = 1. Wave numbers denote lattice symbols."""
from closure import *
from scipy.linalg import expm,block_diag,eigvalsh
def op(tilt):
    Lc=(np.cos(tilt)*L+1j*np.sin(tilt)*(R.T-R)@L/np.sqrt(3))
    h=1j*(Lc-Lc.conj().T)
    return block_diag(h,h)+np.kron([[0,-1j],[1j,0]],T)
def lift(a):return block_diag(a,a)

theta=.8
phi=.23
KG=F@gammas[2]@F.T
v=np.array([1,2,5,6]) # x, y, xz, yz transverse to z
W=F[:,v]
check(KG@W,W@(W.T@KG@W))
check(np.linalg.eigvalsh(W.T@KG@W),[-1,-1,1,1])
for tilt in [0,np.pi/4]:
    H=op(tilt)
    print('tilt',tilt,'hybrid eigenvalue counts',np.unique(np.round(eigvalsh(H),8),return_counts=True))
    for grade in [-1,0,1]:
        gradeop=lift(I+(grade-1)*D)
        U=expm(-1j*(theta*H+phi*gradeop))
        B=G.T@U[:64,:64]@G
        expect=np.cos(theta)**21*np.exp(-1j*phi*(17+4*grade))
        check(np.linalg.det(B)/expect,1.)
    # No grade splitting, transverse plane, unit evolution time.
    print('K, predicted lower positive frequency, measured transverse return power, full A gate determinant modulus')
    for k in [0,.01,.1,.5,1.]:
        J=theta*H+k*lift(KG)
        W0=np.vstack((W,np.zeros_like(W)))
        W1=H@W0
        Z2=np.hstack((W0,W1))
        check(Z2.conj().T@Z2,np.eye(8))
        j=Z2.conj().T@J@Z2
        check(J@Z2,Z2@j)
        energies=sorted((d+b*np.sqrt(d*d+4*theta**2))/2 for d in [k,k,-k,-k] for b in [1,-1])
        check(eigvalsh(j),energies)
        U=expm(-1j*J)
        B=G.T@U[:64,:64]@G
        transverse=W.T@U[:64,:64]@W
        expected=1-4*theta**2/(4*theta**2+k*k)*np.sin(np.sqrt(theta**2+k*k/4))**2
        check(transverse.conj().T@transverse,expected*np.eye(4))
        amplitude=abs(np.linalg.det(B))
        if k==0:baseline=amplitude
        if k==1:assert abs(amplitude/baseline-1)>.01
        print(k,energies[4],np.linalg.norm(transverse[:,0])**2,amplitude)
    # For a single gapless free Clifford sector the scalar and TIME components
    # are populated by longitudinal gradients and transverse waves remain closed.
    check(KG@F[:,4],F[:,0])
    check(KG@F[:,3],F[:,7])
print('All band checks passed')
