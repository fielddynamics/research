'use strict'
const c=require('./collective'),assert=require('node:assert/strict')
const near=(x,y,t=1e-10)=>assert(Math.abs(x-y)<t,x+' vs '+y)
for(const Q of [1,6,12]){
  const st=c.state(Q)
  near(st.res,0,1e-11); near(c.clock(st),0,1e-9)
  for(const kind of ['pascal','power']){
    const lim=c.limits(st,kind)
    for(const axis of [[1,2,3],[1,0,0],[1,1,1]]){
      const far=c.response(st,.005,axis,kind)
      near(far.scaledPhase,lim.phaseResidue,2e-4)
      const atDouble=c.response(st,.01,axis,kind)
      near((4*far.density-atDouble.density)/3,lim.static,2e-6)
      assert(far.scaledDensity<.002&&far.err<1e-8)
    }
  }
}
const s=c.state(6)
near(c.limits(s).speed,.100252203783)
near(c.limits(s,'pascal').phaseResidue,11.605852407,1e-8)
near(c.critical(),1.0605863491988963)
for(const a of [.1,.25,.4])near(c.clock(c.signed(a)),0,1e-10)
const q=c.signed()
near(q.mu,.9473073803517);near(q.b,.21491991079);near(q.lab,-9.52022570694)
const phi=[0,Math.PI/2,Math.PI,Math.atan2(-4,3)]
const r=c.channels(phi)
near(r.leading.real,1/2250);near(r.data.at(-1).scalar,2.6348214007e-5,1e-13)
near(c.channels(phi,{count:17}).data.at(-1).scalar,3.1031633e-5,1e-12)
near(c.channels(phi,{g:0}).data.at(-1).scalar,0)
const max=Math.sqrt(15)/5625
near(c.alternant(c.optimum()).size,max,1e-15)
for(const a of [[0,1,2,2],[0,1,Math.PI,1+Math.PI],c.optimum(),phi]){
  const u=c.channels(a)
  near(u.energy,r.energy);near(u.power,6)
  if(u.leading.size<1e-14)near(u.data.at(-1).scalar,0,1e-13)
  for(const g of [.1,.5,1,2]){
    const val=c.alternant(a,g)
    near(val.size,u.leading.size*g*(2+g)/3,1e-15)
  }
}
const masks=Array.from({length:64},(_,i)=>c.mask(i))
assert.deepEqual(masks.filter(q=>q.scalar>1e-11).map(q=>q.m),[29,30,43,46,51,53])
for(const q of masks){
  near(q.power,6)
  near(Math.abs(q.leading),q.word.split('').sort().join('')==='123'?8:0)
  near(q.scalar,q.leading?.594068001252:0,1e-10)
}
console.log('PASS stationary carrier, sound speed, static responses, 64 phase masks and 24-term determinant')
