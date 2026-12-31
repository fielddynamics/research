// C3-related resolved paths through the three off-axis cores.
'use strict'
const assert=require('node:assert/strict')
const s=require('./sectors34')
const {core}=require('./engine'),{bonds}=require('./observe31')
const cross=([a,b,c],[x,y,z])=>[b*z-c*y,c*x-a*z,a*y-b*x]
const cell=i=>Math.floor(i/134)
const axial=a=>(a[0]+a[1]+a[2])/Math.sqrt(3)
function moment(e,n){
  const m=[0,0,0],b=134*n+128
  for(const [i,j] of bonds){
    const v=cross(core[i],core[j]),w=e.current(b+i,b+j)/2
    for(let k=0;k<3;k++)m[k]+=w*v[k]
  }
  return m
}
const {arcs,witness,rotations}=require('./triad35')
function audit(e,loop){
  const crossings=[],weights=[]
  let phase=0
  for(let k=0;k<loop.length;k++){
    const a=loop[k],b=loop[(k+1)%loop.length]
    if(cell(a)!==cell(b))crossings.push([cell(a),cell(b)])
    const J=e.current(a,b)
    weights.push(J)
    assert(Math.abs(J+2*e.weight(a,b)*(e.x[a]*e.y[b]-e.y[a]*e.x[b]))<1e-15)
    phase+=Math.atan2(e.x[a]*e.y[b]-e.x[b]*e.y[a],e.x[a]*e.x[b]+e.y[a]*e.y[b])
  }
  assert.equal(crossings.length,6)
  assert.equal(new Set(loop.map(cell)).size,4)
  assert(Math.abs(phase/2/Math.PI-Math.round(phase/2/Math.PI))<1e-10)
  // A constant flow equal to the minimum can be subtracted around this loop.
  return {loop,crossings,min:Math.min(...weights),phaseTurns:Math.round(phase/2/Math.PI)}
}
function trial(g=1,model='corner',dt=.02){
  const e=s.start({mode:'zero',count:5,g,model}),rots=rotations(e)
  let hits=0,closed=0,m2=0,mean=0,positive=0,negative=0,peak=null,error=0
  const steps=Math.round(8/dt)
  let both=0,strict=0,fluxError=0
  const orientations=[0,0]
  const linkFlux=links=>links.reduce((s,[i,j,w])=>s+e.current(i,j,w),0)
  assert(e.interfaces.every(v=>v.length===49))
  for(let i=1;i<=steps;i++){
    e.step(dt)
    const ms=[2,3,4].map(n=>moment(e,n)),M=ms.reduce((v,m)=>m.map((x,k)=>x+v[k]),[0,0,0])
    const v=axial(M)
    error=Math.max(error,...M.map(x=>Math.abs(x-v/Math.sqrt(3))))
    m2+=v*v/steps;mean+=v/steps
    if(v>1e-10)positive++
    if(v< -1e-10)negative++
    const f=e.interfaces.slice(1).map(linkFlux)
    fluxError=Math.max(fluxError,Math.max(...f)-Math.min(...f))
    if(!s.loopCount(e,2))continue
    hits++
    const list=arcs(e,1e-8),found=rots.map(r=>witness(list,[r]))
    found.forEach((p,i)=>{if(p)orientations[i]++})
    if(found.every(Boolean))both++
    if(witness(arcs(e,1e-6),rots))strict++
    const p=found[0]||found[1]
    if(p){
      closed++
      const a=audit(e,p)
      assert(a.min>1e-8)
      if(!peak||peak.min<a.min)peak={t:i*dt,moment:v,...a}
    }
  }
  assert(error<1e-12&&fluxError<1e-12)
  return {g,model,dt,hits,closed,both,strict,orientations,fluxError,rms:Math.sqrt(m2),mean,positive,negative,error,peak}
}
function run(){
  const rows=[trial(),trial(0),trial(1,'lift'),trial(1,'corner',.01)]
  const [r,l,z,h]=rows
  assert(r.hits===229&&l.hits===222&&h.hits===456)
  for(const a of [r,l,h]){
    assert(a.both>.85*a.hits&&a.strict>.75*a.hits)
    assert(a.rms>1e-4&&a.positive>100&&a.negative>100)
  }
  assert(z.hits===0&&z.rms===0)
  assert(Math.abs(h.rms-r.rms)<1e-7)
  return rows
}
module.exports={run,moment,trial}
if(require.main===module)console.log(JSON.stringify(run()))
