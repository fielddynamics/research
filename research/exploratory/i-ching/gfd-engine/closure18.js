/* Study 18. Two clocks on one unmodified 132-coordinate Hamiltonian. */
const Closure18=(()=>{
  'use strict'
  const {Engine}=typeof module==='undefined'?GFD:require('./engine')
  function seed(R,reference=true,count=1,phase=0){
    if(!(R>0&&R<1)||!Number.isFinite(phase))throw Error('Invalid launch')
    if(reference&&(R<.05||R>.93||count!==1||phase!==0))throw Error('Fixed-budget control needs one signed cell and 0.05 ≤ R ≤ 0.93')
    const e=new Engine({seed:'transfer',g:1,count})
    for(let i=64;i<128;i++)e.x[i]*=2*R
    if(phase!==0){
      for(const pair of [0,4,8,10])for(const i of e.pairs[12+pair]){
        e.y[i]=e.x[i]*Math.sin(phase)
        e.x[i]*=Math.cos(phase)
      }
    }
    let a=0,b=0
    if(reference){
      const m=e.measure()
      const six=(152-m.energy-2*(32-m.norm))/4,two=32-m.norm-six
      if(!(six>0&&two>0))throw Error('Insufficient reference budget')
      a=Math.sqrt(two/96);b=Math.sqrt(six/32)
      for(let f=0;f<4;f++)for(let u=0;u<4;u++){
        const j=20*f+u
        e.x[j]=a*(u===f?3:1)+b*(u===f?1:-1)
        e.x[j+64]=-e.x[j]
      }
    }
    e.reference=e.measure();e.initial=e.snapshot()
    return {e,R,a,b}
  }
  function signed({e,R},offset=0){
    let x=0,y=0
    for(let j=0;j<64;j++){
      const s=e.local.nodes[j].chi
      x+=s*e.x[j+offset];y+=s*e.y[j+offset]
    }
    return (x*x+y*y)/(24*R)**2
  }
  function trace(R=.9,scale=1){
    if(!(scale>0&&scale<=1))throw Error('Invalid control rate')
    const state=seed(R),{e,a,b}=state
    const rows=[]
    for(let j=0;j<=160;j++){
      if(j)e.step(scale/40)
      const m=e.measure(),ref=((3*a+b)**2-e.x[0]**2-e.y[0]**2)/(12*a*b)
      const arr=signed(state),stay=signed(state,64)
      if(Math.abs(m.norm-32)>1e-7||Math.abs(m.energy-152)>1e-6||Math.abs(arr+stay-1)>1e-7)throw Error('Conservation failure')
      rows.push({t:j/40,arr,stay,ref})
    }
    return rows
  }
  // Locate the first stationary A power without feeding the event time
  // or the theoretical critical radius into the solver.
  function peak(R,count=1,phase=0){
    const {e}=seed(R,false,count,phase)
    const [a,b]=e.scratch
    function flow(){
      e.multiply(e.x,e.y,a,b)
      let v=0
      for(let j=0;j<64;j++)v+=e.x[j]*b[j]-e.y[j]*a[j]
      return v
    }
    const h=.006
    for(let i=0;i<1100;i++){
      const x=e.x.slice(),y=e.y.slice(),t=e.time
      e.step(h)
      if(flow()>0)continue
      let lo=0,hi=h
      for(let j=0;j<31;j++){
        const m=(lo+hi)/2
        e.x.set(x);e.y.set(y);e.time=t;e.step(m)
        if(flow()>0)lo=m
        else hi=m
      }
      const m=e.measure(),norm=e.reference.norm
      let power=0
      for(let j=0;j<64;j++)power+=e.x[j]**2+e.y[j]**2
      if(Math.abs(m.norm-norm)>1e-7||Math.abs(m.energy-e.reference.energy)>1e-6)throw Error('Conservation failure')
      return {R,peak:e.time,share:power/norm,escaped:m.cells.slice(1).reduce((s,q)=>s+q,0)/norm}
    }
    throw Error('No event in measurement window')
  }
  function critical(){
    const F=r=>-Math.log1p(-r)-r-r*r/2
    let lo=.5,hi=.999
    for(let i=0;i<52;i++){
      const r=(lo+hi)/2
      if(F(r)-2*F(r/Math.SQRT2)>r*r)hi=r
      else lo=r
    }
    return (lo+hi)/2
  }
  return {seed,trace,peak,critical}
})()
if(typeof module!=='undefined')module.exports=Closure18
