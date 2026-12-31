from probe import *
import json,subprocess
from classical36 import root
from numpy.linalg import norm
swap=I[:,np.r_[64:128,0:64,131:134,128:131]]
Podd=(I-swap)/2
Peven=I-Podd
js="""const e=require('./core31').launch(6,5,1,'corner');console.log(JSON.stringify(e.interfaces))"""
B=np.zeros((4,134,134))
for i,L in enumerate(json.loads(subprocess.check_output(['node','-e',js],cwd=root))):
 for a,b,w in L: B[i,b%134,a]=w
from scipy.sparse import csr_matrix
from scipy.integrate import solve_ivp
def sim(r,eps=.0001,T=40,depth=1,g=1,control="",tol=2e-10):
 js="""const e=require('./cluster35').start({depth:%d});console.log(JSON.stringify([Array.from(e.H.ptr),Array.from(e.H.j),Array.from(e.H.v),e.pairs]))"""%depth
 ptr,j,v,p=json.loads(subprocess.check_output(['node','-e',js],cwd=root))
 p=np.array(p)
 h=csr_matrix((v,j,ptr))
 if control=="mirror":
    flip=np.concatenate([134*i+swap.argmax(axis=0) for i in range(h.shape[0]//134)])
    h=h[flip][:,flip]
    assert set(map(tuple, p))==set(map(tuple,flip[p]))
 if control=="isolate":h=h[:134,:134];p=p[:len(pairs)]
 def rhs(t,y):
    b=h@y
    a=y[p]
    u=norm(a,axis=1)/np.sqrt(2)
    assert max(u)<1
    b[p]+=a*(g*u/(1-u))[:,None]
    return -1j*b
 y=np.zeros(h.shape[0],complex)
 y[:134]=r*shell+eps*(I[6]+I[70])/np.sqrt(2)
 y*=r*np.sqrt(48)/norm(y)
 t=np.arange(round(T*20)+1)/20
 s=solve_ivp(rhs,[0,T],y,rtol=tol,atol=tol*1e-4,method='DOP853',t_eval=t)
 assert s.success
 y=s.y
 def power(a):return (abs(a)**2).sum(axis=0)
 def flux(a,b):return -2*(y[a].conj()*(h[a,b]@y[b])).sum(axis=0).imag
 a,b,o,lo,hi=slice(64),slice(64,128),slice(128,134),slice(131,134),slice(128,131)
 e=(y[hi]+y[lo])/np.sqrt(2); d=(y[hi]-y[lo])/np.sqrt(2)
 w=flux(lo,hi);er=e-e.mean(axis=0);dr=d-d.mean(axis=0)
 wr=-(er.conj()*dr).sum(axis=0).imag
 assert max(abs(w-wr-6*(e.mean(axis=0).conj()*d.mean(axis=0)).imag))<1e-11
 ai,ob=flux(a,o),flux(o,b)
 cap=(y[o].conj()*y[[129,130,128,132,133,131]]).imag
 loop=(cap.min(axis=0)>1e-8)|(cap.max(axis=0)<-1e-8)
 through=loop&(((ai>1e-8)&(ob>1e-8)&(w>1e-8))|((ai<-1e-8)&(ob<-1e-8)&(w<-1e-8)))
 print(control,r,eps,T,depth,g,'max even odd waist rotating_waist drift loops through',power(er).max(),power(dr).max(),max(abs(w)),max(abs(wr)),np.ptp(power(y)),loop.sum(),through.sum(),flush=True)
 np.savetxt(f'{r}_{eps}_{T}_{depth}_{g}{control}.csv',np.array([t,power(y[:134]),power(er),power(dr),w,wr,ai,ob,cap.min(axis=0),cap.max(axis=0)]).T,delimiter=',',header='time,center,even_R,odd_R,waist,rotating_waist,A_to_core,core_to_B,min_cap,max_cap')
if __name__=='__main__':
 for a in [(.4,),(.565,),(.4,.0001,160),(.565,.0001,80),(.4,0,8),(.4,.0001,24,1,0),(.565,.0001,40,2)]:sim(*a)
