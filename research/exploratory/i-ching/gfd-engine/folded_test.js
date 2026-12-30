'use strict'
const assert=require('node:assert/strict')
const {Engine,foldedLift,D}=require('./engine')
const {norm,project}=require('./memory')
const {foldedPowers}=require('./folded')
const {run}=require('./experiments')
const near=(a,b,tol=1e-11)=>assert(Math.abs(a-b)<tol,a+' vs '+b)
for(const omega of [0,.5,1]){
  const e=new Engine({seed:'axis',omega})
  const a=foldedLift([.4,.2,-.7,.3]),b=foldedLift([.1,-.3,.2,.1])
  e.x.set(a);e.y.set(b)
  const mean=foldedLift([1,1,1,1])
  for(let k=0;k<=32;k++){
    const t=k*Math.PI/16
    if(k)e.step(Math.PI/16)
    const high=(5+2*omega)*t,low=(1+2*omega)*t
    for(let i=0;i<132;i++){
      const v=.05*mean[i],w=.025*mean[i]
      near(e.x[i],v*Math.cos(low)+w*Math.sin(low)+(a[i]-v)*Math.cos(high)+(b[i]-w)*Math.sin(high))
      near(e.y[i],w*Math.cos(low)-v*Math.sin(low)+(b[i]-w)*Math.cos(high)-(a[i]-v)*Math.sin(high))
    }
    near(norm(project(e)),0,1e-24)
  }
}
for(const seed of ['axis','helix']){
  const e=new Engine({seed})
  near(norm(e),1)
  for(let k=0;k<=64;k++){
    if(k)e.step(Math.PI/64)
    const p=foldedPowers(e),q=Math.sin(2*e.time)**2/4
    for(const i of D){
      near(p[i],seed==='axis'?(i?q:1-3*q):(i?1/3:0))
      for(const side of [0,1])near(e.ring(0,side,i),seed==='axis'?0:(i?-1/3:1)*Math.sqrt(3)/8)
    }
  }
  const copy=Engine.from(e.snapshot())
  assert.deepEqual(e.snapshot(),copy.snapshot())
}
const cases=D.concat(4,5).map(i=>run('folded',i))
near(cases[0].series[0].values[32],.25)
near(cases[1].series[2].values[33],-Math.sqrt(3)/8)
assert(cases[2].series.slice(0,2).every(s=>Math.max(...s.values)>1e-3))
assert(Math.max(...cases[2].series[2].values)<1e-24)
near(cases[3].series[0].values.at(-1),.253958719,1e-8)
assert(Math.max(...cases[3].series[0].values)<3/11)
near(cases[4].series[1].values[20],.000153719,1e-8)
near(cases[5].series[0].values.at(-1),.999496420,1e-8)
console.log('PASS hidden cube for generic complex state at three depth-term settings, powers, loop signs, reload and six live trials')
