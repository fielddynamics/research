'use strict'
const assert=require('node:assert/strict'),p=require('./records19'),d=require('./records19_data')
const paths=Array.from({length:8},(_,word)=>p.samples(word,120))
let worst=0,n=0
for(const [key,rows] of Object.entries(d.distances)){
  for(let i=0;i<rows.length;i++)for(let j=0;j<d.pairs.length;j++){
    const [a,b]=d.pairs[j],x=p.distance(paths[a][i][key],paths[b][i][key])
    worst=Math.max(worst,Math.abs(x-rows[i][j]))
    n++
  }
}
console.log('Distance comparisons',n,'max error',worst)
assert(worst<1e-7)
assert.throws(()=>p.seed(8))
assert.equal(p.first(p.curve('joint')),.275)
assert.equal(p.first(p.curve('near')),null)
assert.equal(p.first(p.curve('nearChild')),1.5750000000000002)
assert.equal(p.first(p.curve('parents')),.1)
assert.equal(p.first(p.curve('joint',3,0,true)),d.t[12])
for(const b of [1,2,3]){
  const counts=Array(8).fill(0)
  for(let context=0;context<8;context+=1<<b){
    for(let w=0;w<1<<b;w++)counts[w^context]++
  }
  assert(counts.every(x=>x===1))
}
// Nonlinear centered differences of the field before projection. No
// tangent matrix enters the JS computation. Use three times for curvature.
function verifyClock(word,j){
  const q=d.clocks.rows[word].obs[j],h=.0001,eps=1e-5
  const power=[0,0,0]
  for(let axis=0;axis<2;axis++){
    const traces=[-1,1].map(sign=>{
      const e=p.seed(word),v=e.local.nodes.slice(0,64).map(q=>q.chi/Math.sqrt(24))
      if(q.flip>=0)for(const tile of e.pairs[q.flip])v[tile]*=-1
      const z=axis?e.y:e.x,offset=132*q.site
      v.forEach((a,k)=>z[k+offset+64]+=sign*eps*a)
      e.step(q.t-h)
      return power.map((_,k)=>{
        if(k)e.step(h)
        return [e.x,e.y].map(x=>v.reduce((sum,a,i)=>sum+a*x[i+offset],0))
      })
    })
    power.forEach((_,k)=>{
      for(let a=0;a<2;a++)power[k]+=.5*((traces[1][k][a]-traces[0][k][a])/(2*eps))**2
    })
  }
  assert(power[1]>power[0]&&power[1]>power[2])
  const offset=h*.5*(power[0]-power[2])/(power[0]+power[2]-2*power[1])
  console.log('Peak',word,j,'time error',offset,'power error',power[1]-q.power)
  assert(Math.abs(offset)<5e-7&&Math.abs(power[1]-q.power)<1e-6)
}
for(const word of [0,3])for(const j of [0,1,2,3,4])verifyClock(word,j)
console.log('PASS native trajectories, pooled decoder and independent nonlinear probes')
