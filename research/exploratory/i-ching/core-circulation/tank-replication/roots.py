"""Sample at instant of zero net change in core power to reveal brief crossings."""
import numpy as np
from real import H,pairs,real
from scipy.sparse import csr_matrix
from scipy.integrate import solve_ivp
from compare import flags
h=csr_matrix(H)
def f(t,y):
 z=h@y
 a=y[pairs]
 r=np.linalg.norm(a,axis=1)/np.sqrt(2)
 z[pairs]+=a*(r/(1-r))[:,None]
 return -1j*z
def derivative(t,y):return (y[128:].conj()@(H[128:,:128]@y[:128])).imag
sol=solve_ivp(f,(0,260),real().astype(complex),events=derivative,rtol=2e-12,atol=2e-16,method='DOP853')
assert sol.success
time,y=sol.t_events[0],sol.y_events[0].T
a,b,o=y[:64],y[64:128],y[128:]
def flux(A,h,B):return -2*(A.conj()*(h@B)).sum(axis=0).imag
j=(o.conj()*o[[1,2,0,4,5,3]]).imag
d=np.column_stack((time,flux(a,H[:64,128:],o),flux(o,H[128:,64:128],b),flux(o[3:],H[131:,128:131],o[:3]),flux(a,H[:64,64:128],b),j.min(axis=0),j.max(axis=0)))
np.savetxt('roots.csv',d,delimiter=',',header='time,Ain,Bout,waist,direct,minJ,maxJ',comments='')
t,A,B,w,b,lo,hi=d.T
for eps in (1e-8,1e-6,1e-4):
 mask=((lo>eps)|(hi<-eps))&((np.minimum.reduce([A,B,w])>eps)|(np.maximum.reduce([A,B,w])<-eps))
 print(eps, sum(mask&(t<=160)),sum(mask),d[mask][:4])
