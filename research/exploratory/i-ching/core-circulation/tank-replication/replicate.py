"""Compare JavaScript Study 36 isolated cell with independent SciPy DOP853."""
from real import real, run, H, pairs, M
import sys,numpy as np
from pathlib import Path
tag=sys.argv[1]
tol=float(sys.argv[2])
time,y=run(real().astype(complex),float(sys.argv[3]),float(sys.argv[4]) if len(sys.argv)>4 else .05,tol)
a,b,o=y[:64],y[64:128],y[128:]
def flux(A,h,B):return -2*(A.conj()*(h@B)).sum(axis=0).imag
def power(Y):return np.sum(abs(Y)**2,axis=0)
rr=np.sqrt(np.mean(abs(y[pairs])**2,axis=1))
energy=np.real(np.sum(y.conj()*(H@y),axis=0))+4*np.sum(-rr-np.log1p(-rr)-rr**2/2,axis=0)
print(tag,'power,energy drift',np.ptp(power(y)),np.ptp(energy))
j=(o.conj()*o[[1,2,0,4,5,3]]).imag
z=np.column_stack((time,np.sqrt((power(a-b)+power(o[3:]-o[:3]))*.5),power(M@y),power(o),flux(a,H[:64,128:],o),flux(o,H[128:,64:128],b),flux(o[3:],H[131:,128:131],o[:3]),flux(a,H[:64,64:128],b),j.min(axis=0),j.max(axis=0),power(a),2/3*(o[3:].sum(axis=0).conj()*o[:3].sum(axis=0)).imag))
np.savetxt(tag+'.csv',z,delimiter=',',header='t,oddNorm,rotPower,core,Ain,Bout,waist,direct,jmin,jmax,powerA,scalar',comments='')
