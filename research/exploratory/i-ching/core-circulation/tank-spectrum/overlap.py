"""Bilinear waist coupling of a selected rotating fluctuation in each parity."""
from spectrum import *
def mode(parity,frequency):
    b=basis(parity)
    u,w=eig(bdg(1,.565,b))
    k=np.argmin(abs(u.imag-frequency)+1e2*(u.real<=0))
    assert abs(u[k].imag-frequency)<.001 and u[k].real>0
    # A real physical perturbation has two quadratures. Its axial field after
    # factoring out exp(growth*t) is a exp(iwt) + b exp(-iwt).
    x=b[128:131]@w[:22,k]
    y=b[128:131]@w[22:,k]
    return u[k],(x+1j*y)/2,(x.conj()+1j*y.conj())/2
p,a,b=mode(1,.6765)
m,c,d=mode(-1,.6190)
assert abs(a.sum())+abs(b.sum())+abs(c.sum())+abs(d.sum())<1e-10
# Caps are positive = E + O, negative = E - O. Waist current -2 Im(E† O)
# for zero-sum caps, hence the difference and sum frequency terms below.
beat=2*abs(np.vdot(a,c)-np.vdot(b,d).conjugate())
fast=2*abs(np.vdot(a,d)-np.vdot(b,c).conjugate())
print('Difference frequency',p.imag-m.imag,'period',2*np.pi/(p.imag-m.imag),'waist coefficient',beat)
print('Sum frequency',p.imag+m.imag,'waist coefficient',fast)
assert beat>1e-6
