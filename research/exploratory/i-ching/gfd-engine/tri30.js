'use strict'
const assert = require('node:assert/strict')
const {Engine} = require('./engine')
const {loops,measure}=require('./surface30')
function scan(g,start,steps=1){
  const e=new Engine({seed:'origin',g})
  e.x.fill(0)
  e.x[start]=Math.sqrt(6)
  const energy=e.measure().energy
  const rings=loops(e)
  const edges=rings.flatMap(({ids})=>ids.map((i,k)=>i*128+ids[(k+1)%ids.length]))
  assert.equal(new Set(edges).size,384)
  for(const ij of edges)assert(edges.includes((ij%128)*128+(ij>>7)))
  const focus=rings.findIndex(r=>r.side==='A' && r.p.join()==='-1,-0.5,0.5')
  const mirror=rings.map(({side,p:[x,y,z]})=>rings.findIndex(r=>r.side===side && r.p.join()===[x,z,y].join()))
  const results={g,start,steps,peakTimeRing:0,peakCirculation:0,mirrorError:0,normError:0,energyError:0}
  const active=[]
  for(let k=0;k<=800;k++){
    if(k)for(let j=0;j<steps;j++)e.step(.01/steps)
    const m=e.measure()
    results.normError=Math.max(results.normError,Math.abs(m.norm-6))
    results.energyError=Math.max(results.energyError,Math.abs(m.energy-energy))
    results.peakTimeRing=Math.max(results.peakTimeRing,Math.abs(e.ring(0,0,0)),Math.abs(e.ring(0,1,0)))
    const data=rings.map(r=>measure(e,r))
    for(const [i,a] of data.entries()){
      results.peakCirculation=Math.max(results.peakCirculation,Math.abs(a.circulation))
      results.mirrorError=Math.max(results.mirrorError,Math.abs(a.circulation+data[mirror[i]].circulation))
    }
    const live=a=>a.through>1e-8 && a.winding!==null
    const f=data[focus]
    active.push(live(f)&&f.winding===2)
    if(k===328){
      const directed=data.flatMap((a,i)=>live(a)?[{...rings[i],...a}]:[])
      results.at328={focus:f,directed}
    }
  }
  if(active[328]){
    let l=328,r=328
    while(active[l-1])l--
    while(active[r+1])r++
    results.focusRun=[l/100,r/100]
  }
  assert(Math.max(results.normError,results.energyError,results.mirrorError,results.peakTimeRing)<1e-9)
  return results
}

function metadata(){
  const native=scan(1,0),linear=scan(0,0),origin=scan(1,128),fine=scan(1,0,2)
  const a=native.at328,b=fine.at328
  assert.equal(a.directed.length,6)
  assert.equal(a.directed.filter(r=>r.winding===2).length,3)
  assert.equal(a.directed.filter(r=>r.winding===-2).length,3)
  assert.equal(linear.at328.focus.winding,2)
  assert(origin.peakCirculation<1e-10)
  assert.deepEqual(native.focusRun,fine.focusRun)
  assert.deepEqual(a.directed.map(r=>r.ids),b.directed.map(r=>r.ids))
  const splitError=Math.max(...a.directed.flatMap((r,i)=>r.j.map((j,k)=>Math.abs(j-b.directed[i].j[k]))))
  assert(splitError<1e-10)
  return {dt:.01,until:8,native,linear,origin,splitError}
}
module.exports={loops,measure,metadata}
if(require.main===module){
  const fs=require('node:fs'),path=require('node:path')
  const out=path.resolve(__dirname,'../scratch/close29')
  const result=metadata()
  fs.mkdirSync(out,{recursive:true})
  fs.writeFileSync(path.join(out,'tri30.json'),JSON.stringify(result,null,2)+'\n')
  console.log(result)
}
