'use strict'
const assert=require('node:assert/strict'),d=require('./hold20_data'),p=require('./hold20')
let checks=0,worst={}
const near=(tag,a,b,limit=1e-7)=>{
  const error=Math.abs(a-b)
  assert.ok(error<limit,tag+' '+a+' vs '+b)
  worst[tag]=Math.max(worst[tag]||0,error)
  checks++
}
assert.throws(()=>p.release(4))
assert.throws(()=>p.launch(1,1))
for(const k of ['pair3','pair4']){
  const a=d[k]
  assert(a.long.bound>.02&&a.long.floor>.05)
  assert(a.long.frozen.some(x=>x<0))
  a.long.mirror.forEach(q=>{
    assert(q[0]<1e-8&&q[3]<1e-8&&q[1]>.05&&q[2]>.05)
  })
  assert(a.held.childUnknown>.1&&a.held.parentUnknown>.01)
  assert(a.held.faceUnknown<.01)
}
assert(d.single4.held.child[59]>.01&&d.single4.held.child[60]<.01)
assert(d.single4.empty.child[32]<.01&&d.single4.empty.child[33]>.01)
assert(d.pulse4.rows.every(q=>q.ppm[1]<0&&q.ppm[2]>0))
assert(d.phases[0].values[0]<1e-8&&d.phases[2].values[0]>.05)
for(let w=0;w<4;w++){
  const e=p.release(w)
  near('initial power',e.measure().norm,d.pair4.capture.storedPower[w])
  near('initial energy',e.measure().energy,d.pair4.capture.storedEnergy[w])
  near('reflection',p.mirror(e),d.pair4.capture.mirror.at(-1)[w])
  for(const q of d.repeat.native.slice(1)){
    e.step(2)
    p.eraseOutside(e)
    near('reset power',e.measure().norm,q.power[w])
    near('reset energy',e.measure().energy,q.energy[w])
  }
}
console.log('PASS repeated release',worst)
function checkPulse(j,large=false){
  // Both signs in both quadratures. Use the recentered or the original graph.
  const obs=(large?d.pulse4:d.pulse2).rows[1].obs[j],eps=1e-5,h=.0001
  const powers=[0,0,0]
  for(const quad of [0,1]){
    const trace=[-1,1].map(sign=>{
      const e=large?p.launch(1):p.release(1)
      if(large){
        for(const [axis,x] of [e.x,e.y].entries()){
          x.fill(0)
          for(let k=0;k<132;k++)x[21*132+k]=d.state[1][axis][k<128?(k^64):k]*(k>128?-1:1)
        }
      }
      const v=e.local.nodes.slice(0,64).map(q=>q.chi/Math.sqrt(24))
      if(obs.flip>=0)for(const i of e.pairs[obs.flip])v[i]*=-1
      const z=quad?e.y:e.x
      v.forEach((a,i)=>z[132*obs.site+64+i]+=sign*eps*a)
      e.step(obs.t-h)
      return powers.map((_,k)=>{
        if(k)e.step(h)
        return [e.x,e.y].map(x=>v.reduce((s,a,i)=>s+a*x[132*obs.site+i],0))
      })
    })
    powers.forEach((_,k)=>{
      for(let i=0;i<2;i++)powers[k]+=.5*((trace[1][k][i]-trace[0][k][i])/(2*eps))**2
    })
  }
  assert(powers[1]>powers[0]&&powers[1]>powers[2])
  const dt=h*.5*(powers[0]-powers[2])/(powers[0]+powers[2]-2*powers[1])
  near('pulse time',dt,0,5e-7)
  near('pulse height',powers[1],obs.power,1e-6)
}
for(let j=0;j<3;j++)checkPulse(j)
console.log('PASS probe controls',worst)
if(process.argv.includes('--full')){
  const w=1,e=p.launch(w)
  const ix=21*132
  assert.equal(e.length,83*132)
  near('initial two-source energy',e.reference.energy,19.94028265)
  for(let i=0;i<8;i++){
    e.step(1)
    near('write',p.mirror(e,21),d.pair4.capture.mirror[20*(i+1)][w])
  }
  for(let a=0;a<2;a++){
    const x=a?e.y:e.x
    for(let j=0;j<132;j++){
      const src=j<128?(j^64):j
      near('captured tile',x[ix+src]*(j>128?-1:1),d.state[w][a][j])
    }
    x.fill(0,0,ix);x.fill(0,ix+132)
  }
  e.reference=e.measure()
  for(let i=0;i<8;i++){
    e.step(1)
    near('retained',p.mirror(e,21),d.pair4.held.mirror[20*(i+1)][w])
  }
  console.log('PASS direct 83-cell capture and release')
  for(let j=0;j<3;j++)checkPulse(j,true)
  console.log('PASS original exterior probes')
}
console.log(worst)
console.log('PASS',checks,'Study 20 comparisons')
