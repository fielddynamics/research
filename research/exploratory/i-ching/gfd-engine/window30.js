// Validation over 80 model time units, matching grids with different step sizes.
'use strict'
const assert=require('node:assert/strict'),o=require('./observe30')
for(const seed of ['base','off']){
  const original=o.launch(seed),fine=o.launch(seed)
  let delta=0,mismatch=0,drift=0,energy=0,maxLoop=0,maxSpin=0
  const counts=[0,0,0,0],fineCounts=counts.slice()
  for(let k=0;k<=8000;k++){
    const a=o.read(original),b=o.read(fine)
    const i=Math.floor(k/2000)
    assert.equal(a.positive,a.negative)
    if(k<8000){
      counts[i]+=Number(a.positive+a.negative>0)
      fineCounts[i]+=Number(b.positive+b.negative>0)
    }
    if(a.positive!==b.positive||a.negative!==b.negative)mismatch++
    delta=Math.max(delta,...original.x.map((x,j)=>Math.hypot(x-fine.x[j],original.y[j]-fine.y[j])))
    drift=Math.max(drift,Math.abs(a.power-6))
    energy=Math.max(energy,Math.abs(a.energy-original.reference.energy))
    maxLoop=Math.max(maxLoop,Math.abs(a.loopA),Math.abs(a.loopB))
    maxSpin=Math.max(maxSpin,a.originSpin)
    if(k<8000){original.step(.01);fine.step(.005);fine.step(.005)}
  }
  console.log(JSON.stringify({seed,counts,fineCounts,mismatch,delta,drift,energy,maxLoop,maxSpin}))
  assert.equal(mismatch,0)
  assert(delta<1e-6)
  assert(drift<1e-9&&energy<1e-6&&maxLoop<1e-9)
}
