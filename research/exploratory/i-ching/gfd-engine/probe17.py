"""Travelling probe test in an unforced localized field. See PROBE17.md."""
import numpy as np
from scipy.integrate import solve_ivp
from localized17 import localized, tangent
from equivalence import packet, links

MU=48.
TIMES=np.arange(201)/200

def simulation(depth=2,rtol=1e-10,times=TIMES,symmetric=False,phase=0.):
    xyz,_,h,ij,x=localized(depth,MU)
    A,B,u=tangent(depth,MU)
    assert np.array_equal(u,x)
    w=packet(h)[:,1:]
    if symmetric:
        # Add reflected copies. The central signed field is odd under
        # exchanging labels 2 and 3. The new probes are even.
        for col,(i,j) in enumerate(((116,7),(71,52)),1):
            if col==2:
                w[:,col]=w[:,0]
            w[132+i,col]=1/np.sqrt(2)
            w[660+j,col]=-1j/np.sqrt(2)
            w[:,col]/=np.sqrt(2)
        assert abs(x@w[:,1:3]).max()<1e-14
    expect=[1,0,0,1] if symmetric else [1,1,1,1]
    assert np.max(abs((w.conj()*(h@w)).sum(axis=0)-expect))<1e-12
    w*=np.exp(1j*phase)
    initial=np.hstack((w.real,w.imag,w.real,w.imag))
    axis=np.repeat(xyz@xyz[5]/np.sqrt(8),132)

    def rhs(_,flat):
        a,b,p,q=np.split(flat.reshape(initial.shape),4,axis=1)
        return np.hstack((B@b,-A@a,h@q,-h@p)).ravel()
    sol=solve_ivp(rhs,(0,times.max()),initial.ravel(),method='DOP853',t_eval=times,rtol=rtol,atol=rtol*.002)
    assert sol.success
    out=[]
    for y in sol.y.T:
        dy=rhs(None,y)
        ddy=rhs(None,dy)
        # Shape as coordinate x quadrature x (carrier or vacuum, probe)
        def quadratures(v):
            return v.reshape(len(axis),2,2,len(links)).swapaxes(1,2).reshape(len(axis),2,-1)
        y,dy,ddy=map(quadratures,(y,dy,ddy))
        a=(y*y).sum(axis=1)
        b=2*(y*dy).sum(axis=1)
        c=2*(dy*dy+y*ddy).sum(axis=1)
        def read(u):
            return axis@u,u.sum(axis=0)
        m,n=read(a)
        dm,dn=read(b)
        ddm,ddn=read(c)
        pos=m/n
        vel=(dm-pos*dn)/n
        acc=(ddm-pos*ddn-2*vel*dn)/n
        out.append(np.array([pos,vel,acc,n]).reshape(4,2,-1))
    result=np.array(out)
    assert np.max(abs(result[0,0]-3/np.sqrt(2)))<1e-12
    assert np.max(abs(result[0,1]+2*np.sqrt(2)/3))<1e-12
    assert np.max(abs(result[:,3,1]-1))<1e-8
    assert np.max(abs(result[:,:,:,0]-result[:,:,:,3]))<1e-7
    return result

def metadata():
    data=simulation()
    rows=[]
    for t,v in zip(TIMES,data):
        p,_,a,_=v[:,0]-v[:,1]
        rows.append(dict(t=t,accA=a[1],accB=a[2],deltaA=p[1],deltaB=p[2],normA=v[3,0,1],normB=v[3,0,2]))
    assert 7.26<rows[100]['accA']<7.27 and -.129<rows[100]['accB']<-.128
    return dict(mu=MU,rows=rows)


def js_probes(eps):
    from memory_audit import js
    import json
    x=localized(2,MU)[-1]
    return js("""
       const {Engine}=require('./engine'),{run}=require('./packet')
       const x="""+json.dumps(x.tolist())+"""
       function makeEngine(o){
           const e=new Engine(o)
           e.x.set(x)
           return e
       }
       const eps="""+str(eps)+"""
       console.log(JSON.stringify([[100,6],[103,54]].map(link=>
         run({link,makeEngine,eps,duration:.5,steps:10}).at(-1))))
    """)

def audit():
    rows=metadata()['rows']
    target=rows[100]
    print('17 sites, matched probes',target,flush=True)
    acc=np.array([target['accA'],target['accB']])
    pos=np.array([target['deltaA'],target['deltaB']])
    for eps in (1e-4,1e-5):
        js=js_probes(eps)
        a=np.array([r['acceleration'] for r in js])
        p=np.array([r['delta'] for r in js])
        print('JS opposite-probe eps',eps,'acceleration',a,'error',a-acc,flush=True)
        assert np.max(abs(a-acc))<3*eps
        assert np.max(abs(p-pos))<.0005*eps
    def sample(**kwargs):
        data=simulation(times=np.array([0,.5]),rtol=1e-11,**kwargs)
        v=data[-1,:,0]-data[-1,:,1]
        print(kwargs,'excess acceleration',v[2,1:3],flush=True)
        return v[2,1:3]
    assert np.max(abs(sample(depth=2)-acc))<1e-6
    control=simulation(times=np.array([0,.35,.5]),symmetric=True)
    even=control[1:,2,0,1:3]-control[1:,2,1,1:3]
    print('Matched orthogonal control at t=.35,.5',even,flush=True)
    assert even[0,0]<-3 and even[0,1]>.01
    assert even[1,0]>34 and 0<even[1,1]<.12
    rotated=sample(phase=np.pi/2)
    assert rotated[0]<-7 and rotated[1]>.12
    large=sample(depth=3)
    assert np.max(abs(large-acc))<2e-5
    assert np.max(abs(sample(depth=4)-large))<1e-6
    print('PASS matched probes, reflection, orthogonal launch, tolerance, depth, JS nonlinear differences')


if __name__=='__main__':
    audit()
