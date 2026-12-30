from model import *
U,n=oddbasis()
m=np.zeros((64,64));d=m.copy()
for a,b in contacts:
    m[np.ix_([a,b],[a,b])]=.5
    d[np.ix_([a,b],[a,b])]=np.array([[1,-1],[-1,1]])/2
def test(H,U,s,r=.5,eta=1):
    q=r/(1-r); gp=r/(1-r)**2
    g=U.T@U
    a=H-(3-2*s+eta*q)*np.eye(H.shape[0])
    mm=np.zeros_like(a);dd=mm.copy()
    for i in range(H.shape[0]//64):
        loc=slice(64*i,64*i+64);mm[loc,loc]=m;dd[loc,loc]=d
    b=a+q*(mm+eta*dd)
    A=np.linalg.solve(g,U.T@b@U);C=np.linalg.solve(g,U.T@(b+eta*gp*dd)@U)
    z,vec=np.linalg.eig(np.block([[0*A,A],[-C,0*C]]))
    return z,vec
for s in (1,-1):
    H=surface(s)
    for r in [.1,.25,.5,.75]:
        z,vec=test(H,U,s,r);print(s,r,np.round(z[z.real>1e-6],6))
    print('d',U.T@d@U/6)
    print('m',U.T@m@U/6)
    for b in (1,-1):
        src=np.block([[surface(b),port(b)],[port(b).T,np.zeros((port(b).shape[1],)*2)]])
        z,_=test(src,np.eye(len(src)),s)
        print('all',s,b,np.unique(np.round(z[z.real>1e-6],6),return_counts=True))
