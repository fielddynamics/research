"""Can the four Field Origin coordinates control the exchange clock? See THROAT18.md."""
import numpy as np
from scipy.integrate import solve_ivp
from reference.gfd64.model import full, chi, contacts
from memory_audit import js
from vortex17 import carrier, shift, h as periodic

ij=np.vstack([contacts,contacts+64])
flip=chi.copy()
flip[contacts[4]]*=-1
launches=dict(signed=chi,flipped=flip,even=chi**2)


def matrix(gain=1.,direct=1.):
    h=full()
    h[128:,:128]*=gain
    h[:128,128:]*=gain
    h[:64,64:128]*=direct
    h[64:128,:64]*=direct
    return h


def run(name,gain=1.,direct=1.,rtol=2e-11):
    h=matrix(gain,direct)
    initial=np.zeros(132,complex)
    initial[64:128]=launches[name]/2
    norm=np.vdot(initial,initial).real
    def rhs(t,z):
        y=h@z
        a=z[ij]
        r=np.linalg.norm(a,axis=1)/np.sqrt(2)
        assert max(r)<1
        y[ij]+=a*(r/(1-r))[:,None]
        return -1j*y
    def event(t,z):
        # Only edges entering the chamber can change its power.
        return 2*np.imag(np.vdot(z[:64],h[:64,64:]@z[64:]))
    event.direction=-1
    sol=solve_ivp(rhs,(0,1.),initial,method='DOP853',rtol=rtol,atol=rtol*.01,
                  events=event,max_step=.01)
    assert sol.success
    total=abs(sol.y)**2
    assert np.max(abs(total.sum(axis=0)-norm))<1e-9
    if name=='signed' and direct==0:
        assert np.max(total[:64])<1e-22
    z=sol.y[:,-1]
    out=dict(endpoint=total[:64,-1].sum()/norm,origin=total[128:,-1].sum()/norm)
    if direct==0:
        return out
    assert sol.t_events[0].size>0
    z=sol.y_events[0][0]
    return dict(out,t=float(sol.t_events[0][0]),share=float(np.vdot(z[:64],z[:64]).real/norm))


def metadata():
    rows=[]
    for gain in np.linspace(0,1,11):
        row=dict(gain=float(gain))
        for name in launches:
            a=run(name,gain)
            row[name]=a['t']
            row[name+'Share']=a['share']
        rows.append(row)
    return dict(rows=rows)


def vortex(mu):
    z=carrier(mu)
    _,f=shift(z)
    O=slice(128,132)
    flux=[]
    rates=[]
    for sl in (slice(0,64),slice(64,128)):
        a=z[sl]
        flux.append(-2*np.vdot(a,periodic[sl,O]@z[O]).imag)
        dz=-1j*(periodic[sl]@z+f[sl]*a)
        rates.append(-np.vdot(a,dz).imag/np.vdot(a,a).real)
    assert abs(sum(flux))<1e-13 and flux[0]>0
    assert max(abs(np.asarray(rates)-mu))<1e-10 and abs(z[128])<1e-12
    print('mu, A to Origin, B to Origin, phase rates',mu,flux,rates)


def audit():
    P=np.zeros((132,2))
    P[:64,0]=chi
    P[64:128,1]=chi
    for direct in (0,1):
        for gain in (0,1):
            assert np.array_equal(matrix(gain,direct)@P,P@np.array([[3,-2*direct],[-2*direct,3]]))
    h=full()
    assert np.array_equal(contacts[4],[6,54])
    for name,y in (('signed',chi),('flipped',flip)):
        q=np.r_[np.zeros(64),y/2,np.zeros(4)]
        assert q@h@q==18 and q@q==6
        assert abs(np.linalg.norm((h@q)[:64])**2-24)<1e-12
        assert np.array_equal((h@q)[128:],np.zeros(4))
        assert np.array_equal((h@(h@q))[128:],np.zeros(4) if name=='signed' else [0,2,2,0])
    data=metadata()['rows']
    for row in data:
        print(row)
        assert abs(row['signed']-.78790576974)<1e-10 and abs(row['signedShare']-1)<1e-10
    assert all(a['even']>b['even'] for a,b in zip(data,data[1:]))
    assert .814<data[-1]['flippedShare']<.815
    controls={k:run(k,direct=0) for k in launches}
    print('Origin only',controls)
    assert controls['signed']['endpoint']<1e-20 and controls['even']['endpoint']>.34
    # JS uses the native engine with the indicated links removed by symmetric masks.
    import json
    cases=[]
    for gain,direct in [(1,1),(0,1),(1,0)]:
        for name,y in launches.items():
            a=run(name,gain,direct,rtol=1e-12)
            cases.append(dict(y=y.tolist(),gain=gain,direct=direct,t=a.get('t',1),power=a.get('share',a['endpoint'])))
    actual=js("""
const {Engine}=require('./engine')
console.log(JSON.stringify("""+json.dumps(cases)+""".map(({gain,direct,t,y})=>{
  const e=new Engine({seed:'transfer',g:1})
  e.x.set(y.map(a=>a/2),64)
  const {ptr,j,v}=e.H
  for(let i=0;i<132;i++)for(let k=ptr[i];k<ptr[i+1];k++){
    if(i>=128||j[k]>=128)v[k]*=gain
    else if((i<64)!==(j[k]<64))v[k]*=direct
  }
  e.step(t)
  const a=e.measure()
  return [a.power[0]/6,a.norm]
})))
""")
    err=max(abs(a[0]-c['power']) for a,c in zip(actual,cases,strict=True))
    assert err<1e-9 and all(abs(n-6)<1e-9 for _,n in actual)
    print('JS check at extrema and endpoints',err)
    for mu in (10.,12.,15.,20.,24.,30.):
        vortex(mu)
    print('PASS signed subspace, matched energies, link ablations and vortex rates')


if __name__=='__main__':
    audit()
