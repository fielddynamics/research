'use strict'
const assert=require('node:assert/strict')
const {run}=require('./packet')
const near=(a,b,tol=1e-8)=>assert(Math.abs(a-b)<tol,`${a} vs ${b}`)
const inward=run(),outward=run({direction:-1}),quadrature=run({phase:Math.PI/2})
for(const [d,rows] of [[1,inward],[-1,outward],[1,quadrature]]){
  near(rows[0].source,3/Math.SQRT2)
  near(rows[0].sourceVelocity,-.143858807764*d)
  for(const key of ['delta','velocity','acceleration'])near(rows[0][key],0)
  assert(rows.at(-1).delta>0)
  assert(rows.every(q=>Math.abs(q.norm-1)<.001))
  console.log('v0, t=1 displacement, velocity, acceleration',rows[0].sourceVelocity,rows.at(-1).delta,rows.at(-1).velocity,rows.at(-1).acceleration)
}
const ref=inward.at(-1)
near(ref.delta,.001321703247)
near(ref.acceleration,-.00517841748,2e-7)
assert(inward[10].acceleration>0 && outward.at(-1).acceleration>0)
near(quadrature.at(-1).vacuum,ref.vacuum)
assert(quadrature.at(-1).acceleration<5*ref.acceleration)
for(const opt of [{g:0},{scale:0}])for(const r of run(opt)){
  near(r.delta,0);near(r.velocity,0);near(r.acceleration,0)
}
for(const eps of [1e-4,1e-6]){
  const q=run({eps}).at(-1)
  near(q.delta,ref.delta,3e-8)
  near(q.acceleration,ref.acceleration,5e-7)
}
// Independent check of the time derivatives at t=1 from displacements only.
const dense=run({steps:205,duration:1.025})
const central=k=>(dense[200+k].delta+dense[200-k].delta-2*dense[200].delta)/(k*.005)**2
near((4*central(1)-central(2))/3,ref.acceleration,2e-6)
near((dense[201].delta-dense[199].delta)/.01,ref.velocity,2e-6)
assert.throws(()=>run({direction:0}))
console.log('PASS moving probe, opposite velocities, phase, vacuum, no contact, epsilon and derivative convergence')
