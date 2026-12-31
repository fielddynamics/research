from summarize import *
b=load('base')
for label in ['base','small','high']:
    z=load(label)
    w,p,m=counts(z)
    for t in [300,500,1000]:
        q=z[(z['t']>0)&(z['t']<=t)]
        turn,fw,rev=counts(q)
        print(label,t,sum(turn),sum(fw),sum(rev),'mean, mean absolute',q['waist'].mean(),abs(q['waist']).mean(),'also same rotating sign',sum(fw&(q['waist']-q['scalar']>1e-8)),sum(rev&(q['waist']-q['scalar']<-1e-8)))
    if label=='base':
        for n in np.where(p|m)[0][:3]:print('early event',z[n])
u=load('nonlinear')
v=load('refine')
k=len(v)
print('relative gain discrepancy',max(abs(u['gain'][:k]/v['gain']-1)))
for label,mag in [('base',.00005),('small',.000005)]:
    z=load(label)
    for t in [160,200,220]:
        n=t*20+1
        y=z['oddNorm'][:n]/(mag*2**.5)
        print(label,t,'gain error',max(abs(y/u['gain'][:n]-1)), 'waist relative rms', np.linalg.norm(z['waist'][:n]-mag*2**.5*u['waistDerivative'][:n])/np.linalg.norm(z['waist'][:n]))
