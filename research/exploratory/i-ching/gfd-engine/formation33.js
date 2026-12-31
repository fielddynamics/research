// Wavefunction phase on the eight triangular faces of the six-site core.
'use strict'
const assert=require('node:assert/strict')
const {launch}=require('./core31')
const {currents,signed,atlas}=require('./walk32')
const {split}=require('./observe31')
const faces=Array.from({length:8},(_,m)=>{
  const f=[0,1,2].map(i=>128+i+3*((m>>i)&1))
  if(f.filter(i=>i>=131).length%2)f.reverse()
  return f
})
function cut(e,mask){
  const {ptr,v,j}=e.H
  for(let i=0;i<e.length;i++)for(let k=ptr[i];k<ptr[i+1];k++){
    const a=Math.min(i,j[k])
    if(a<128&&Math.max(i,j[k])>=128&&!(mask&(1<<e.local.nodes[a].f)))v[k]=0
  }
  for(const [i,j] of e.local.edges)assert.equal(e.weight(i,j),e.weight(j,i))
}
// Signed bottleneck. A nonzero value requires three consistent current directions.
function winding(e,f){
  let phase=0,low=Infinity,high=-Infinity
  for(let k=0;k<3;k++){
    const i=f[k],j=f[(k+1)%3],J=e.current(i,j)
    low=Math.min(low,J);high=Math.max(high,J)
    phase+=Math.atan2(J,e.x[i]*e.x[j]+e.y[i]*e.y[j])
  }
  const strength=low>0?low:high<0?high:0
  if(Math.abs(strength)>1e-10)assert(Math.abs(phase-2*Math.PI*Math.sign(strength))<1e-9)
  return strength
}
function trial(tile,model,mask,steps=400,dt=.02){
  const e=launch(tile,1,1,model)
  cut(e,mask)
  const ref=e.measure(),chi=atlas.find(a=>a.tile===tile).sign
  assert.equal(ref.power[2],0);assert.equal(e.x[tile],.75)
  const out={tile,chi,model,mask,cycleRMS:0,Lrms:0,meanL:0,first:null,hits:0,lateHits:0,
    peakThrough:0,peakFrame:null,longest:0,strict:0,drift:0}
  const span=faces.map(()=>0)
  for(let n=1;n<=steps;n++){
    e.step(dt)
    const m=e.measure(),J=currents(e),L=signed(J),C=Math.hypot(...split(J).cycle)
    out.drift=Math.max(out.drift,Math.abs(m.norm-ref.norm),Math.abs(m.energy-ref.energy))
    out.cycleRMS+=C*C/steps;out.Lrms+=L*L/steps;out.meanL+=L/steps
    const F=faces.map(f=>winding(e,f)),best=Math.max(...F.map(Math.abs))
    if(best>1e-8){
      if(!out.first)out.first=n*dt
      out.hits++
      if(n>steps/2)out.lateHits++
      if(best>out.peakThrough){
        out.peakThrough=best
        out.peakFrame={t:n*dt,faces:F.map(x=>Math.abs(x)>1e-8?Math.sign(x):0),L,C}
      }
    }
    if(best>1e-6)out.strict++
    F.forEach((v,i)=>{
      const s=Math.abs(v)>1e-8?Math.sign(v):0
      span[i]=s && s*span[i]>0?span[i]+s:s
      out.longest=Math.max(out.longest,Math.abs(span[i]))
    })
  }
  out.cycleRMS=Math.sqrt(out.cycleRMS);out.Lrms=Math.sqrt(out.Lrms)
  out.endCore=e.measure().power[2]
  assert(out.drift<1e-9)
  return out
}
function run(){
  const rows=[]
  for(const model of ['oct','corner'])for(const tile of [1,6])for(const mask of [15,1,14])rows.push(trial(tile,model,mask))
  for(const tile of [0,9])rows.push(trial(tile,'corner',15))
  const pick=(tile,mask,model='corner')=>rows.find(r=>r.tile===tile&&r.mask===mask&&r.model===model)
  for(const tile of [1,6]){
    assert.equal(pick(tile,1,'oct').hits,0)
    for(const mask of [15,1,14]){
      const r=pick(tile,mask)
      assert(r.lateHits>0&&r.strict>0&&r.longest<200)
      if(tile===1)assert(r.Lrms<1e-12)
    }
  }
  const p=pick(6,15),q=pick(9,15)
  assert(p.chi===-1&&q.chi===1&&p.hits===q.hits&&p.hits>0)
  assert(p.meanL>1e-4&&Math.abs(p.meanL+q.meanL)<1e-12)
  assert(pick(0,15).hits===0&&pick(0,15).endCore>.01)
  const refined=[15,1].map(mask=>{
    const r=trial(6,'corner',mask,800,.01)
    const base=pick(6,mask)
    assert(Math.abs(r.hits/800-base.hits/400)<.03)
    return {mask,hits:r.hits,strict:r.strict,longest:r.longest,drift:r.drift}
  })
  return {dt:.02,steps:400,rows,refined}
}
module.exports={run,trial,winding,faces}
if(require.main===module)console.log(JSON.stringify(run()))
