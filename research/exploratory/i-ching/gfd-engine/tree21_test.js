'use strict'
const assert=require('node:assert/strict'),tree=require('./tree21'),d=require('./tree21_data')
const full=process.argv.includes('--full')
assert.throws(()=>tree.launch(16))
function current(e,off){
  const ring=[68,70,67,73,72,75,65,78,76,77,66,71].map(i=>i+off)
  let net=0,theta=0,min=Infinity,max=-Infinity
  for(const [k,i] of ring.entries()){
    const j=ring[(k+1)%12],x=e.x,y=e.y,z=x[i]*y[j]-x[j]*y[i]
    const flow=2*[1,2,2,1][k%4]*z
    min=Math.min(flow,min);max=Math.max(flow,max);net+=flow
    theta+=Math.atan2(z,x[i]*x[j]+y[i]*y[j])
  }
  return {net,winding:Math.round(theta/(2*Math.PI)),coherent:min>1e-10||max< -1e-10}
}
let worst=0,events=0
const delta=Array(17).fill(0),loops=[]
for(const [caseName,words] of [['native',full?[...Array(16).keys()]:[1]],['phase',full?[3,5,7]:[]]]){
  const q=d[caseName]
  for(const w of words){
    const e=tree.launch(w,caseName==='native'?0:Math.PI/2)
    for(let i=0;i<=(full?240:80);i++){
      if(i)e.step(.05)
      const ref=[...q.tilesByWord[i][w],...q.coreByWord[i][w]]
      tree.read(e).forEach((x,k)=>{worst=Math.max(worst,Math.abs(x-ref[k]))})
      if(caseName==='native'){
        for(const off of [-64,0]){
          const r=current(e,off)
          if(r.coherent)events++
          if(i===229&&off===0&&(w===3||w===12))loops.push(r)
        }
      }
    }
    if(caseName==='native'){
      const s=w.toString(2).split('1').length%2?-1:1
      e.x.forEach((x,k)=>{delta[Math.floor(k/132)]+=s*(x*x+e.y[k]**2)/8})
    }
    assert(worst<1e-8)
    console.log(caseName,w,'max error so far',worst)
  }
}
if(full){
  console.log({events,loops,center:delta[0],powerL1:delta.reduce((a,v)=>a+Math.abs(v),0)})
  assert.equal(events,20)
  assert.deepEqual(loops.map(r=>r.winding),[3,-3])
  assert(loops.every(r=>r.coherent)&&Math.abs(loops[0].net-.03516684)<1e-8)
  assert(Math.abs(delta[0]+.000164074)<1e-9&&Math.abs(delta.reduce((a,v)=>a+v,0))<1e-9)
}
console.log('PASS live four-input relay',full?'full':'quick')
