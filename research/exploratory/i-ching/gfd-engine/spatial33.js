// One bond is a unit of distance. The rates are candidate probes, never solver inputs.
'use strict'
const assert=require('node:assert/strict')
const {launch,restore}=require('./core31')
const lapse=require('./lapse33')

// Independently unwrap phases on all sign choices of three orthogonal axes.
// Count a winding only if each bond carries at least the indicated current.
function rings(e,cell,threshold=1e-8){
  let n=0
  const b=cell*e.stride+128
  for(let m=0;m<8;m++){
    const f=[0,1,2].map(i=>b+i+3*((m>>i)&1))
    const angle=f.map(i=>Math.atan2(e.y[i],e.x[i]))
    let angleSum=0,low=Infinity
    for(let i=0;i<3;i++){
      const j=(i+1)%3
      const d=angle[j]-angle[i]
      angleSum+=d-2*Math.PI*Math.round(d/(2*Math.PI))
      low=Math.min(low,Math.abs(e.current(f[i],f[j])))
    }
    if(low>threshold&&Math.abs(angleSum)>Math.PI)n++
  }
  return n
}
function experiment(count,g=1,model='corner',tile=6,kappa=1,dt=.02){
  let e=launch(tile,count,g,model)
  if(kappa!==1)e=restore({...e.snapshot(),config:{...e.config,kappa}})
  const init=e.measure(),samples=[],steps=Math.round(2/dt),from=steps/2
  assert.equal(e.pairs.length,count*24)
  assert.deepEqual(e.cells.bonds.slice(0,4),[0,1,2,3].map(i=>[0,i+1,i]))
  let meanInward=0,minInward=Infinity,maxSpread=0,hits=0,neighborHits=0,drift=0,initial
  for(let k=0;k<=steps;k++){
    if(k)e.step(dt)
    const probes=e.cells.sites.map((_,i)=>lapse.read(e,i))
    assert(probes.every(p=>p.reference===1&&p.sensitive>0))
    const rates=probes.map(p=>p.sensitive)
    const inward=rates.slice(1,5).map(r=>Math.log(r/rates[0]))
    const loops=e.cells.sites.map((_,i)=>rings(e,i))
    if(k===0)initial=inward[0]
    if(k>=from)meanInward+=dt*inward[0]*((k===from||k===steps) ? .5 : 1)
    if(loops[0])hits++
    if(loops.slice(1,5).some(n=>n))neighborHits++
    minInward=Math.min(minInward,...inward)
    maxSpread=Math.max(maxSpread,Math.max(...inward)-Math.min(...inward))
    if(k&&k%(steps/4)===0){
      samples.push({t:k*dt,inward,loops,rates})
      const m=e.measure()
      drift=Math.max(drift,Math.abs(m.norm-init.norm),Math.abs(m.energy-init.energy))
    }
  }
  assert(drift<1e-9)
  return {count,g,model,tile,kappa,dt,initial,samples,meanInward,minInward,maxSpread,hits,neighborHits,drift}
}
function audit(){
  const e=launch(6,1,1,'corner')
  let hits=0
  for(let i=1;i<=400;i++){
    e.step(.02)
    if(rings(e,0))hits++
  }
  assert.equal(hits,356)
  return hits
}
function run(){
  const base=experiment(5),large=experiment(17),fine=experiment(5,1,'corner',6,1,.01)
  const linear=experiment(5,0),lift=experiment(5,1,'lift'),cut=experiment(5,1,'corner',6,0)
  const reflected=experiment(5,1,'corner',7)
  const error=Math.max(...base.samples.flatMap((s,i)=>s.rates.map((r,j)=>Math.abs(r-fine.samples[i].rates[j]))))
  assert(error<1e-9)
  assert(base.initial>.8&&base.hits>0&&base.minInward>0&&large.minInward>0)
  for(const s of large.samples){
    assert(Math.max(...s.rates.slice(1,5))<Math.min(...s.rates.slice(5)))
    assert(Math.max(...s.rates.slice(5))<1)
  }
  assert(base.maxSpread>1e-4&&large.maxSpread>1e-4)
  assert(linear.hits>0&&linear.samples.every(s=>s.rates.every(r=>r===1)))
  assert(lift.hits===0&&lift.minInward>0)
  assert(cut.minInward>0&&cut.samples.every(s=>s.rates.slice(1).every(r=>r===1)))
  assert.equal(reflected.hits,base.hits)
  return {rows:[base,large,linear,lift,cut,reflected],error,isolatedHits:audit()}
}
module.exports={run,experiment,rings}
if(require.main===module)console.log(JSON.stringify(run()))
