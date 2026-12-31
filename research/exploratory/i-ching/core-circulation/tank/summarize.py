from pathlib import Path
import numpy as np
from itertools import groupby
def load(tag):
    return np.genfromtxt(Path(__file__).with_name(tag+'.csv'),delimiter=',',names=True)
def counts(y,e=1e-8):
    w=(y['jmin']>e)|(y['jmax']<-e)
    a,b,c=y['Ain'],y['waist'],y['Bout']
    return w,w&(a>e)&(b>e)&(c>e),w&(a<-e)&(b<-e)&(c<-e)
if __name__=='__main__':
 for tag in ('base','small','high'):
    z=load(tag)
    print(tag,'size',len(z))
    for thr in [1e-3,.01,.1,1]:
        print('first odd norm >',thr, min(z['t'][z['oddNorm']>thr],default=None))
    for e in (1e-8,1e-4):
        w,p,m=counts(z,e)
        print('eps',e,'first aligned',min(z['t'][p|m],default=None),'longest same flow count',max([len(list(g)) for k,g in groupby(p.astype(int)-m) if k],default=0))
    for l,h in [(0,160),(160,200),(200,240),(240,280),(280,320),(320,400),(400,600),(600,800),(800,1000)]:
        y=z[(z['t']>l)&(z['t']<=h)]
        w,p,m=counts(y)
        print(l,h,*map(sum,(w,p,m)),'peak odd, signed & absolute waist,peak waist',np.round([max(y['oddNorm']),np.mean(y['waist']),np.mean(abs(y['waist'])),max(abs(y['waist']))],8))
