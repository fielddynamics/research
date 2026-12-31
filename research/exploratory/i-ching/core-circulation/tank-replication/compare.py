import numpy as np
def read(src): return np.loadtxt(src,delimiter=',',skiprows=1).T
def first(t,mask):return t[mask][0] if mask.any() else None
def flags(y):
 t,odd,rot,core,A,B,w,d,jmin,jmax,pa,scalar=y
 eps=1e-8
 swirl=(jmin>eps)|(jmax<-eps)
 fw=(np.minimum.reduce([A,B,w])>eps)&swirl
 rev=(np.maximum.reduce([A,B,w])<-eps)&swirl
 return fw.astype(int)-rev.astype(int)
def summarize(y):
 t,odd,rot,core,A,B,w,d,jmin,jmax,pa,scalar=y
 print('odd norm crosses',[(e,first(t,odd>e)) for e in [.001,.01,.1,1]])
 f=flags(y)
 print('first forward/rev',first(t,f==1),first(t,f==-1))
 for end in (160,200,240,255,280,300,350,400,450,500,1000):
    if end>max(t):continue
    i=t<=end
    print('t<=',end,'fw,rev',sum(f[i]==1),sum(f[i]==-1),'max abs waist',max(abs(w[i])),'signed mean',np.trapezoid(w[i],t[i])/end)
def compare(x,y):
 x=x[:,:y.shape[1]]
 t=x[0]
 err=abs(x-y).max(axis=0)
 print('first abs deviation',[(e,first(t,err>e)) for e in [1e-8,1e-6,1e-4,1e-2,.1]])
 print('first flag disagreement',first(t,flags(x)!=flags(y)))
 for end in (160,200,240,255,280,300,350,400,450,500):
    if end>max(t):continue
    print('t<=',end,'max error all',max(err[t<=end]),'waist',max(abs(x[6]-y[6])[t<=end]))
if __name__=='__main__':
 x=read('../tank/base.csv')
 print('engine')
 summarize(x)
 for tag in ['tighter','looser']:
    print(tag)
    y=read(tag+'.csv')
    summarize(y)
    compare(x,y)
