// Intervention tests on the actual resolved-cell sparse matrix and integrator.
'use strict'
const {Engine}=require('./engine')
const assert=require('node:assert/strict')
const fs=require('node:fs'),path=require('node:path')
const face=i=>Math.floor(i/16)
const block=['AT','A','A','A','BT','B','B','B','O']
function launch(row){
  const e=new Engine({mode:'fine',count:1,omega:0,g:1,seed:'origin'})
  e.x.fill(0)
  e.x[row]=Math.sqrt(6)
  return Engine.from(e.snapshot())
}
function topology(){
  const e=launch(0), counts=Array.from({length:4},()=>[0,0,0,0])
  const paths=Array.from({length:4},()=>[0,0,0,0])
  let direct=0,origin=0,cross=0
  for(let i=0;i<64;i++)for(let j=64;j<128;j++){
    if(e.weight(i,j)){
      counts[face(i)][face(j)-4]++
      assert.equal(e.weight(i,j),-2)
    }
    let intermediate=0,viaO=0
    for(let k=0;k<132;k++){
      if(k>=128)viaO+=e.weight(i,k)*e.weight(k,j)
      else intermediate+=e.weight(i,k)*e.weight(k,j)
    }
    if(i%21===0 && (j-64)%21===0)paths[face(i)][face(j)-4]=viaO
    if(i===0){
      direct+=intermediate**2
      origin+=viaO**2
      cross+=2*intermediate*viaO
    }
  }
  for(let i=0;i<4;i++)for(let j=0;j<4;j++){
    assert.equal(counts[i][j],i===j?0:8)
    assert.equal(paths[i][j],i===j?-.5:.5)
  }
  assert.deepEqual([direct,origin,cross],[48,4,12])
  return {counts,paths,direct,origin,cross}
}
const cuts={
  native:()=>false,
  cutTimeOrigin:(a,b)=>b==='O'&&(a==='AT'||a==='BT'),
  directOnly:(a,b)=>b==='O',
  originOnly:(a,b)=>a[0]==='A'&&b[0]==='B',
  pairedOnly:(a,b)=>a==='A'||b==='A'||a==='B'||b==='B',
  avoidBT:(a,b)=>b==='O'||a==='BT'||b==='BT',
  avoidBoth:(a,b)=>b==='O'||a==='BT'||b==='BT'||a==='AT'||b==='AT',
  sealed:(a,b)=>b==='O'||(a[0]==='A'&&b[0]==='B')
}
function run(row,cut,n){
  const e=launch(row), {ptr,j,v}=e.H
  let removed=0
  const bonds=[], keys=['AT_BT','AT_B','A_BT','A_B','AT_O','A_O','BT_O','B_O','BT_B']
  for(let i=0;i<132;i++)for(let k=ptr[i];k<ptr[i+1];k++){
    const l=j[k],a=block[face(Math.min(i,l))],b=block[face(Math.max(i,l))]
    if(a===b)continue
    if(cuts[cut](a,b)){v[k]=0;removed++;continue}
    if(i<l&&keys.includes(a+'_'+b))bonds.push([i,l,v[k],keys.indexOf(a+'_'+b)])
  }
  for(const [i,l] of e.local.edges)assert.equal(e.weight(i,l),e.weight(l,i))
  const start=e.measure()
  const integral=new Float64Array(keys.length)
  let normDrift=0,energyDrift=0,maxR=0,peakB=0,peakBT=0,loopA=0,loopB=0
  const snapshots=[]
  for(let step=0;step<=4*n;step++){
    if(step)e.step(1/n)
    const m=e.measure(),[A,B,O]=m.power
    normDrift=Math.max(normDrift,Math.abs(m.norm-start.norm))
    energyDrift=Math.max(energyDrift,Math.abs(m.energy-start.energy))
    maxR=Math.max(maxR,m.maxR)
    let BT=0
    for(let i=64;i<80;i++)BT+=e.x[i]**2+e.y[i]**2
    peakB=Math.max(peakB,B)
    peakBT=Math.max(peakBT,BT)
    loopA=Math.max(loopA,Math.abs(e.ring(0,0,0)))
    loopB=Math.max(loopB,Math.abs(e.ring(0,1,0)))
    const weight=(step===0||step===4*n?1:step%2?4:2)/(3*n)
    for(const [i,l,w,k] of bonds)integral[k]+=weight*e.current(i,l,w)
    if([n/4,n/2,n,2*n,4*n].includes(step))snapshots.push({time:step/n,A,B,O,BT})
  }
  const [tt,tb,at,ab,to,ao,bo,ro,br]=integral
  const end=snapshots.at(-1)
  const error=Math.max(Math.abs(end.B-(tt+tb+at+ab-bo-ro)),
    Math.abs(end.BT-(tt+at-bo-br)),Math.abs(end.O-(to+ao+bo+ro)))
  assert(normDrift<1e-9 && energyDrift<1e-9 && error<1e-6)
  return {row,cut,removed:removed/2,snapshots,peakB,peakBT,loopA,loopB,normDrift,energyDrift,maxR,
    flux:Object.fromEntries(keys.map((k,i)=>[k,integral[i]])),error}
}
function metadata(){
  const cases=[[0,'native'],[0,'cutTimeOrigin'],[0,'directOnly'],[0,'originOnly'],
    [0,'pairedOnly'],[0,'avoidBT'],[0,'sealed'],[21,'native'],[21,'avoidBoth']]
  const rows=cases.map(([row,cut])=>{
    const a=run(row,cut,240),b=run(row,cut,480)
    b.gridError=Math.max(...a.snapshots.map((m,i)=>Math.abs(m.B-b.snapshots[i].B)))
    assert(b.gridError<1e-9)
    return b
  })
  assert.equal(rows[6].peakB,0)
  for(const i of [5,8])assert(rows[i].peakB>.1&&rows[i].peakBT===0)
  for(let i=0;i<5;i++)assert(Math.abs(rows[0].snapshots[i].B-rows[7].snapshots[i].B)<1e-9)
  return {topology:topology(),rows}
}
if(require.main===module){
  const data=metadata(),dest=path.join(__dirname,'../scratch/close29')
  fs.mkdirSync(dest,{recursive:true})
  fs.writeFileSync(path.join(dest,'throat30.json'),JSON.stringify(data,null,2)+'\n')
  console.table(data.rows.map(r=>({launch:r.row,cut:r.cut,B1:r.snapshots[2].B,
    BT1:r.snapshots[2].BT,B4:r.snapshots[4].B,peakB:r.peakB,loop:r.loopB})))
}
module.exports={metadata}
