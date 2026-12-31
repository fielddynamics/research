// Parent and neighbor event clocks. All diagnostics are passive.
'use strict'
const assert=require('node:assert/strict')
const {start,loopCount}=require('./sectors34')
const {read}=require('./lapse33')
const tri=[2,3,4]
function initial(g,cut){
  const e=start({count:5,mode:'zero',g})
  if(cut){
    const {ptr,j,v}=e.H
    let n=0
    for(const c of tri)for(let i=c*134+128;i<(c+1)*134;i++){
      for(let p=ptr[i];p<ptr[i+1];p++)if(j[p]!==i&&j[p]>=134*c+128&&j[p]<134*(c+1)){
        v[p]=0;n++
      }
      assert.equal(e.weight(i,i),1)
    }
    assert.equal(n,72)
  }
  return e
}
// Coordinates for central chamber B, central core and the three off-axis cores.
const range=(i,n)=>Array.from({length:n},(_,k)=>i+k)
const groups=[range(64,64),range(128,6),tri.flatMap(c=>range(c*134+128,6))]
function boundary(e,set){
  const ends=new Set(set),edges=[],{ptr,j,v}=e.H
  for(const i of set)for(let p=ptr[i];p<ptr[i+1];p++)if(!ends.has(j[p])&&v[p])edges.push([j[p],i,v[p]])
  return edges
}
function power(e,set){
  let sum=0
  for(const i of set)sum+=e.x[i]**2+e.y[i]**2
  return sum
}
function flux(e,edges){
  let sum=0
  for(const [a,b,w] of edges)sum+=e.current(a,b,w)
  return sum
}
function peak(e,copy,k,edges,dt){
  let lo=-dt,hi=0
  function at(t){
    copy.x.set(e.x);copy.y.set(e.y);copy.time=e.time;copy.step(t)
    return power(copy,groups[k])
  }
  for(let j=0;j<20;j++){
    const t=(hi+lo)/2
    at(t)
    if(flux(copy,edges)>0)lo=t
    else hi=t
  }
  const t=(lo+hi)/2,p=at(t)
  assert(p>at(t-1e-4)&&p>at(t+1e-4))
  return e.time+t
}
function summary(times){
  const gaps=times.slice(1).map((v,i)=>v-times[i])
  const avg=gaps.reduce((a,b)=>a+b)/gaps.length
  return {count:times.length,first:times[0],second:times[1],last:times.at(-1),
    gapCV:Math.hypot(...gaps.map(t=>t-avg))/Math.sqrt(gaps.length)/avg}
}
function experiment(g=1,cut=false,dt=.02){
  const e=initial(g,cut),copy=initial(g,cut),ref=e.measure()
  const edges=groups.map(a=>boundary(e,a)),events=[[],[],[]],last=[0,0,0]
  let parentRate=0,triadRate=0,overlap=0,minResidual=1,drift=0,mismatch=0,hits=0
  const steps=Math.round(8/dt),allParent=range(0,134)
  for(let n=1;n<=steps;n++){
    e.step(dt)
    for(let k=0;k<3;k++){
      const v=flux(e,edges[k])
      if(last[k]>0&&v<=0)events[k].push(peak(e,copy,k,edges[k],dt))
      last[k]=v
    }
    const loops=tri.map(i=>loopCount(e,i))
    assert(loops.every(l=>l===loops[0]))
    hits+=Number(loops[0]>0)
    const cores=tri.map(i=>power(e,range(134*i+128,6)))
    mismatch=Math.max(mismatch,Math.max(...cores)-Math.min(...cores))
    if(n*dt>=.5){
      const [a,b]=[e.x,e.y].map(z=>(z[6]+z[13]+z[11])/Math.sqrt(3))
      const along=a*a+b*b
      overlap=Math.max(overlap,Math.sqrt(along/ref.norm))
      minResidual=Math.min(minResidual,Math.sqrt(Math.max(0,power(e,allParent)-along)/ref.norm))
    }
    parentRate+=read(e).sensitive/steps
    for(const i of tri)triadRate+=read(e,i).sensitive/(3*steps)
    if(n%10===0){
      const m=e.measure()
      drift=Math.max(drift,Math.abs(m.energy-ref.energy),Math.abs(m.norm-ref.norm))
    }
  }
  const r=Math.sqrt(ref.norm/2),margin=dt*(e.maxRow+g*r/(1-r))/2
  assert(mismatch<1e-12&&drift<1e-9)
  assert(minResidual-margin>.4&&overlap+margin<.7)
  const [parentB,parentCore,triadCore]=events.map(summary)
  return {g,cut,dt,hits,parentRate,triadRate,parentB,parentCore,triadCore,
    mismatch,drift,overlap,minResidual,margin}
}
function run(){
  const rows=[experiment(),experiment(1,true),experiment(0),experiment(1,false,.01)]
  const [active,cut,linear,fine]=rows
  assert(active.hits===229&&cut.hits===0&&linear.hits===222)
  assert(active.parentRate<.96&&cut.parentRate<.96)
  assert(Math.abs(linear.parentRate-1)<1e-10&&Math.abs(linear.triadRate-1)<1e-10)
  const shifts={}
  let error=0
  for(const field of ['parentB','parentCore','triadCore']){
    assert(active[field].count===fine[field].count&&active[field].gapCV>.25)
    for(const k of ['first','second','last','gapCV'])
      error=Math.max(error,Math.abs(active[field][k]-fine[field][k]))
    shifts[field]=active[field].second-cut[field].second
  }
  assert(error<1e-7&&shifts.parentB<-.0002&&shifts.parentCore>.0003&&shifts.triadCore>.05)
  const cutFine=experiment(1,true,.01)
  for(const field of Object.keys(shifts)){
    assert(cut[field].count===cutFine[field].count)
    assert(Math.abs(cut[field].second-cutFine[field].second)<1e-7)
  }
  return {rows,shifts,error}
}
module.exports={run,experiment}
if(require.main===module)console.log(JSON.stringify(run(),null,2))
