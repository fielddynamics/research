"""Pascal chamber exchange by first integral and by native dynamics. TICKS18.md."""
from math import sin, sqrt, pi, log1p, cos
from scipy.optimize import brentq
from scipy.integrate import quad, solve_ivp
from memory_audit import js
from native_clock import exact

def ratio(R,t):
    # Split the logarithms at s near R and eliminate the removable endpoint.
    r,s=R*sin(t),R*cos(t)
    if not r:
        return 0.
    d=r*r/(R+s)
    return (-log1p(-d/(1-s))-d+log1p(-r)+r)/(2*r*s)

def critical():
    return brentq(lambda R:ratio(R,pi/4)-1,.925,.926,xtol=1e-15)

def row(R):
    if not 0<R<1 or abs(R-critical())<1.e-10:
        raise ValueError('Use a positive subcapacity launch away from the separatrix')
    def speed_inv(t):
        u=ratio(R,t)
        return .5/sqrt((1-u)*(1+u))
    full=R<critical()
    if full:
        T=2*quad(speed_inv,0,pi/4,epsabs=5e-12,epsrel=5e-12)[0]
        share=1.
    else:
        end=brentq(lambda t:ratio(R,t)-1,0.,pi/4,xtol=1e-15)
        # t=end-v² removes the square-root singularity at the turning point.
        T=quad(lambda v:2*v*speed_inv(end-v*v),0,sqrt(end),epsabs=2e-9,epsrel=2e-9)[0]
        share=sin(end)**2
    return dict(R=float(R),peak=T,period=2*T,share=share,rate=pi/(4*T) if full else 0.,transfer=full)

def metadata():
    grid=[.05,.1,.2,.3,.4,.5,.6,.7,.75,.8,.85,.88,.9,.91,.92,.925,.9256,.92566,
          .92568,.9257,.926,.93,.94,.95,.96,.97,.98,.985,.99]
    return dict(critical=critical(),rows=[row(r) for r in grid])

def direct(R):
    # Detect extrema from a time integration without supplying the period.
    def rhs(_,y):
        a,b=y
        return [-1j*(-2*b+abs(a)*a/(1-abs(a))),
                -1j*(-2*a+abs(b)*b/(1-abs(b)))]
    def zero(t,y):
        return (y[0].conjugate()*y[1]).imag
    T=9. if R<.94 else 1.
    sol=solve_ivp(rhs,(0,T),[0j,complex(R)],method='DOP853',events=zero,
                  rtol=1e-12,atol=1e-14,max_step=.02)
    assert sol.success and len(sol.t_events[0])>=3
    return [[float(t),float(abs(y[0]/R)**2)] for t,y in
            zip(sol.t_events[0][1:3],sol.y_events[0][1:3])]

def audit():
    exact()
    data=metadata()
    print('critical',data['critical'])
    assert .925<critical()<.926
    rates=[q['rate'] for q in data['rows'] if q['transfer']]
    assert all(a>b for a,b in zip(rates,rates[1:]))
    code="""
    const {Engine}=require('./engine')
    function scan(R){
      const e=new Engine({seed:'transfer',g:1})
      for(let j=64;j<128;j++)e.x[j]*=2*R
      const [a,b]=e.scratch,m=e.measure()
      function flow(){
        e.multiply(e.x,e.y,a,b)
        let u=0
        for(let j=0;j<64;j++)u+=e.x[j]*b[j]-e.y[j]*a[j]
        return u
      }
      const h=.003,ev=[]
      e.step(h)
      for(let n=0;n<3100 && ev.length<2;n++){
        const sign=Math.sign(flow()),t=e.time,x=e.x.slice(),y=e.y.slice()
        e.step(h)
        if(sign*flow()>0)continue
        const seek=dt=>{e.x.set(x);e.y.set(y);e.time=t;e.step(dt)}
        let lo=0,hi=h
        for(let k=0;k<34;k++){
          const mid=(lo+hi)/2
          seek(mid)
          if(sign*flow()>0)lo=mid
          else hi=mid
        }
        const z=e.measure()
        if(Math.abs(z.energy-m.energy)>1e-7)throw Error('Energy drift')
        ev.push([e.time,z.power[0]/m.norm])
        e.step(h)
      }
      return ev
    }
    console.log(JSON.stringify([.5,.9,.92566,.92568,.93,.98].map(scan)))
    """
    native=js(code)
    for R,events in zip([.5,.9,.92566,.92568,.93,.98],native,strict=True):
        q=row(R)
        expect=[[q['peak'],q['share']],[q['period'],0]]
        def error(obs):
            return max(abs(v-w) for x,y in zip(obs,expect,strict=True)
                       for v,w in zip(x,y,strict=True))
        a=error(events)
        b=error(direct(R))
        print(q,'JS, ODE event errors',a,b)
        assert max(a,b)<1e-8
    print('PASS transfer clocks, stall and partial returns')

if __name__=='__main__':
    audit()
