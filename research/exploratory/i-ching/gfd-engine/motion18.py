"""Weak rest launches on the resolved open ball. See MOTION18.md."""
import numpy as np
from scipy.integrate import solve_ivp
from localized17 import localized,tangent
from lapse18 import rates
from memory_audit import js
import json

MU=48.

def launches(n):
    w=np.zeros((n,4))
    for j,(near,far) in enumerate([([6,7],[70,71]),([70,71],[6,7]),
                                    ([100,116],[6,7]),([70,71],[36,52])]):
        w[132+np.array(near),j]=.5
        w[660+np.array(far),j]=.5
    return w

def experiment(depth=2,times=np.linspace(0,.1,101)):
    xyz,_,h,_,x=localized(depth,MU)
    A,B,_=tangent(depth,MU)
    n=len(x)
    w=launches(n)
    assert np.max(abs(x@w))<1.e-15
    assert np.allclose((w*(h@w)).sum(0),[1.,1.,-2/3,-2/3])
    axis=np.repeat((xyz-(xyz[5]+xyz[1])/2)@(xyz[5]-xyz[1])/np.sqrt(3),132)
    assert max(abs(axis@(w*w)))<1.e-13
    # Total centroid and the part arising from intersite flow.
    def accel(L,R):
        q=L@w
        return 2*axis@(q*q-w*(R@q))
    def transport(L):
        q=(L@w-h@w)+MU*w
        return 2*axis@(q*(h@w)-w*(h@q))
    vac=accel(h,h)
    values=np.stack([accel(A,B)-vac,accel(B,A)-vac,transport(A),transport(B)])
    if times is None:
        return values
    z=w[:,:2]
    y=np.stack((z,0*z,0*z,z,z,0*z))
    def rhs(t,v):
        a,b,c,d,e,f=v.reshape(y.shape)
        return np.stack((B@b,-A@a,B@d,-A@c,h@f,-h@e)).ravel()
    sol=solve_ivp(rhs,(0,times[-1]),y.ravel(),t_eval=times,method='DOP853',rtol=1.e-11,atol=1.e-14)
    assert sol.success
    rows=[]
    for t,v in zip(times,sol.y.T):
        dv=rhs(t,v)
        def quad(a):
            return a.reshape(3,2,n,2)
        a,b,c=map(quad,(v,dv,rhs(t,dv)))
        weight=(a*a).sum(1)
        grad=2*(a*b).sum(1)
        second=2*(b*b+a*c).sum(1)
        norm=weight.sum(1)
        pos=axis@weight/norm
        vel=(axis@grad-pos*grad.sum(1))/norm
        acc=(axis@second-pos*second.sum(1)-2*vel*grad.sum(1))/norm
        if t==0:
            assert abs(vel).max()<1e-15
            assert abs(acc[:2]-acc[2]-values[:2,:2]).max()<1e-10
        real,imag=acc[:2]-acc[2]
        shift=pos[0]-pos[2]
        rows.append(dict(t=t,accA=real[0],accB=real[1],quarterA=imag[0],
                         quarterB=imag[1],posA=shift[0],posB=shift[1]))
    return rows,values

def metadata():
    rows,v=experiment()
    i,j=rates()
    def slope(key):
        return np.log(i[key]/j[key])/np.sqrt(3)
    return dict(rows=rows,slope=slope('rate'),slope90=slope('rate90'),
                linked=v[2:,2:].tolist())

def check_js(t,eps=1.e-6):
    xyz,_,h,_,x=localized(2,MU)
    axis=(xyz-(xyz[5]+xyz[1])/2)@(xyz[5]-xyz[1])/np.sqrt(3)
    return js("""
    const {Engine}=require('./engine')
    const bg="""+json.dumps(x.tolist())+""",axis="""+json.dumps(axis.tolist())+"""
    const eps="""+str(eps)+"""
    function pos(j,w){
      const pair=[-1,1].map(sign=>{
        const e=new Engine({count:17,g:1,seed:'transfer'})
        e.x.set(bg.map(a=>a*w))
        for(const i of [6,7]){
          e.x[132+i+64*j]+=sign*eps/2
          e.x[660+i+64*(1-j)]+=sign*eps/2
        }
        e.step("""+str(t)+""")
        return e
      })
      let sum=0,n=0
      for(let i=0;i<bg.length;i++){
        const q=(pair[0].x[i]-pair[1].x[i])**2+(pair[0].y[i]-pair[1].y[i])**2
        n+=q;sum+=q*axis[Math.floor(i/132)]
      }
      return sum/n
    }
    console.log(JSON.stringify([0,1].map(j=>pos(j,1)-pos(j,0))))
    """)

if __name__=='__main__':
    r=metadata()
    print('Clock slopes',r['slope'],r['slope90'])
    assert r['slope']<0 and r['slope90']<0
    print('Initial',r['rows'][0])
    print('End',r['rows'][-1])
    a=experiment(times=None)
    print('Direct release. Rows real, quadrature, real transport, quadrature transport',a)
    assert a[0,0]>0>a[0,1] and a[1,1]>0>a[1,0]
    assert abs(a[2:,:2]).max()<1e-12 and a[2:,2:].min()>1e-10
    for depth in (3,4):
        err=abs(experiment(depth,times=None)-a).max()
        print('Depth',depth,'release error',err)
        assert err<1e-10
    end=check_js(.1)
    error=abs(np.array(end)-[r['rows'][-1][k] for k in ['posA','posB']])
    print('JS',end,error)
    assert max(error)<1.e-9
    print('PASS rest response, transport, phase and matched vacuum controls')
