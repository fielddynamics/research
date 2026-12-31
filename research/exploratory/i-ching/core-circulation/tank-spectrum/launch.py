"""Compare real A012 magnitude reduction across selected branch loads."""
from real import *
from itertools import groupby
def test(r,s=1,eps=1e-4,end=48,step=.02,tol=1e-10):
    seed=r*np.r_[chi,s*chi,np.zeros(6)]+eps*I[6]
    seed*=np.sqrt(48)*r/norm(seed)
    time,y=run(seed.astype(complex),end,step,tol)
    m=measure(y)
    a,b,o=y[:64],y[64:128],y[128:]
    m['Ain']=-2*(a.conj()*(H[:64,128:]@o)).sum(axis=0).imag
    m['Bout']=2*(b.conj()*(H[64:128,128:]@o)).sum(axis=0).imag
    m['waist']=-2*(o[3:].conj()*(H[131:,128:131]@o[:3])).sum(axis=0).imag
    m['AtoB']=-2*(a.conj()*(H[:64,64:128]@b)).sum(axis=0).imag
    m['core_even']=np.sum(abs(o[:3]+o[3:])**2,axis=0)/2
    m['core_odd']=np.sum(abs(o[:3]-o[3:])**2,axis=0)/2
    rr=np.sqrt(np.mean(abs(y[pairs])**2,axis=1))
    energy=np.real(np.sum(y.conj()*(H@y),axis=0))+4*np.sum(-rr-np.log1p(-rr)-rr**2/2,axis=0)
    drift=max(np.ptp(energy),np.ptp(m['total']))
    t=1e-8
    turn=(m['minJ']>t)|(m['maxJ']<-t)
    F=np.stack((m['waist'],m['Ain'],m['Bout']))
    fw=F.min(axis=0)>t
    bw=F.max(axis=0)<-t
    longest=max((len(list(group)) for value,group in groupby(turn&(fw|bw)) if value),default=0)
    print('s,r,eps,dt',s,r,eps,step,'drift',round(drift,10),'peak_load',round(rr.max(),4),'peak_even/odd',round(m['core_even'].max(),7),round(m['core_odd'].max(),7),'turn',sum(turn),'fw/bw',sum(turn&fw),sum(turn&bw),'peak_waist',max(abs(m['waist'])),'mean_waist',np.mean(m['waist']),'longest duration',step*longest,flush=True)
    m['time']=time
    return m
if __name__=='__main__':
    for r in [.565,.56,.57,.635,.668,.6,.435]:
        test(r)
