from compare import *
fine=read('fine.csv')
t,odd,rot,core,A,B,w,d,jmin,jmax,pa,scalar=fine
compare(read('../tank/base.csv'),fine[:,::10])
for eps in [1e-8,1e-6,1e-4]:
 swirl=(jmin>eps)|(jmax<-eps)
 fw=(np.minimum.reduce([A,B,w])>eps)&swirl
 rev=(np.maximum.reduce([A,B,w])<-eps)&swirl
 print('eps',eps)
 for k in [160,200,240,255,300]:
    print(k,'first forward, reverse',first(t,fw&(t<=k)), first(t,rev&(t<=k)),'counts',sum(fw&(t<=k)),sum(rev&(t<=k)))
 print('earliest event',fine[:,np.flatnonzero(fw|rev)[0]])
print('longest sample run',max(len(list(q)) for v,q in __import__('itertools').groupby(flags(fine)) if v))
