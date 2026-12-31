// Receiving chamber B peaks and changes in the sign of core-to-B transfer.
'use strict'
const assert=require('node:assert/strict')
const {launch}=require('./core31')
const w=require('./walk32'),{split}=require('./observe31')

function powerB(e){
  let b=0
  for(let i=64;i<128;i++)b+=e.x[i]**2+e.y[i]**2
  return b
}
function flux(e){
  let core=0,direct=0
  const {ptr,j,v}=e.H
  for(let b=64;b<128;b++)for(let k=ptr[b];k<ptr[b+1];k++){
    if(j[k]<64)direct+=e.current(j[k],b,v[k])
    if(j[k]>=128)core+=e.current(j[k],b,v[k])
  }
  return [direct+core,core]
}
// Bracket the positive-to-negative crossing. Integrate a copy from the
// right endpoint so that root searches never perturb the observed field.
function root(e,copy,which,dt){
  function at(t){
    copy.x.set(e.x);copy.y.set(e.y);copy.time=e.time
    copy.step(t)
    return flux(copy)[which]
  }
  let l=-dt,r=0
  for(let k=0;k<29;k++){
    const t=(l+r)/2
    if(at(t)>0)l=t
    else r=t
  }
  const t=(l+r)/2
  if(which===0){
    at(t-1e-4)
    const before=powerB(copy)
    at(t+1e-4)
    const after=powerB(copy)
    at(t)
    assert(powerB(copy)>Math.max(before,after))
  }
  return e.time+t
}
function experiment(tile,amplitude,g=1,model='corner',dt=.02){
  const e=launch(tile,1,g,model),copy=launch(tile,1,g,model)
  e.x[tile]=amplitude
  const norm=amplitude**2,ref=e.measure()
  const peaks=[[],[]],steps=Math.round(8/dt)
  let last=flux(e),square=0,signed=0,maxB=0
  for(let i=1;i<=steps;i++){
    e.step(dt)
    const v=flux(e)
    for(let k=0;k<2;k++)if(last[k]>0&&v[k]<=0&&peaks[k].length<2)
      peaks[k].push(root(e,copy,k,dt))
    last=v
    const j=w.currents(e)
    square+=Math.hypot(...split(j).cycle)**2
    if(i===Math.round(.5/dt))signed=w.signed(j)/norm
    maxB=Math.max(maxB,powerB(e)/norm)
  }
  const end=e.measure()
  assert(Math.abs(end.norm-ref.norm)<1e-9&&Math.abs(end.energy-ref.energy)<1e-9)
  assert(peaks.every(p=>p.length===2))
  const [[arrival,second],[coreTurn,coreSecond]]=peaks
  return {tile,amplitude,g,model,arrival,second,coreTurn,coreSecond,
    rmsCyclePerPower:Math.sqrt(square/steps)/norm,signedAtHalfPerPower:signed,maxB}
}
function run(){
  const rows=[]
  for(const tile of [6,1]){
    for(const amplitude of [.375,.75,1.125])rows.push(experiment(tile,amplitude))
    for(const amplitude of [.375,1.125])rows.push(experiment(tile,amplitude,0))
    rows.push(experiment(tile,.75,1,'oct'))
  }
  rows.push(experiment(7,.75))
  const fine=[6,1].map(tile=>experiment(tile,.75,1,'corner',.01))
  let maxTimeError=0
  const times=['arrival','second','coreTurn','coreSecond']
  for(const [i,base] of [0,6].entries()){
    for(const key of times){
      maxTimeError=Math.max(maxTimeError,Math.abs(rows[base+1][key]-fine[i][key]))
      assert(Math.abs(rows[base+3][key]-rows[base+4][key])<1e-9)
    }
  }
  assert(maxTimeError<1e-8)
  for(const key of times)assert(Math.abs(rows[1][key]-rows[12][key])<1e-9)
  assert(rows[1].signedAtHalfPerPower>1e-5)
  assert(Math.abs(rows[1].signedAtHalfPerPower+rows[12].signedAtHalfPerPower)<1e-10)
  // Lift preserves the original 3+1 dynamics but contains no axial bonds.
  for(const tile of [6,1])for(const amplitude of [.375,1.125])
    rows.push(experiment(tile,amplitude,1,'lift'))
  assert(rows.slice(13).every(r=>r.rmsCyclePerPower===0))
  for(const [l,h] of [[0,2],[13,14]]){
    assert(rows[l].arrival>rows[h].arrival&&rows[l].coreTurn<rows[h].coreTurn)
    assert(rows[l].second-rows[l].arrival>rows[h].second-rows[h].arrival)
  }
  assert(rows[6].arrival<rows[8].arrival&&rows[6].coreTurn<rows[8].coreTurn)
  return {dt:.02,duration:8,maxTimeError,rows}
}
module.exports={run,experiment,flux,powerB}
if(require.main===module)console.log(JSON.stringify(run(),null,2))
