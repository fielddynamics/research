"""Local differential phase rates on the native resolved graph. See POTENTIAL.md."""
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp, simpson

from mass_audit import matrices
from reference.gfd64.model import chi, contacts

local = np.vstack([contacts,contacts+64])


def template():
    """Two normalized real restrictions of the resolved lowest periodic mode."""
    h = matrices('resolved')(1,np.zeros(3)).real
    vals,vecs = eigh(h)
    assert vals[1]-vals[0]>.5
    u = vecs[:,0].reshape(2,132)
    u = u * np.sign(u[0,128])
    return u/np.linalg.norm(u,axis=1)[:,None]


def response(z,v,g=1.):
    """Per site, return mean, cosine and sine terms for twice the probe phase."""
    a,b = z[:,local],v[:,local]
    r = np.linalg.norm(a,axis=2)/np.sqrt(2)
    assert np.max(r)<1
    dot = (a*b.conj()).sum(2)
    weight = g/(4*np.where(r,r,1)*(1-r)**2)
    mean = (g*r/(1-r)*(abs(b)**2).sum(2) + weight*abs(dot)**2).sum(1)
    harmonic = (weight*dot**2).sum(1)
    return np.stack([mean,harmonic.real,harmonic.imag],axis=1)


def onset(h, v):
    """Integer path sums, retaining all contacts and amplitudes."""
    from math import factorial
    a=(36*h).astype(np.int64)
    assert np.array_equal(a.data,(36*h).data)
    assert int(abs(a).sum(axis=1).max())**5 < 2**63
    col=np.zeros(h.shape[0],dtype=np.int64)
    col[64:128]=chi
    assert np.array_equal(a@col,36*(3*col-2*np.roll(col,-64)))
    for k in range(6):
        z=col.reshape(17,132)
        if k<2:
            assert not z[1:].any()
        if k<5:
            assert not z[5:].any()
        scale=2*factorial(k)*36**k
        if k==2:
            for cell in z[1:5]:
                x=cell[local]
                assert not x[:12].any() and not x.sum(axis=1).any()
                assert sorted(abs(x.ravel())) == [0]*42 + [scale//3]*6
        if k==5:
            assert scale%135==0
            for cell in z[5:]:
                x=cell[local]
                assert not x[12:].any() and np.count_nonzero(x,axis=1).max()==1
                assert sorted(abs(x.ravel())) == [0]*46 + [2*scale//135]*2
        else:
            col=a@col
    b=v[1,local[-1,0]]
    assert np.max(abs(v[1,local[12:]]-b))<1e-13
    assert np.max(abs(v[5,local[:12]]-b))<1e-13
    return b*b


def live():
    # Extract the actual engine vector field from the first RK stage at zero
    # elapsed time. Difference opposite probe insertions, subtract linear H.
    from memory_audit import js
    return np.array(js("""
    const {Engine,dot}=require('./engine'),{u}=require('./source').ground()
    const e=new Engine({seed:'transfer',count:17,g:1}),eps=1e-6
    function rate(site,phi){
      const w=e.x.slice().fill(0),o=site===1?132:0
      w.set(u.slice(o,o+132),132*site)
      const q=Math.sqrt(dot(w,w))
      for(let i=0;i<w.length;i++)w[i]/=q
      const [a,b]=e.scratch
      e.multiply(w,w,a,b)
      const linear=dot(w,a),c=Math.cos(phi),s=Math.sin(phi)
      const x=e.x.slice(),y=e.y.slice()
      function evaluate(h){
        for(let i=0;i<w.length;i++){
          e.x[i]=x[i]+h*c*w[i]
          e.y[i]=y[i]+h*s*w[i]
        }
        e.trial(0,1)
        return s*dot(w,e.kx[0])-c*dot(w,e.ky[0])
      }
      const d=(evaluate(eps)-evaluate(-eps))/(2*eps)
      e.x.set(x);e.y.set(y)
      return d-linear
    }
    console.log(JSON.stringify([1,1,2].map(dt=>{
      e.step(dt)
      return [0,1,5].map(site=>[0,Math.PI/4,Math.PI/2].map(phi=>rate(site,phi)))
    })))
    """))


def run():
    from probe_audit import linear_matrix,pairs,n
    h=linear_matrix()
    def rhs(t,z):
        a=z[pairs]
        r=np.linalg.norm(a,axis=1)/np.sqrt(2)
        assert r.max()<1
        force=h@z
        force[pairs]+=a*(r/(1-r))[:,None]
        return -1j*force
    z0=np.zeros(n,complex)
    z0[64:128]=chi*.5
    times=np.linspace(0,4,257)
    sol=solve_ivp(rhs,[0,4],z0,t_eval=times,method='DOP853',rtol=1e-11,atol=2e-14,max_step=.025)
    assert sol.success
    v=template()[[0]+[1]*4+[0]*12]
    z=sol.y.T.reshape(-1,17,132)
    y=np.array([response(s,v) for s in z])
    for site in [slice(1,5),slice(5,None)]:
        assert np.max(np.ptp(y[:,site,:],axis=1))<1e-12
    idx=[0,1,5]
    y=y[:,idx,:]
    b2=onset(h,v)
    t=times[1]
    limits=np.array([[2*b2,0,0],[5,-1,0]])
    limits[1]*=np.sqrt(2)*b2/135
    scaled=y[1,1:]/np.array([t**2,t**5])[:,None]
    assert np.max(abs(scaled-limits)/limits[:,:1])<.03
    print('Leading t² and t⁵ harmonics',limits)
    ideal=y[[64,128,256]]@np.array([[1,1,1],[1,0,-1],[0,1,0]])
    err=np.max(abs(live()-ideal))
    assert err<1e-8,err
    print('JS finite probe maximum error',err)
    for k in [0,64,128,256]:
        print(k/64,y[k],np.linalg.norm(y[k,:,1:],axis=1))
    print('Average over t=0…4',simpson(y,axis=0,x=times)/4)

if __name__=='__main__':
    run()
