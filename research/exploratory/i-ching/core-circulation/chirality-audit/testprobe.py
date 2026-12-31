from probe import *
from scipy.linalg import eig
for s,r in [(1,.4),(1,.5),(1,.6),(-1,.1),(-1,.2),(-1,.5)]:
    w,U=eig(bdg(s,r))
    for i in np.argsort(-w.real)[:10]:
        if w[i].real<1.e-7 or w[i].imag<-1e-7: continue
        a,b=A@U[:44,i],A@U[44:,i]
        v=P@(a+1j*b)+P.conj()@(a.conj()+1j*b.conj())
        n=lambda x:np.linalg.norm(x)**2
        print(s,r, w[i], 'core fraction', n(v[128:])/n(v),'imbalance',(n(P@v)-n(P.conj()@v))/n(v), 'A,B',n(v[:64]),n(v[64:128]), 'corner fraction',n(v[128:131]+v[131:])/2/n(v))
