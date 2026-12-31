from link import *
from pathlib import Path
K=sum(x.T@x for x in B)
u=I[6]+I[70]
a=(H@H@u)[128:131];b=(Podd@H@K@u)[128:131]
same=lambda x,y:np.testing.assert_allclose(x,y,rtol=0,atol=1e-12)
same(H[128:]@u,0)
same(H[128:]@K@shell,0)
same(a,np.array([4,4,-8])/3+4/np.sqrt(6))
same(b,13*np.array([-1,1,1])/(162*np.sqrt(2)))
assert np.linalg.matrix_rank((Podd@M@H@K@Peven@M)[128:],tol=1e-10)==2
print('t^5 coefficient, unnormalized u', (a@b-9*a.mean()*b.mean())/6)
def read(d=1,s=''):
 return np.loadtxt(f'0.565_0.0001_80_{d}_1{s}.csv',delimiter=',').T
x=read()
m=read(s='mirror')
print('mirror reversal error',abs(m[3:6]-x[3:6]*np.array([1,-1,-1])[:,None]).max())
np.testing.assert_allclose(x[[0,1,2,3,4,5,6,7,8,9]],m[[0,1,2,3,4,5,7,6,8,9]]*np.array([1,1,1,1,-1,-1,-1,-1,1,1])[:,None],atol=1e-8,rtol=0)
print('tighter maximum change',abs(x-read(s='tighter')).max())
for k in [1,2,3]:
 t,c,e,o,w,wr,i,outlet,mi,ma=read(k)
 for eps in [1e-8,1e-6,1e-5,1e-4]:
  l=(mi>eps)|(ma<-eps)
  fw=l&(i>eps)&(outlet>eps)&(w>eps); rv=l&(i<-eps)&(outlet<-eps)&(w<-eps)
  print(k,eps,fw.sum(),rv.sum(),abs(w[fw|rv]).max(initial=0))
# Verify signed t^5 coefficient for real, symmetric, unnormalized tile pair.
from scipy.sparse.linalg import expm_multiply
h=np.kron(np.eye(5),H)
for j,x in enumerate(B):
 s=slice(134+134*j,268+134*j)
 h[s,:134]=x
 h[:134,s]=x.T
for dt in (.01,.001,.0001):
 y=expm_multiply(-1j*dt*csr_matrix(h),np.r_[u,np.zeros(4*134)])
 w=-2*np.vdot(y[131:134],H[131:134,128:131]@y[128:131]).imag
 print('linear dt',dt,'waist / dt^5',w/dt**5)
assert abs(w/dt**5-(a@b-9*a.mean()*b.mean())/6)<1e-7
