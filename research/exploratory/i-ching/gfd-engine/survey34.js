// All projective position orbits. One representative per triple, all three pure launches.
'use strict'
const assert=require('node:assert/strict'),s=require('./sectors34'),w=require('./walk32')
const {rings}=require('./spatial33')
const {launch}=require('./core31')
function survey(){
  const rows=[]
  for(const orbit of s.triples.slice(1)){
    const a=orbit.map(i=>w.atlas.find(t=>t.tile===i))
    assert(a.every((r,i)=>r.a===a[(i+2)%3].b&&r.sign===a[0].sign))
    for(const [index,mode] of ['zero','plus','minus'].entries()){
      const e=s.start({mode,tile:orbit[0]}),{norm,energy}=e.reference
      let hits=0,wrong=0,mean=0,leak=0
      for(let n=0;n<400;n++){
        e.step(.02)
        const j=e.current(128,129)
        if(rings(e,0))hits++
        if(index===1?j>1e-8:index===2?j< -1e-8:Math.abs(j)>1e-8)wrong++
        mean+=require('./lapse33').read(e).sensitive/400
        const p=s.powers(e)
        leak=Math.max(leak,...p.filter((_,i)=>i!==index))
      }
      assert(wrong===0&&leak<1e-22)
      assert(Math.abs(e.measure().energy-energy)<1e-9)
      if(!index)assert(!hits)
      rows.push({orbit:orbit.join('-'),sign:a[0].sign,mode,norm,energy,hits,mean,leak})
    }
  }
  assert.equal(rows.filter(a=>a.sign).length,24)
  return rows
}
// Single-link intervention. A nonzero port breaks the chosen R symmetry.
function portTest(port){
  const e=launch(6,2,1,'corner',port)
  for(const i of [6,13,11])e.x[i]=.75/Math.sqrt(3)
  const ref=e.measure()
  let peak=0,hits=0,receiverHits=0
  for(let n=1;n<=400;n++){
    e.step(.02)
    const [,p,m]=s.powers(e)
    peak=Math.max(peak,(p+m)/ref.norm)
    if(rings(e,0))hits++
    if(rings(e,1))receiverHits++
  }
  assert(Math.abs(e.measure().energy-ref.energy)<1e-9)
  return {port,peak,hits,receiverHits}
}
function cluster(count,g,dt=.02){
  const e=s.start({mode:'zero',count,g}),glob=s.globalOrbits(e)
  const hits=Array(count).fill(0),strict=hits.slice(),local=hits.slice()
  let leak=0,drift=0
  for(let k=0;k<Math.round(8/dt);k++){
    e.step(dt)
    const [z,p,m]=s.powers(e,glob)
    leak=Math.max(leak,(p+m)/.5625)
    drift=Math.max(drift,Math.abs(z+p+m-.5625))
    for(let i=0;i<count;i++){
      const n=rings(e,i)
      assert.equal(n,s.loopCount(e,i))
      if(n)hits[i]++
      if(rings(e,i,1e-6))strict[i]++
      const [,p,m]=s.powers(e,s.cell,134*i)
      local[i]=Math.max(local[i],(p+m)/.5625)
    }
  }
  assert(leak<1e-22&&drift<1e-9)
  assert(hits[0]===0&&hits[1]===0&&hits[2]>0&&hits[2]===hits[3]&&hits[2]===hits[4])
  return {count,g,dt,hits,strict,local,leak,drift}
}
function run(){
  const ports=[0,1,2,3].map(portTest)
  assert(ports[0].peak<1e-22&&ports.slice(1).every(r=>r.peak>1e-6))
  const rows=survey()
  const clusters=[cluster(5,1),cluster(5,0),cluster(17,1),cluster(17,0),cluster(5,1,.01)]
  assert(Math.abs(clusters[0].hits[2]*2-clusters[4].hits[2])<24)
  return {ports,rows,clusters}
}
if(require.main===module)console.log(JSON.stringify(run(),null,2))
module.exports={run}
