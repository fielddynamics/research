'use strict'
const assert=require('node:assert/strict')
const {Engine}=require('./engine'),s=require('./selection'),a=require('./action')
const close=(u,v,tol=1e-9)=>assert.ok(Math.abs(u-v)<tol,u+' differs from '+v)
const rows=require('./circulation').pascal()
for(const [seed,t,w,c,j] of [['whirl',0,1,12,.13028519208],['reverseWhirl',1,-1,0,-.13028519208],
  ['tile102',7.6,3,12,.22156777502],['tile230',2.9,2,8,.23498783249],['transfer',.2,null,0,0]]){
  const e=new Engine({seed})
  if(seed.startsWith('tile')){
    const ref=rows.find(r=>r.word===seed.slice(4))
    assert.equal(ref.weight,105)
    assert.equal(e.x[64+ref.tile],1);close(e.measure().signed,1/24)
    assert.ok(!e.y.some(Boolean))
  }
  e.step(t)
  const m=s.readLoop(e)
  assert.equal(m.winding,w);assert.equal(m.positive,c)
  close(m.current,j);close(m.current,e.ring(0,1,0))
  const clone=Engine.from(e.snapshot())
  close(s.readLoop(clone).current,m.current)
  if(seed.toLowerCase().includes('whirl')){
    close(m.node,0);close(e.measure().signed,0);close(a.inspect(e).speed,0)
    e.step(40);close(s.readLoop(e).current,j)
  }
  console.log(seed,t,w,c,m.current)
}
for(const q of s.sweep()){
  close(8*q.ac,q.swing**2);close(q.ac,q.three)
  close(q.energy,1+4*q.p);close(q.conserved,0)
}
// The equality between time variance and range is not imposed by the meter.
for(const g of [0,1,2]){
  const trip=a.trip(g,512),r=trip.trace.slice(0,-1)
  const score=8*r.reduce((n,q)=>n+(q.a-.5)**2,0)/r.length
  close(trip.transfer,1)
  close(score,[1,.9984623124,.9937307675][g],2e-8)
  console.log('contact',g,'full transfer, eight times variance',score)
}
const data=s.sweep(101).slice(1,-1)
close(data.reduce((x,y)=>x.efficiency>y.efficiency?x:y).p,.5)
for(const sign of [1,-1])for(const g of [.5,1,2])for(const m of [.05,.3,.6,.65,.75]){
  const r=s.response(m,g,sign)
  close(r.drained,m);close(r.bound,m,2e-6)
  close(r.omega2,16+4*sign*g*m/(1-m)**2,5e-5)
}
for(let port=0;port<4;port++){
  const r=s.receiver('resolved',port)
  close(r[9].p,.6348625945);close(r[9].best,.0516303,2e-7)
  assert.ok(r.every(q=>q.p>=0&&q.p<=1&&q.best>=q.balanced-1e-12))
  assert.ok(s.receiver('uniform',port).every(q=>q.best<1e-20&&q.p===null))
}
const p=require('./gravity_pole').measure()
close(p.rows[0].amplitude,.19508204,1e-7)
for(const row of p.rows.slice(2)){
  close(row.amplitude,0);assert.ok(row.density>0)
}
const run=s.trial()
close(run.series[0].at(-1),-.00829620663,1e-8)
close(run.series[1].at(-1),.00314175519,1e-8)
console.log('PASS vortex, signed variance, contact, receiver, matched drives, two probe phases')
