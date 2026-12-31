"""Independent energy, symmetry, real tangent, and sampled current checks."""
from real import *
from scipy.linalg import eig
assert norm(H@shell-shell)<1e-12
assert norm(rot@H-H@rot)<1e-12 and norm(mirror@H-H@mirror)<1e-12
assert norm(mirror@shell+shell)<1e-12 and norm(rot@shell-shell)<1e-12
assert norm(T@P[:64,:64])<1e-12 and norm(T@P[:64,:64].conj())<1e-12
for op in [rot,mirror]:
    assert {tuple(sorted(g)) for g in op.argmax(axis=0)[pairs]}=={tuple(sorted(g)) for g in pairs}
# Project the local quartic force onto the constant and two rotating columns.
F=zeta**np.outer(np.arange(3),np.arange(3))
rng=np.random.default_rng(111)
for _ in range(100):
    u,v=rng.normal(size=2)+1j*rng.normal(size=2)
    y=F@np.array([0,u,v])
    e=1.5*(abs(u)**4+abs(v)**4+4*abs(u*v)**2)
    assert abs(.5*np.sum(abs(y)**4)-e)<1e-10
    actual=F.conj().T@(abs(y)**2*y)/3
    expected=[u**2*v.conjugate()+v**2*u.conjugate(),(abs(u)**2+2*abs(v)**2)*u,(abs(v)**2+2*abs(u)**2)*v]
    np.testing.assert_allclose(actual,expected,atol=1e-12)
def pack(w):return np.r_[w.real,w.imag]
def test(r):
    L=bdg(1,r,I)
    def rhs(y):
        h=H@y
        v=y[pairs]
        a=norm(v,axis=1)/np.sqrt(2)
        h[pairs]+=v*(a/(1-a))[:,None]
        return pack(-1j*(h-(1+r/(1-r))*y))
    assert norm(rhs(r*shell.astype(complex)))<1e-12
    d=rng.normal(size=n)+1j*rng.normal(size=n)
    err=norm((rhs(r*shell+1e-6*d)-rhs(r*shell-1e-6*d))/2e-6-L@pack(d))
    assert err<1e-7
    w,U=eig(L)
    e=w.real.argmax()
    assert norm(L@U[:,e]-w[e]*U[:,e])<1e-10
    b=eigvals(bdg(1,r,Q))
    print('r',r,'finite-difference error',err,'max full real part',w[e].real,'max rotating',b[b.real.argmax()])
    return b.real.max()
low=test(.3)
rate=test(.4)
assert low<1e-6 and abs(rate-.09950543778)<1e-9
# Inversion takes A into B at fixed internal address and swaps the core caps.
swap=I[:,np.r_[64:128,0:64,131:134,128:131]]
assert norm(swap@H-H@swap)<1e-12 and norm(swap@shell-shell)<1e-12
for parity in [1,-1]:
    B=np.linalg.eigh(M@(I+parity*swap)/2)[1][:,-44:]
    spec=eigvals(bdg(1,.4,B))
    print('rotating, chamber inversion parity',parity,'largest real part',spec.real.max())
    assert abs(spec.real.max()-(rate if parity==1 else 0))<1e-7
def data(tag):return np.genfromtxt(out/(tag+'.csv'),delimiter=',',names=True)
a,b,c=data('real'),data('mirror'),data('tighter')
for k in a.dtype.names:
    assert np.max(abs(a[k]-c[k]))<1e-8
    if k in ('minJ','maxJ'):continue
    sign=-1 if k in ('Aimb','Bimb','core_imb','imb') else 1
    assert np.max(abs(a[k]-sign*b[k]))<1e-8
assert np.max(abs(a['minJ']+b['maxJ']))<1e-8
for tag in ('real','mirror','smaller','lower','balanced','biased','pascal'):
    y=data(tag)
    t=y['time']
    i=(t>35)&(t<80)
    if tag in ('real','smaller'):
        slope=np.polyfit(t[i],.5*np.log(y['rotating'][i]),1)[0]
        print(tag,'slope',slope)
        assert abs(slope-rate)<1e-5
    eps=1e-8
    fwd=y['minJ']>eps
    rev=y['maxJ']<-eps
    through=(fwd|rev)&(((y['Ain']>eps)&(y['Bout']>eps)&(y['waist']>eps))|((y['Ain']<-eps)&(y['Bout']<-eps)&(y['waist']<-eps)))
    print(tag,'samples excluding launch',len(t)-1,'directed +,-',fwd.sum(),rev.sum(),'also through',through.sum(),'peak core',max(y['core']),'peak imbalance',max(abs(y['imb'])))
print('maximum |A−B sector contrasts|',max(abs(a['Aimb']-a['Bimb'])))
print('maximum fraction |imbalance| / rotating',max(abs(a['imb'])/a['rotating']))
print('All checks passed.')
