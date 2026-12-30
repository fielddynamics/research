const assert=require('node:assert/strict')
const d=require('./core25_data'),p=require('./core25')
let checks=0,error=0
function near(a,b,eps=1e-8){
  checks++;error=Math.max(error,Math.abs(a-b))
  assert(Math.abs(a-b)<eps,[a,b])
}
for(const [depth,subject] of [[2,d.throat.release],[3,d.throat.deeper]]){
  const e=p.launch(depth)
  for(const r of subject.rows){
    e.step(r.t-e.time)
    const q=p.read(e),m=e.measure()
    for(const k of Object.keys(q))near(q[k],r[k])
    near(m.norm,e.reference.norm);near(m.energy,e.reference.energy)
  }
}
for(const sign of [false,true]){
  const q=p.read(p.launch(2,sign))
  const expected=sign?d.throat.conjugate:d.throat.seed
  for(const k of Object.keys(q))near(q[k],expected[k],1e-12)
}
const e=p.launch()
e.step(d.throat.release.firstLoss)
near(p.read(e).outlet,0,1e-12)
for(const q of [...Object.values(d.main),...Object.values(d.controls)]) {
  for(const [k,powers] of q.power.entries())powers.forEach((x,i)=>{
    near(x-powers[0]+2*q.source[k][i]+q.flux[k][i],0,1e-6)
  })
}
assert(d.probe.reflection.rows[3].acc[0]*d.probe.reflection.rows[3].acc[1]<0)
console.log('Passed',checks,'comparisons including regional balance. Max error',error)
