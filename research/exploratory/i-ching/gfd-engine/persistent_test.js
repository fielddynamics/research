'use strict'
const p=require('./persistent'),d=require('./persistent_data'),assert=require('node:assert/strict')
const near=(a,b,t)=>assert.ok(Math.abs(a-b)<t,a+' vs '+b)
for(const v of d.trap.scan){
  const q=p.floor(v.R)
  for(const k of ['energy','lower','cap'])near(v[k],q[k],1e-10)
}
assert(p.floor(.98).lower>.5995)
assert.throws(()=>p.floor(1))
assert.throws(()=>p.circulation(44))
assert.throws(()=>p.localized(4))
for(const v of d.vortex.rows){
  for(const sign of [-1,1]){
    const r=p.read(p.circulation(v.mu,sign))
    near(r.current,sign*v.current,1e-10)
    assert.equal(r.winding,-5*sign)
    assert(r.currents.every(j=>j*sign<0))
  }
  const rows=p.replay(v.mu)
  assert(rows.every(q=>q.winding===-5&&q.error<1e-7))
}
const rows=p.bare()
for(const [i,r] of rows.entries()){
  near(r.share,d.trap.rows[i].share,1e-9)
  near(r.outer,d.trap.rows[i].outer,1e-9)
}
assert(rows.every(q=>q.share>.99))
const z=p.localized(48)
const x=z.e.x.slice()
z.e.step(.25)
for(let i=0;i<x.length;i++){
  near(z.e.x[i],x[i]*Math.cos(12),1e-8)
  near(z.e.y[i],-x[i]*Math.sin(12),1e-8)
}
assert(d.cycles[7].a>0 && d.cycles[7].b<0)
assert(d.energy.vortex[0].pole/d.energy.vortex[1].pole<.251)
console.log('PASS six releases, conjugate currents, certificate, 41 Python samples, stationary orbit, cycles and energy')
