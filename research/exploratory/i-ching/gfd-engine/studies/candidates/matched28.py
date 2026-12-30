"""Run from the v28 engine directory with PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python -B matched28.py."""
import numpy as np
from scipy.sparse import block_diag, kron, eye, csr_matrix
from scipy.linalg import svdvals
from scipy.sparse.linalg import expm_multiply
from read28 import build, pieces, F, act, T
p=[3,2,1,0]
K=build(*pieces(),[1,2,-2,-1],5)
U=block_diag([act(p),act(p),np.eye(1,dtype=int),T[p].T@T//4])
S=kron(np.eye(5,dtype=int)[::-1],kron(eye(2,dtype=int),U)).tocsr()
assert (S@K-K@S).nnz==0 and (S@S-eye(1320)).nnz==0
Y=np.zeros((1320,21),dtype=np.int64)
Y[264+132:264+196]=F
Z=np.column_stack([Y,S@Y])
assert not np.any(Y.T@(S@Y))
D=264*2+128
assert (S[D]-eye(1320,format='csr')[D]).nnz==0
print('Reflection action on triplet',T[p].T@T//4)

def rank_witness(sensors,prime):
    w=np.eye(len(Y),dtype=np.int64)[:,sensors]
    pivots={}
    for t in range(90):
        for row in (w.T@Z)%prime:
            for j in range(42):
                if row[j]:
                    if j not in pivots:
                        pivots[j]=row*pow(int(row[j]),-1,prime)%prime
                        break
                    row=(row-row[j]*pivots[j])%prime
        if len(pivots)==42:break
        w=(K@w)%prime
    return len(pivots),t


for sensors in [[D],[D,D+1],[D,D+2],[D,D+3],[D,D+1,D+2,D+3],[D,D+264]]:
    print([i-D for i in sensors],rank_witness(sensors,1009),rank_witness(sensors,1013),flush=True)

from read28 import H
from scipy.linalg import eigh
def history():
    times=np.outer([1.,np.pi/2,np.pi],np.arange(1,43))
    result=np.zeros((*times.shape,4,42),complex)
    for j in range(5):
        wave=j*(np.pi/10)*(T.T@[1,2,-2,-1])
        w,v=eigh(H(1,wave))
        phases=np.exp(2j*np.pi*j*np.arange(5)/5)/np.sqrt(5)
        u=phases[2]*v[128:132]
        Yj=np.einsum('j,jab->ab',phases.conj(),Z.reshape(5,264,42))/np.sqrt(192)
        result+=(np.exp(-1j*times[:,:,None,None]*w)*u)@(v.conj().T@Yj)
    return result

A=history()
for dt,a in zip([1,np.pi/2,np.pi],A):
    for ids in [[0],[0,1],[0,2],[0,3],[0,1,2,3]]:
        for count in [21,42]:
            m=a[:count,ids,:].reshape(-1,42)
            s=svdvals(m)
            r=np.count_nonzero(s>1e-11)
            print(round(dt,4),ids,count,r,round(s[0]/s[r-1],3),f'{s[r-1]:.5g}')
    np.testing.assert_allclose(a[:,0,:21],a[:,0,21:],atol=1e-12)
obs=np.zeros((1320,4))
obs[D:D+4]=np.eye(4)
first=expm_multiply(-1j*K/36,obs,start=0,stop=3,num=4)[1:].transpose(0,2,1)@Z/np.sqrt(192)
np.testing.assert_allclose(first,A[0,:3],atol=1e-13,rtol=0)

from read28 import chi
uniform=np.zeros((1320,4),dtype=np.int64)
for u in range(5):
    for j,b in enumerate([0,64,132,196]):
        uniform[264*u+b:264*u+b+64,j]=chi
assert not uniform.reshape(10,132,4)[:,128:].any()
R=uniform.T@(K@uniform)
assert (uniform@R==120*(K@uniform)).all()
print('dark transfer 36H',R/120,'overlap squared',np.linalg.norm(Y.T@uniform[:,2])**2/(192*120))

# Two preparations with the same full Gram and full energy form.
# The only change is the sign on the invisible invariant subspace.
from scipy.linalg import null_space
Y0=Y/np.sqrt(192.)
e=np.zeros(1320)
e[396:460]=chi/np.sqrt(24.)
U=uniform[:,2]/np.sqrt(24.)
assert np.isclose(U@U,5) and np.isclose(e@U,1)
remaining=Y0@null_space((e@Y0)[None,:])
last=np.zeros((5,264))
last[:,132:196]=np.array([0,0,-2,-1,-2])[:,None]*chi[None,:]/(3*np.sqrt(24.))
f=np.column_stack([remaining,last.ravel()])
g=f-2*uniform@(uniform.T@f)/120
np.testing.assert_allclose(g[:,-1],last.ravel()+2*U/3,atol=1e-14)
for frame in [f,g]:
    np.testing.assert_allclose(frame.T@frame,np.eye(21),atol=1e-14)
np.testing.assert_allclose(f.T@(K@f),g.T@(K@g),atol=1e-12)
powers=[abs(np.linalg.det(Y0.T@frame))**2 for frame in [f,g]]
np.testing.assert_allclose(powers,[0,4/9],atol=1e-13)
print('Matched frame determinant powers',powers)
z=expm_multiply(-1j*K/36,np.column_stack([f[:,-1],g[:,-1]]),start=0,stop=4,num=17)
diff=z[:,:,1]-z[:,:,0]
origin_error=np.max(abs(diff.reshape(17,10,132)[:,:,128:]))
assert origin_error<1e-12
print('Maximum Origin discrepancy',origin_error)
print('Local signed overlap at t=0',e@f[:,-1],e@g[:,-1])

# Can native pair nonlinearity distinguish these two last columns?
from scipy.integrate import solve_ivp
from acoustic import pairs
p5=np.vstack([pairs+264*j for j in range(5)])
np.testing.assert_allclose(np.sort(np.linalg.norm(f[:,-1][p5],axis=1)),
    np.sort(np.linalg.norm(g[:,-1][p5],axis=1)),atol=1e-14)
def release(amp,tol):
    z0=np.column_stack([f[:,-1],g[:,-1]])*amp
    def fun(t,flat):
        z=flat.reshape(-1,2)
        r=np.linalg.norm(z[p5],axis=1)/np.sqrt(2)
        assert np.max(r)<1
        v=K@z/36
        v[p5]+=(r/(1-r))[:,None,:]*z[p5]
        return (-1j*v).ravel()
    sol=solve_ivp(fun,(0,4),z0.ravel().astype(complex),method='DOP853',rtol=tol,atol=amp*tol*1e-3,t_eval=np.arange(17)/4)
    assert sol.success
    a=sol.y.T.reshape(-1,1320,2)
    np.testing.assert_allclose(np.linalg.norm(a,axis=1),amp,rtol=1e-8)
    o=a.reshape(-1,10,132,2)[:,:,128:,:]
    p=(abs(o)**2).sum(axis=2)
    return np.array([np.max(abs(o[:,:,:,1]-o[:,:,:,0])),
                     np.max(abs(p[:,:,1]-p[:,:,0])),np.max(abs(p[:,4,1]-p[:,4,0]))])
for amp in [.125,.25,.5,1.]:
    first=release(amp,1e-11)
    fine=release(amp,1e-13)
    np.testing.assert_allclose(first,fine,rtol=5e-6,atol=1e-13)
    print('amplitude, peak Origin component, power gap, unit-2 first power gap',amp,*fine)
