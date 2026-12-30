'use strict'
const g=require('./geometry16'),d=require('./geometry16_data')
const assert=require('node:assert/strict')
const near=(a,b,t=1e-9)=>assert(Math.abs(a-b)<t,a+' vs '+b)
for(const row of d.clocks){
  const s=g.medium(row.Q),v=g.beats(row.Q)
  for(const k of ['plus','minus','ratio'])near(v[k],row[k])
  near(s.lapse,row.lapse);near(s.speed**2,s.stiffness/s.compress)
  assert(s.speed<s.frozenSpeed)
}
for(const [k,s,w] of [[.4,.107711162255,.998268252023],[.05,.100374213894,.999976767578],[.0125,.100259835332,.999998551528]]){
  const r=g.branch(6,k)
  near(r.phase,s,1e-8);near(r.weight,w);assert(r.residual<1e-9)
}
near(g.moment(6,.0125).rms,.142425094458,1e-8)
for(const q of g.timeTrace())for(const p of q.target)near(p,1/9)
for(const h of [1,2,4,8,16,32]){
  const q=g.location(h)
  near(q.r**2,24*h*h+8*h+3)
  assert.deepEqual(q.p,[-4*h-1,-2*h-1,1-2*h])
  assert.equal(q.depth,4*h+1)
}
near(g.orbit(1,20),require('./collective').alternant(require('./engine').S.map(v=>-20*require('./engine').dot(v,[1,2,3])/(8*Math.sqrt(14)))).size*17280)
near(g.flux(.5,[1,2,3]).transverse,.008393869253)
near(g.flux(.5,[1,0,0]).parallel,1/3)
const radii=g.equalRadii()
near(radii[20].r[0],.449831577749);near(radii[20].r[1],.465834628499)
for(const q of radii[0].r)near(q,.5)
const r=d.release
const {e,signal}=g.plane(r.Q,r.N,r.epsilon)
near(signal(),r.epsilon)
let maxError=0
const count=process.argv.includes('--full')?r.rows.length:2
for(const q of r.rows.slice(0,count)){
  e.step(q.t-e.time)
  const m=e.measure(),error=Math.abs(signal()/r.epsilon-q.full)
  maxError=Math.max(error,maxError)
  near(m.energy,e.reference.energy,1e-7); near(m.norm,e.reference.norm,1e-8)
  for(let j=0;j<r.N;j++)near((2*m.cells[j]-r.Q)/r.epsilon,q.profile[j],1e-6)
  assert(error<1e-7)
}
console.log('PASS metric, clocks, orbits, radii, acoustic mode and plane release. Samples',count,'max signal error',maxError)
