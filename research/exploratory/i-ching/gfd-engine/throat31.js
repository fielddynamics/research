// Symmetric interventions on the core links of an isolated resolved cell.
'use strict'
const assert=require('node:assert/strict')
const {launch}=require('./core31')
const {read}=require('./observe31')
const all=15
function cut(e,mask){
  const {ptr,j,v}=e.H
  let count=0
  for(let i=0;i<e.length;i++)for(let k=ptr[i];k<ptr[i+1];k++){
    const t=Math.min(i,j[k])
    if(t<128&&Math.max(i,j[k])>=128&&!(mask&(1<<e.local.nodes[t].f))){
      v[k]=0
      count++
    }
  }
  assert.equal(count,96*[0,1,2,3].filter(i=>!(mask&(1<<i))).length)
  for(const [a,b] of e.local.edges)assert.equal(e.weight(a,b),e.weight(b,a))
}
// Exact decomposition in even and odd pair variables, independent of the graph solver.
function squares(e){
  const [a,b]=[e.x,e.y].map(arr=>[0,1,2,3,4,5].map(k=>{
    const i=128+k%3
    return (arr[i]+(k<3?1:-1)*arr[i+3])/2
  }))
  const im=(i,j)=>a[i]*b[j]-b[i]*a[j]
  let rings=0,mixed=0,triangle=0
  for(let i=0;i<3;i++){
    const j=(i+1)%3,k=(i+2)%3
    rings+=4*im(i+3,j+3)**2
    mixed+=2*(im(i+3,j)-im(i+3,k))**2
    triangle+=im(i,j)
  }
  return {rings,mixed,even:4*triangle**2/3}
}
function test(model,row,mask,split=1,disconnect=false){
  const e=launch(row?'off':'base',1,1,model)
  e.x.fill(0);e.x[row]=Math.sqrt(6)
  cut(e,mask)
  let ref=e.measure(),normError=0,energyError=0,decompError=0
  let sum=0,late=0,peak=0,spinPeak=0,extraPeak=0,flowPeak=0,releaseError=0
  let atOne
  for(let n=0;n<=160;n++){
    if(n)for(let j=0;j<split;j++)e.step(.025/split)
    const r=read(e),q=squares(e)
    decompError=Math.max(decompError,Math.abs(r.cycle**2-q.rings-q.mixed-q.even),Math.abs(r.originSpin**2/4-q.rings))
    normError=Math.max(normError,Math.abs(r.power-6))
    energyError=Math.max(energyError,Math.abs(r.energy-ref.energy))
    if(n===40){
      atOne={power:r.corePower,spin:r.originSpin,cycle:r.cycle,extra:Math.sqrt(q.mixed+q.even),gradient:r.gradient}
      if(disconnect){cut(e,0);ref=e.measure()}
    }
    if(disconnect&&n>=40)releaseError=Math.max(releaseError,Math.abs(r.originSpin-atOne.spin),Math.abs(r.corePower-atOne.power))
    if(n>0)sum+=r.cycle**2
    if(n>80)late+=r.cycle**2
    peak=Math.max(peak,r.cycle)
    spinPeak=Math.max(spinPeak,r.originSpin)
    extraPeak=Math.max(extraPeak,Math.sqrt(q.mixed+q.even))
    flowPeak=Math.max(flowPeak,r.gradient)
    if(!(mask&1))assert(r.timeAtoOrigin===0&&r.originToTimeB===0)
  }
  assert(normError<1e-9&&energyError<1e-8&&decompError<1e-12&&releaseError<1e-9)
  return {model,row,mask,disconnect,atOne,rms:Math.sqrt(sum/160),late:Math.sqrt(late/80),peak,spinPeak,extraPeak,flowPeak,releaseError,normError,energyError,decompError}
}
function metadata(){
  const rows=[]
  let halfError=0
  for(const model of ['oct','corner']){
    for(const [row,mask,release] of [[0,15],[0,13],[1,15],[1,14],[1,13],[1,11],[1,7],[1,1],[1,0],[20,15],[20,14],[20,13],[1,15,true]]){
      const r=test(model,row,mask,1,release),a=test(model,row,mask,2,release)
      rows.push(r)
      for(const key of ['rms','late','peak','spinPeak','extraPeak','flowPeak'])halfError=Math.max(halfError,Math.abs(r[key]-a[key]))
    }
  }
  for(const model of ['oct','corner']){
    const pick=(row,mask)=>rows.find(r=>r.model===model&&r.row===row&&r.mask===mask)
    for(const [x,y] of [[pick(1,15),pick(20,15)],[pick(1,14),pick(20,13)],[pick(1,13),pick(20,14)],[pick(1,11),pick(1,7)]])
      for(const k of ['rms','late','peak','spinPeak','extraPeak','flowPeak'])assert(Math.abs(x[k]-y[k])<1e-10)
    assert(pick(0,15).peak<1e-10 && pick(0,15).flowPeak>.2)
    assert(pick(0,13).peak>.3 && pick(1,14).rms>.01)
    assert(pick(1,0).peak===0 && pick(1,1).spinPeak<1e-10)
    if(model==='oct'){
      assert(rows.filter(r=>r.model===model).every(r=>r.extraPeak<1e-10))
      const r=rows.find(r=>r.model===model&&r.disconnect)
      assert(Math.abs(r.atOne.cycle-r.late)<1e-10)
    }else assert(pick(1,1).rms>.02)
  }
  assert(halfError<1e-9)
  return {rows,halfError}
}
module.exports={metadata}
if(require.main===module)console.log(JSON.stringify(metadata(),null,2))
