/* Study 17. Native signed launch, localized iteration and TIME release. */
const Persistent=(()=>{
  'use strict'
  const node=typeof module!=='undefined'
  const {Engine,dot}=node?require('./engine'):GFD
  const mass=node?require('./mass'):Mass
  const data=node?require('./persistent_data'):PersistentData
  function cost(r){
    if(r<.0001)return 2*r*(1/3+r*(1/4+r*(1/5+r/6)))
    return 2*(-Math.log1p(-r)-r-r*r/2)/(r*r)
  }
  function floor(R){
    if(!(R>0&&R<1))throw Error('Choose a radius inside capacity')
    const energy=3+cost(R),cap=7+cost(R/Math.SQRT2)
    const f=p=>p*cost(R*Math.sqrt(p))
    let lo=.5,hi=1
    if(energy>cap)for(let i=0;i<50;i++){
      const m=(lo+hi)/2
      if(7+f(m)+f(1-m)>energy)hi=m
      else lo=m
    }
    return {R,energy,cap,lower:energy>cap?lo:0}
  }
  function bare(R=.98){
    if(!(R>=.1&&R<=.99))throw Error('Use a radius from 0.1 to 0.99')
    const e=new Engine({count:17,g:1,seed:'transfer'})
    for(let i=64;i<128;i++)e.x[i]*=2*R
    const ref=e.measure(),lower=floor(R).lower
    return Array.from({length:41},(_,n)=>{
      if(n)e.step(.025)
      const m=e.measure()
      const share=e.x.slice(64,128).reduce((s,x,i)=>s+x*x+e.y[i+64]**2,0)/ref.norm
      if(Math.abs(m.energy-ref.energy)>1e-6||Math.abs(m.norm-ref.norm)>1e-7||share+1e-9<lower)throw Error('Conservation failure')
      return {t:n/40,share,outer:m.cells.slice(1).reduce((a,b)=>a+b)/ref.norm}
    })
  }
  function localized(mu=48){
    if(!(mu>=24&&mu<=96))throw Error('Choose frequency 24 to 96')
    const e=new Engine({count:17,g:1,seed:'transfer'})
    const chi=e.x.slice(64,128).map(v=>2*v)
    const r=e.scratch[2],s=e.scratch[3]
    const apply=()=>{
      e.multiply(e.x,e.y,r,s)
      for(const [i,j] of e.pairs){
        const R=Math.hypot(e.x[i],e.x[j])/Math.SQRT2
        if(!(R<1))throw Error('Capacity')
        const f=R/(1-R)
        r[i]+=f*e.x[i];r[j]+=f*e.x[j]
      }
    }
    e.x.set(chi.map(v=>v*(1-1/(mu-2))),64)
    for(let step=0;step<68;step++){
      const a=dot(chi,e.x.subarray(0,64))/24,b=dot(chi,e.x.subarray(64,128))/24
      apply()
      for(let i=0;i<r.length;i++)e.x[i]=r[i]/mu
      e.x.set(chi.map(v=>v*(1-1/(mu-2+2*a/b))),64)
    }
    apply()
    const residual=Math.sqrt(r.reduce((n,v,i)=>n+(v-mu*e.x[i])**2,0))
    if(residual>1e-10)throw Error('Stationary solve failed')
    e.reference=e.measure();e.initial=e.snapshot()
    return {e,residual}
  }
  const loop=[4,6,3,9,8,11,1,14,12,13,2,7].map(i=>64+i)
  function circulation(mu=30,hand=1){
    const v=data.vortex.rows.find(q=>q.mu===mu)
    if(!v||![1,-1].includes(hand))throw Error('Choose a certified state')
    const e=mass.periodic('resolved',1,1)
    e.x.set(v.x);e.y.set(v.y.map(y=>hand*y))
    e.reference=e.measure();e.initial=e.snapshot()
    return e
  }
  function read(e){
    const phase=loop.map(i=>Math.atan2(e.y[i],e.x[i]))
    const currents=loop.map((i,j)=>e.current(i,loop[(j+1)%12]))
    let angle=0
    phase.forEach((t,i)=>{
      const a=phase[(i+1)%12]-t
      angle+=Math.atan2(Math.sin(a),Math.cos(a))
    })
    return {phase,currents,winding:Math.round(angle/(2*Math.PI)),current:currents.reduce((s,v)=>s+v,0)}
  }
  function replay(mu=30,hand=1){
    const e=circulation(mu,hand),x=e.x.slice(),y=e.y.slice()
    return Array.from({length:41},(_,i)=>{
      if(i)e.step(.025)
      const t=i/40,c=Math.cos(mu*t),s=Math.sin(mu*t),m=e.measure()
      let err=0
      for(let j=0;j<x.length;j++)err+=(c*x[j]+s*y[j]-e.x[j])**2+(c*y[j]-s*x[j]-e.y[j])**2
      if(err>1e-12||Math.abs(m.energy-e.reference.energy)>1e-6)throw Error('Release failed')
      return {t,...read(e),error:Math.sqrt(err),power:m.cells}
    })
  }
  return {floor,bare,localized,circulation,read,replay}
})()
if(typeof module!=='undefined')module.exports=Persistent
