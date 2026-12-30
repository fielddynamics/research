'use strict'
const assert=require('node:assert/strict')
const {Engine}=require('./engine'),mass=require('./mass'),c=require('./closure29')
const ref=require('./closure29_refs.json'),exp=require('./experiments')
let max=0
function close(v,w,tol=1e-11){
  assert(Math.abs(v-w)<tol,v+' vs '+w)
  max=Math.max(max,Math.abs(v-w))
}
function check(e,a){
  const before=e.snapshot(),r=c.inspect(e)
  assert.deepEqual(e.snapshot(),before)
  close(r.defect,r.phase+r.empty+r.balance)
  close(r.drift,0)
  if(r.grades)close(r.defect,r.grades.reduce((x,y)=>x+y))
  if(a){
    for(const k of ['q','mu','speed','peak'])close(r[k],a[k])
    a.grades.forEach((s,j)=>close(s,r.grades[j]))
  }
  return r
}
for(const a of ref.cases){
  const e=a.cells===1?new Engine({g:a.g}):mass.periodic('resolved',1,a.g)
  e.x.set(a.x);e.y.set(a.y)
  const r=check(e,a)
  e.step(1e-6)
  close(c.distance(e,a)/1e-6,r.speed,2e-6)
}
ref.scans.forEach(r=>check(c.mixed(r.a,1,Math.PI/2),r))
;[c.linked(1,0),c.linked(1),c.linked()].forEach((e,i)=>check(e,ref.pair[i]))
const walk=exp.run('field29',0)
close(walk.series[0].values[48],1)
close(walk.series[0].values[96],0)
assert(Math.max(...walk.series[1].values)<1e-11)
exp.run('field29',6).series[0].values.forEach((v,i)=>close(v*v,ref.masks[i]))
const rotor=new Engine({seed:'whirl'})
assert(Math.abs(rotor.ring(0,1,0))>.1 && check(rotor).speed<1e-12)
close(check(c.signed(0,.25,0)).empty,4)
for(const mode of ['fine','coarse','return'])for(const count of [1,2,5,17]){
  const e=new Engine({mode,count})
  e.step(.08)
  const a=check(e),r=exp.run('field29',-1,e.snapshot())
  close(r.closure.speed,a.speed)
  assert.equal(r.x.length,e.length)
}
const bad=c.signed(1,1.1,0)
assert.throws(()=>c.inspect(bad),/capacity/)
bad.x.fill(0)
assert.throws(()=>c.inspect(bad),/nonzero/)
console.log('PASS reference states, tree, phase, distance, returns, current lab and domain. Maximum error including finite step',max)
