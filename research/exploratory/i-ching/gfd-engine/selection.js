/* Native signals and separate measurements. No changes to the time integrator. */
const Selection=(()=>{
  'use strict'
  const node=typeof module!=='undefined'
  const {Engine,loop}=node?require('./engine'):GFD
  const act=node?require('./action'):Action
  const probe=node?require('./probe'):Probe
  const mode=act.recover()
  const range=(n,fn)=>Array.from({length:n},(_,i)=>fn(i))
  const sum=r=>r.reduce((s,v)=>s+v,0)
  const mean=r=>sum(r)/r.length
  const variance=r=>{const m=mean(r);return mean(r.map(t=>(t-m)**2))}
  function mixture(p){
    if(!(p>=0&&p<=1))throw Error('Invalid mode fraction')
    const e=new Engine({seed:'origin'})
    e.x.fill(0)
    const u=Math.sqrt(1-p),v=Math.sqrt(p)
    for(let i=0;i<64;i++){
      const k=mode.profile[i]/Math.sqrt(2*mode.size)
      e.x[i]=k*(u-v);e.x[64+i]=k*(u+v)
    }
    e.reference=e.measure();e.initial=e.snapshot()
    return e
  }
  // Only compare to extrema after the centered meter has been integrated.
  function sweep(n=41){
    if(!Number.isInteger(n)||n<3||n>201)throw Error('Use 3–201 samples')
    const T=act.trip(0,32,mode).end
    return range(n,k=>{
      const p=k/(n-1),e=mixture(p),power=[],signed=[],speeds=[]
      for(let j=0;j<48;j++){
        const m=act.inspect(e)
        power.push(m.power[0]/m.norm)
        signed.push(m.signed/m.norm)
        speeds.push(m.speed)
        e.step(T/48)
      }
      const length=mean(speeds)*T,ac=variance(power)
      const three=variance([power[0],power[16],power[32]])
      const swing=Math.max(...power)-Math.min(...power)
      return {p,ac,three,length,swing,signed:mean(signed),energy:e.reference.energy,
        efficiency:length>1e-10?ac/length:0,
        conserved: e.measure().energy-e.reference.energy}
    })
  }
  // For the selected lift of the real Hamiltonian, compare local phase
  // increments on actual TIME edges. Reject a node or ambiguous half turn.
  function readLoop(e){
    if(e.stride!==132)throw Error('Use the resolved cell')
    const z=i=>e.x[i]**2+e.y[i]**2
    const m=e.measure(),edges=loop.map((k,j)=>{
      const i=k+64,l=64+loop[(j+1)%loop.length]
      const re=e.x[i]*e.x[l]+e.y[i]*e.y[l],im=e.x[i]*e.y[l]-e.y[i]*e.x[l]
      const delta=Math.atan2(im,re)
      const ok=Math.min(z(i),z(l))>1e-16*m.norm&&Math.abs(delta)<Math.PI-1e-8
      return {i,j:l,delta,current:e.current(i,l),ok}
    })
    const currents=edges.map(r=>r.current)
    return {edges,current:sum(currents),node:z(64)/m.norm,
      winding:edges.every(r=>r.ok)?Math.round(sum(edges.map(r=>r.delta))/(2*Math.PI)):null,
      min:Math.min(...currents),max:Math.max(...currents),
      positive:currents.filter(q=>q>1e-12*m.norm).length,negative:currents.filter(q=>q< -1e-12*m.norm).length}
  }
  function loopTrace(seed,n=120){
    const e=new Engine({seed})
    return range(n+1,j=>{
      if(j)e.step(1/40)
      return {time:j/40,...readLoop(e)}
    })
  }
  // Measure two local observables before inverting any constitutive law.
  function response(m,g=1,sign=-1){
    if(!(m>=.01&&m<=.8&&g>=.1&&g<=2&&Math.abs(sign)===1))throw Error('Invalid contact trial')
    function state(strength,eps){
      const e=new Engine({seed:'origin',g:strength})
      e.x.fill(0)
      for(let i=0;i<64;i++){
        e.x[i]=m*mode.profile[i]*(1+eps)
        e.x[64+i]=sign*m*mode.profile[i]*(1-eps)
      }
      return e
    }
    const h=.005
    function frequency(strength){
      const e=state(strength,0),j=mode.profile.indexOf(1)
      e.step(h)
      return -Math.atan2(e.y[j],e.x[j])/h
    }
    function curvature(eps){
      const e=state(g,eps)
      const contrast=()=>{const t=e.measure();return (t.power[0]-t.power[1])/t.norm}
      const start=contrast()
      e.step(h)
      const a=contrast()/start
      e.step(h)
      return (30-32*a+2*contrast()/start)/(12*h*h)
    }
    const omega2=(4*curvature(.0005)-curvature(.001))/3
    const delta=-2*sign*mode.coupling
    const x0=(frequency(g)-frequency(0))/g,x1=(omega2/delta-delta)/g
    return {m,g,sign,omega2,x0,x1,drained:x0/(1+x0),bound:2*x1/(1+2*x1+Math.sqrt(1+4*x1))}
  }
  function trial(amplitude=1,g=1,source=1){
    const series=[false,true].map(quadrature=>{
      const r=probe.trace({amplitude,quadrature,g,source,steps:16})
      return r.rows.map(row=>row.accel*r.distance**2/amplitude**2)
    })
    return {x:range(17,i=>i/16),series}
  }
  // Columns of the transfer operator from the two signed modes. Optimize
  // the actual power on the neighbour using a Hermitian two by two matrix.
  function receiver(law='resolved',port=0){
    const [u,v]=[1,-1].map(sign=>{
      const e=new Engine({count:2,seed:'origin',interface:law,port})
      e.x.fill(0)
      mode.profile.forEach((t,j)=>{
        e.x[j]=t/Math.sqrt(2*mode.size)
        e.x[j+64]=sign*e.x[j]
      })
      return e
    })
    return range(100,j=>{
      u.step(.1);v.step(.1)
      let a=0,b=0,re=0,im=0
      for(let k=132;k<264;k++){
        a+=u.x[k]**2+u.y[k]**2;b+=v.x[k]**2+v.y[k]**2
        re+=u.x[k]*v.x[k]+u.y[k]*v.y[k]
        im+=u.x[k]*v.y[k]-u.y[k]*v.x[k]
      }
      const mid=(a+b)/2,h=Math.hypot((b-a)/2,re,im)
      return {t:(j+1)/10,p:h<1e-13?null:.5+(b-a)/(4*h),
        phase:Math.hypot(re,im)<1e-13?null:-Math.atan2(im,re),
        best:mid+h,balanced:mid+Math.hypot(re,im)}
    })
  }
  return {mixture,sweep,readLoop,loopTrace,response,trial,receiver}
})()
if(typeof module!=='undefined')module.exports=Selection
