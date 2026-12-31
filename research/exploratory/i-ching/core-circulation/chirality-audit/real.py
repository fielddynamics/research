from trial import *
from pathlib import Path
import json
out=Path(__file__).resolve().parent
def record(tag,initial,end=120,tol=2e-11):
    time,y=run(initial.astype(complex),end,.05,tol)
    m=measure(y)
    def sector(z):
        p=P[:64,:64]
        return np.sum(abs(p@z)**2-abs(p.conj()@z)**2,axis=0)
    a,b,o=y[:64],y[64:128],y[128:]
    direct_waist=-2*np.imag(np.sum(o[3:].conj()*(H[131:,128:131]@o[:3]),axis=0))
    np.testing.assert_allclose(m['waist'],direct_waist,atol=1e-13)
    m['Aimb']=sector(a)
    m['Bimb']=sector(b)
    m['Ain']=-2*(a.conj()*(H[:64,128:]@o)).sum(axis=0).imag
    m['Bout']=2*(b.conj()*(H[64:128,128:]@o)).sum(axis=0).imag
    m['AtoB']=-2*(a.conj()*(H[:64,64:128]@b)).sum(axis=0).imag
    rr=np.sqrt(np.mean(abs(y[pairs])**2,axis=1))
    energy=np.real(np.sum(y.conj()*(H@y),axis=0))+4*np.sum(-rr-np.log1p(-rr)-rr**2/2,axis=0)
    drift=max(np.ptp(energy),np.ptp(m['total']))
    assert drift<2e-7
    np.testing.assert_allclose(m['Aimb']+m['Bimb']+m['core_imb'],m['imb'],atol=2e-13)
    print(tag,'drift',drift,'peak load',rr.max(),flush=True)
    m['energy']=energy
    m['time']=time
    np.savetxt(out/(tag+'.csv'),np.column_stack(list(m.values())),delimiter=',',header=','.join(m),comments='')
    return m
def real(r=.4,eps=1e-4,i=6):
    return (r*shell+eps*I[i])*np.sqrt(48)*r/np.linalg.norm(r*shell+eps*I[i])
if __name__=='__main__':
    record('real',real(),160)
    record('mirror',-mirror@real(),160)
    record('tighter',real(),160,2e-12)
    record('smaller',real(eps=1e-5),180)
    record('lower',real(.3),160)
    record('balanced',standing(0))
    record('biased',standing(1e-5))
    record('pascal',real(eps=0),160)
