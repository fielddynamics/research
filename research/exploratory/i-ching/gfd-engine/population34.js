// Cyclic projectors applied to all 134 amplitudes, including both core triples.
'use strict'
const assert=require('node:assert/strict')
const {launch}=require('./core31')
const p=[0,3,1,2]
function R(i){
  if(i>=128)return (i-128)%3===0?i+2:i-1
  return (i&64)+16*p[i>>4&3]+4*p[i>>2&3]+p[i&3]
}
const idx=Array.from({length:134},(_,i)=>i)
const v=idx.map(R),w=v.map(R)
function symmetry(e){
  assert.deepEqual(w.map(R),idx)
  assert.equal(idx.filter(i=>i===v[i]).length,2)
  const key=(i,j)=>Math.min(i,j)*134+Math.max(i,j)
  const pairs=new Set(e.pairs.map(([i,j])=>key(i,j)))
  for(const [i,j] of e.pairs)assert(pairs.has(key(v[i],v[j])))
  for(const i of idx)for(const j of idx)
    assert(Math.abs(e.weight(i,j)-e.weight(v[i],v[j]))<1e-14)
}
function powers(e){
  const {x,y}=e
  return [0,1,-1].map(m=>{
    const c=m?-.5:1,s=m*Math.sqrt(3)/2
    let power=0
    for(let i=0;i<134;i++){
      const a=v[i],b=w[i]
      const re=x[i]+c*(x[a]+x[b])+s*(y[a]-y[b])
      const im=y[i]+c*(y[a]+y[b])-s*(x[a]-x[b])
      power+=re*re+im*im
    }
    return power/9
  })
}
function start(a,b,c,g){
  const e=launch(6,1,g,'corner')
  const r=.75/(Math.sqrt(3)*Math.hypot(a,b,c))
  for(const [k,i] of [6,13,11].entries()){
    e.x[i]=r*(a+(k?-.5:1)*(b+c))
    e.y[i]=r*[0,1,-1][k]*Math.sqrt(3)/2*(b-c)
  }
  return e
}
function trial(tag,coefs,g=1,dt=.02){
  const e=start(...coefs,g),ref=e.measure()
  const expected=coefs.map(v=>v*v/Math.hypot(...coefs)**2)
  const initial=powers(e).map(p=>p/ref.norm)
  initial.forEach((x,i)=>assert(Math.abs(x-expected[i])<1e-14))
  const delta=[0,0,0]
  let drift=0,final,peakRotating=0
  for(let i=1;i<=Math.round(8/dt);i++){
    e.step(dt)
    final=powers(e).map(p=>p/ref.norm)
    drift=Math.max(drift,Math.abs(final.reduce((a,b)=>a+b,0)-1))
    for(let k=0;k<3;k++)delta[k]=Math.max(delta[k],Math.abs(final[k]-initial[k]))
    peakRotating=Math.max(peakRotating,final[1]+final[2])
  }
  assert(drift<1e-10&&Math.abs(e.measure().energy-ref.energy)<1e-9)
  return {tag,coefs,g,initial,final,delta,peakRotating,drift}
}
function run(){
  symmetry(start(1,0,0,1))
  const rows=[trial('zero',[1,0,0]),trial('plus',[0,1,0]),trial('minus',[0,0,1]),
    trial('single',[1,1,1]),trial('dual',[1,1,0]),trial('linear',[1,1,0],0),
    trial('eps3',[1,.001,0]),trial('eps6',[1,1e-6,0])]
  for(const i of [0,1,2,5])assert(Math.max(...rows[i].delta)<1e-10)
  assert(rows[0].peakRotating<1e-24)
  assert(rows[4].final[2]>.01&&rows[5].final[2]<1e-24)
  assert(rows[3].delta[2]>.01)
  for(const row of rows.slice(6)){
    const gain=row.peakRotating/row.initial[1]
    assert(gain>1.04&&gain<1.05)
  }
  const e=start(1,1,0,1),r=.75/Math.sqrt(12)
  const expected=(2*r/(1-2*r)-r/(1-r))**2*2/9
  e.step(.0001)
  const measured=powers(e)[2]/(.75**2*1e-8)
  assert(Math.abs(measured-expected)<1e-7,JSON.stringify({measured,expected}))
  const half=trial('fine',[1,1,0],1,.01)
  const error=Math.max(...half.final.map((v,i)=>Math.abs(v-rows[4].final[i])))
  assert(error<1e-9)
  return {rows,error,expected,measured}
}
module.exports={run,powers,trial,R}
if(require.main===module)console.log(JSON.stringify(run(),null,2))
