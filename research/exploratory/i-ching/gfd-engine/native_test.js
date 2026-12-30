/* Verify the instrument using live engine states. Optional CSV ledger to stdout. */
'use strict'
const assert=require('node:assert/strict')
const flow=require('./native_flow')
const trial=require('./native_trial')
const {Engine}=require('./engine')
const check=(a,b,tol=1e-10)=>assert(Math.abs(a-b)<tol,a+' vs '+b)
const csv=process.argv[2]==='--csv'
assert.deepEqual(flow.shell(),{diagonal:3,coupling:-2,rate:4})
assert.throws(()=>flow.root(0))
assert.throws(()=>flow.root(513))
assert.throws(()=>flow.events({seed:'pulse'},3,.05,'signed'))
assert.throws(()=>flow.events({},2,.25))
let drift=0
for(const cfg of [{seed:'tile'},{seed:'transfer'},{seed:'pulse'},{seed:'tile',g:1},
  {seed:'transfer',g:1},{seed:'transfer',count:2,port:1}]){
  const a=trial.experiment(cfg),b=trial.experiment(cfg,.025)
  for(const k of ['total','signed'])if(a[k]){
    a[k].forEach((sample,i)=>{
      drift=Math.max(drift,Math.abs(sample.time-b[k][i].time))
      const {g,delta,weights}=sample
      check(g.reduce((x,y)=>x+y),1)
      check(delta[1],weights[3])
      check(weights[0],0);check(weights[7],0);check(weights.reduce((x,y)=>x+y),0)
      if(cfg.count===2)check(2*delta[0],-3*weights[1]-2*weights[2]-3*weights[3]-6*weights[4]-5*weights[5])
    })
  }
  if(a.signed){
    const e=new Engine(cfg)
    e.step(.39)
    const delta=1e-5,v=flow.projection(e,true).velocity
    e.step(delta)
    const p=flow.projection(e).D
    e.step(-2*delta)
    check((p-flow.projection(e).D)/(2*delta),v,1e-7)
  }
}
assert(drift<1e-9)
const ref=trial.reference(),t=trial.score({seed:'transfer'},ref),a=trial.score({seed:'tile'},ref)
assert.equal(ref.steps.length,332)
assert.equal(ref.steps.at(-1).word,'032')
assert.deepEqual([t.wins,t.tied,a.wins,a.tied],[0,116,7,0])
check(t.mean,116/(24*332))
check(a.mean,.0151234048688265)
assert(!require.cache[require.resolve('./core_clock')],'The event generator should not load the BBP algorithm')
if(csv){
  console.log('n,time,digit,lower,upper,word,distinct_pairs,transfer_target_power,transfer_peak,transfer_peak_count,tile_target_power,tile_peak,tile_peak_count')
  for(const [j,r] of t.ticks.entries()){
    const u=a.ticks[j]
    console.log([r.n,r.n*ref.tick,r.digit,r.a,r.b,r.word,r.size,r.onTarget,r.peak,r.leaders,u.onTarget,u.peak,u.leaders].join(','))
  }
}else{
  console.log('PASS halved event search step, maximum drift',drift)
  console.log('PASS signed velocity, locality identities, silent channels and error controls')
  console.log('PASS generated 332 transitions without loading BBP, signed transfer and tile means',t.mean,a.mean)
}
