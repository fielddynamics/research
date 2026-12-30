/* Node-only tests for the paired Field Origin experiment. */
'use strict'
const assert=require('node:assert/strict')
const {trace,gravity}=require('./probe')
function checked(options){
  const r=trace(options)
  assert.ok(r.normDrift<1e-10&&r.energyDrift<1e-10&&r.maxRadius<.2)
  assert.equal(r.rows[0].shift,0)
  assert.equal(r.rows[0].velocity,0)
  assert.equal(r.rows[0].accel,0)
  return r
}
const delta=(left,right,key)=>Math.max(...left.rows.map((v,i)=>Math.abs(v[key]-(right?right.rows[i][key]:0))))
const max=(r,k)=>delta(r,null,k)
for(const eps of [2e-5,1e-5,5e-6]){
  const linear=checked({g:0,eps,quadrature:true})
  assert.ok(max(linear,'fieldChange')<1e-9)
  assert.ok(max(linear,'shift')<1e-10)
  assert.ok(max(linear,'accel')<1e-9)
  assert.ok(max(linear,'mixed')>.05*eps)
}
const off=checked({kappa:0,duration:.5,steps:10})
assert.equal(max(off,'fieldChange'),0)
assert.equal(max(off,'shift'),0)
assert.equal(max(off,'accel'),0)
console.log('PASS source–probe linear null, interference, zero hopping')
const near=checked({})
const far=checked({source:5})
assert.ok(Math.abs(near.distance**2-3)<1e-14&&Math.abs(far.distance**2-8)<1e-14)
assert.ok(Math.abs(near.rows.at(-1).shift+6.14243e-5)<1e-9)
assert.ok(Math.abs(far.rows.at(-1).shift-2.71115e-7)<1e-10)
assert.ok(Math.abs(near.rows.at(-1).accel+2.7654e-3)<1e-7)
assert.ok(Math.abs(far.rows.at(-1).accel+1.44971e-5)<1e-9)
const quadrature=checked({quadrature:true})
assert.ok(quadrature.rows.at(-1).accel>1e-3)
assert.ok(quadrature.rows.at(-1).shift<0)
const rotated=checked({source:3})
assert.ok(delta(near,rotated,'shift')<1e-10)
assert.ok(delta(near,rotated,'accel')<1e-9)
const small=checked({count:5})
assert.ok(Math.abs(near.rows.at(-1).shift-small.rows.at(-1).shift)>1e-6)
console.log('PASS source–probe distances, tetrahedral relabeling, boundary sensitivity')
for(const [ref,source] of [[near,1],[far,5]]){
  const smaller=checked({source,eps:5e-6})
  const half=checked({source,substeps:2})
  for(const [key,weakTol,stepTol] of [['shift',1e-9,1e-10],['accel',5e-8,1e-9]]){
    const weakError=delta(ref,smaller,key),stepError=delta(ref,half,key)
    assert.ok(weakError<weakTol&&stepError<stepTol)
    console.log('PASS source',source,key,'max change on halving probe',weakError,'and timestep',stepError)
  }
}
for(const options of [{source:0},{count:2,source:5},{eps:0},{duration:-1},{quadrature:2},{steps:0}])
  assert.throws(()=>trace(options))
assert.equal(gravity.length,4)
