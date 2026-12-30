'use strict'
const assert=require('node:assert/strict'), d=require('./clock18_data'), p=require('./closure18')
let checks=0, worst={}
function check(group,x,y,tol=1e-7){
  const err=Math.abs(x-y)
  assert.ok(err<tol,group+' '+x+' vs '+y)
  checks++;worst[group]=Math.max(err,worst[group]||0)
}
check('threshold',p.critical(),d.ticks.critical,1e-12)
for(const {R,rows} of d.dualclock){
  const {e}=p.seed(R)
  check('budget',e.reference.norm,32,1e-11)
  check('budget',e.reference.energy,152,1e-11)
  const trace=p.trace(R)
  assert.equal(trace.length,rows.length)
  trace.forEach(({arr,ref,stay,t},j)=>{
    check('arrival',arr,rows[j].arr)
    check('beat',ref,rows[j].ref)
    check('clock',t,rows[j].t)
    check('sum',arr+stay,1)
  })
  const test=p.peak(R), q=d.ticks.rows.find(x=>x.R===R)
  for(const k of ['peak','share'])check('peak',test[k],q[k],1e-6)
}
const full=p.trace(.9)
p.trace(.9,.5).forEach((q,j)=>{
  if(j%2===0)for(const k of ['ref','stay','arr'])check('shared rate',q[k],full[j/2][k])
})
for(const q of d.work.rows){
  const z=p.peak(.5,1,q.theta)
  check('phase',z.peak,q.tick)
  check('phase',z.share,q.share)
}
assert.throws(()=>p.trace(1))
assert.throws(()=>p.trace(.5,0))
assert.throws(()=>p.seed(.5,true,17))
for(const R of [.5,.92566]){
  const z=p.peak(R,17),q=d.open.rows.find(x=>x.R===R)
  for(const k of ['peak','share','escaped'])check('ports',z[k],q[k],1e-6)
}
console.log(worst)
console.log('PASS',checks,'Study 18 comparisons')
