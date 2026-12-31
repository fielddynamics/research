'use strict'
const assert=require('node:assert/strict')
const {start}=require('./cluster35'),p=require('./paths35')
function runOne(depth,tile,active,T,dt=.02){
  const e=start({depth,tile,active}),paths=p.paths(e),n=Math.round(T/dt)
  const sums=paths.map(({bits,cells})=>({bits,cells,mean:0,max:0,hits:0}))
  let walk=0,first=null,strict=0,drift=0
  for(let k=1;k<=n;k++){
    e.step(dt)
    const {flux,energy,norm}=e.measure()
    drift=Math.max(drift,Math.abs(norm-e.reference.norm),Math.abs(energy-e.reference.energy))
    if(p.connected(e,flux)){walk++;if(!first)first=k*dt}
    if(p.connected(e,flux,1e-8))strict++
    paths.forEach((r,i)=>{
      const {mean,through}=p.read(r,flux),a=sums[i]
      if(Math.abs(through)>1e-10)a.hits++
      a.mean+=mean/n
      a.max=Math.max(a.max,Math.abs(mean))
    })
  }
  assert(drift<1e-8)
  return {depth,tile,active,T,dt,n,walk,first,strict,drift,sums}
}
function run(){
  const rows=[[3,6,7,8],[3,9,7,8],[3,6,0,8],[3,6,7,24],[4,6,7,8]].map(a=>runOne(...a))
  for(let j=0;j<4;j++)assert(Math.abs(rows[0].sums[j].mean+rows[1].sums[j].mean)<1e-12)
  return rows
}
if(require.main===module)console.log(JSON.stringify(run(),null,2))
function longRuns(){return [[3,6,0,24],[4,6,7,24],[3,6,7,24,.01]].map(args=>runOne(...args))}
module.exports={run,runOne,longRuns}
