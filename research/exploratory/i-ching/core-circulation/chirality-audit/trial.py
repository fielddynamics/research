from probe import *
from scipy.linalg import eig
from scipy.integrate import solve_ivp
from scipy.sparse import csr_matrix
norm=np.linalg.norm
def direction(s,r):
    w,U=eig(bdg(s,r))
    i=np.argmax(w.real)
    a,b=A@U[:44,i],A@U[44:,i]
    v=P@(a+1j*b)+P.conj()@(a.conj()+1j*b.conj())
    return v/norm(v),w[i]
def measure(y):
    def power(x):return np.sum(abs(x)**2,axis=0)
    def split(a):return power(P@a)-power(P.conj()@a)
    caps=y[128:]
    j=(caps.conj()*caps[[1,2,0,4,5,3]]).imag
    return dict(total=power(y),rotating=power(M@y),imb=split(y),core=power(caps),core_imb=split(M[:,128:]@caps),minJ=j.min(axis=0),maxJ=j.max(axis=0),waist=(caps[3:].sum(axis=0).conj()*caps[:3].sum(axis=0)-(caps[3:].conj()*caps[:3]).sum(axis=0)).imag)
def run(init,end=80,step=.05,rtol=1e-10):
    h=csr_matrix(H)
    def f(_,y):
        b=h@y
        a=y[pairs]
        r=np.sqrt(np.mean(abs(a)**2,axis=1))
        assert max(r)<1
        b[pairs]+=a*(r/(1-r))[:,None]
        return -1j*b
    t=np.arange(round(end/step)+1)*step
    sol=solve_ivp(f,(0,end),init,t_eval=t,rtol=rtol,atol=rtol*.0001,method='DOP853')
    assert sol.success
    return t,sol.y
def launch(sign,r,eps):
    v,w=direction(sign,r)
    return r*np.r_[chi,sign*chi,np.zeros(6)]+eps*v
def standing(eps):
    g=Y[:,bulk.index(q.index((1,1,1)))]
    u=np.sqrt(2)*P[:64,:64]@g
    return .75*np.r_[np.sqrt((1+eps)/2)*u+np.sqrt((1-eps)/2)*u.conj(),np.zeros(70)]
if __name__=='__main__':
    for init in [launch(1,.4,1e-4),standing(0),standing(1e-5)]:
        t,y=run(init,120,.1)
        m=measure(y)
        for k,v in m.items():print(k,np.round(v[::100],8))
