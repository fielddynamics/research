"""Scan native rotating tangent for two chamber parities and shell branches."""
from probe import *
from scipy.linalg import eig
swap=I[:,np.r_[64:128,0:64,131:134,128:131]]
def basis(parity):
    return np.linalg.eigh(M@(I+parity*swap)/2@(I+mirror)/2)[1][:,-22:]
def roots(sign,load,b):
    w,u=eig(bdg(sign,load,b))
    core=(abs(b[128:]@u[:22])**2+abs(b[128:]@u[22:])**2).sum(axis=0)
    return [(x.real,x.imag,c) for x,c in zip(w,core) if x.real>1e-6 and x.imag>=0]
if __name__=='__main__':
    bs=[basis(i) for i in [1,-1]]
    for s in [1,-1]:
        both=[]
        for r in np.arange(.005,1,.005):
            zz=[roots(s,r,b) for b in bs]
            best=[max((z for z in sub if z[2]>1e-8),default=(0,0,0)) for sub in zz]
            if r in [.2,.4,.5,.6,.7,.8,.9] or int(round(r*1000))%100==0: print('load',s,r,'core',np.round(best,4),'any',[round(max((a for a,i,p in zz[k]),default=0),4) for k in range(2)])
            if all(x[0] for x in best):both.append((r,best))
        print('both',len(both),both[:2])
