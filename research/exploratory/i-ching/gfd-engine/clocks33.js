'use strict'
const assert=require('node:assert/strict')
const {launch}=require('./core31')
const lapse=require('./lapse33'),states=require('./stationary31').corner

// Relative phase of two sites of a tangent perturbation, recovered by
// amplitude differences. Restore the same background before every step.
function relative(e,a,b,h,eps){
  assert.equal(e.weight(a,a),3)
  assert.equal(e.weight(b,b),1)
  assert.equal(e.weight(a,b),0)
  const x=e.x.slice(),y=e.y.slice(),t=e.time
  const m=Math.hypot(x[b],y[b]),u=m?-y[b]/m:0,v=m?x[b]/m:1
  function reset(){
    e.time=t
    e.x.set(x)
    e.y.set(y)
  }
  function phase(dt){
    let ax=0,ay=0,bx=0,by=0
    for(const s of [-1,1]){
      reset()
      for(const j of [a,b]){
        e.x[j]+=s*eps*u
        e.y[j]+=s*eps*v
      }
      e.step(dt)
      ax+=s*e.x[a];ay+=s*e.y[a]
      bx+=s*e.x[b];by+=s*e.y[b]
    }
    return Math.atan2(ax*by-ay*bx,ax*bx+ay*by)
  }
  try{return (phase(h)-phase(-h))/(4*h)}finally{reset()}
}

function check(e,tag,cell=0){
  const k=cell*e.stride
  for(const i of [0,5,8])assert(!e.pairs.some(pair=>pair.includes(k+i)))
  assert.deepEqual(e.pairs.find(pair=>pair.includes(6+k)),[6+k,54+k])
  const predicted=lapse.read(e,cell)
  function rates(delta){
    return [relative(e,k,5+k,delta,delta),relative(e,8+k,6+k,delta,delta)]
  }
  const [ref,load]=rates(.00005),coarse=rates(.0001)
  const error=Math.max(Math.abs(ref-predicted.reference),Math.abs(load-predicted.sensitive))
  const stepChange=Math.max(Math.abs(ref-coarse[0]),Math.abs(load-coarse[1]))
  assert(error<1e-6&&stepChange<2e-6)
  return {tag,cell,...predicted,ref,load,error,stepChange,current:e.current(128+k,129+k)}
}

// Independent registration audit. Locate the peak directly in sampled B
// power and evaluate core flux from complex amplitudes and matrix elements.
function events(amplitude,model){
  const e=launch(6,1,1,model)
  e.x[6]=amplitude
  let p0=0,p1=0,j1=0,arrival=null,coreTurn=null
  const dt=.002
  for(let n=1;n<=950;n++){
    e.step(dt)
    let p=0,j=0
    for(let i=64;i<128;i++){
      p+=e.x[i]**2+e.y[i]**2
      for(let k=128;k<134;k++)j+=2*e.weight(i,k)*(e.x[i]*e.y[k]-e.y[i]*e.x[k])
    }
    if(!arrival&&p1>p0&&p1>p)
      arrival=dt*(n-1+.5*(p0-p)/(p0-2*p1+p))
    if(!coreTurn&&j1>0&&j<=0)
      coreTurn=dt*(n-1+j1/(j1-j))
    if(arrival&&coreTurn)break
    p0=p1;p1=p;j1=j
  }
  assert(arrival&&coreTurn)
  return {amplitude,model,arrival,coreTurn}
}
function run(){
  const rows=[],registration=[]
  for(const g of [1,0]){
    const e=launch(6,1,g,'corner')
    e.step(1)
    const r=check(e,'A012 g='+g)
    assert(g?r.sensitive<.999:r.sensitive===1)
    rows.push(r)
  }
  for(const [i,state] of states.entries()){
    const e=launch(6,2,1,'corner')
    e.x.set(state.x);e.y.set(state.y)
    for(const cell of [0,1]){
      const a=check(e,'vortex '+(26+i),cell)
      e.y.set(state.y.map(v=>-v))
      const b=check(e,'conjugate '+(26+i),cell)
      assert(a.sensitive===b.sensitive&&a.sensitive<.999)
      assert(a.current===-b.current&&Math.abs(a.current)>.01)
      e.y.set(state.y)
      rows.push(a,b)
    }
    e.step(1)
    for(const cell of [0,1])
      assert(Math.abs(lapse.read(e,cell).sensitive-rows[rows.length-4+cell*2].sensitive)<1e-10)
  }
  // Same +X to +Y flow sign, opposite intercell differences of the
  // contact rate on the two prepared branches.
  const positive=rows.filter(r=>r.tag.startsWith('vortex'))
  assert(positive.every(r=>r.current>0))
  const [a,b,c,d]=positive.map(r=>r.sensitive)
  assert(b>a&&d<c)
  for(const model of ['corner','lift']){
    const a=events(.375,model),b=events(1.125,model)
    assert(a.arrival>b.arrival&&a.coreTurn<b.coreTurn)
    registration.push(a,b)
  }
  return {rows,registration}
}
module.exports={run}
if(require.main===module)console.log(JSON.stringify(run(),null,2))
