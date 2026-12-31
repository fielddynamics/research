from real import *
for s in [1,-1]:
    seed=shell*.4+1e-4*(I[6]+s*I[70])/np.sqrt(2)
    seed*=np.sqrt(48)*.4/norm(seed)
    m=record('even' if s==1 else 'odd',seed,120)
    print(s,'peak core',max(m['core']),'peak waist',max(abs(m['waist'])),'aligned caps',sum((m['minJ']>1e-8)|(m['maxJ']<-1e-8)))
    if s==1: assert max(abs(m['waist']))<1e-8 and max(m['core'])>.1
