'use strict'
const assert=require('node:assert/strict')
const {launch}=require('./core31')
const {flux}=require('./registration33')
const {read}=require('./lapse33')
const tiles=[6,13,11]
function start(m,g){
  const e=launch(6,1,g,'corner')
  for(const [j,i] of tiles.entries()){
    const theta=2*Math.PI*m*j/3
    e.x[i]=.75*Math.cos(theta)/Math.sqrt(3)
    e.y[i]=.75*Math.sin(theta)/Math.sqrt(3)
  }
  return e
}
// Refine each of the two currents at a positive-to-negative crossing.
function event(e,copy,k,dt){
  let lo=-dt,hi=0
  for(let n=0;n<22;n++){
    copy.x.set(e.x);copy.y.set(e.y);copy.time=e.time
    const t=(lo+hi)/2
    copy.step(t)
    if(flux(copy)[k]>0)lo=t
    else hi=t
  }
  return e.time+(lo+hi)/2
}
function summarize(times){
  const gaps=times.slice(1).map((v,k)=>v-times[k])
  const avg=gaps.reduce((a,b)=>a+b,0)/gaps.length
  const cv=Math.hypot(...gaps.map(v=>v-avg))/Math.sqrt(gaps.length)/avg
  return {count:times.length,first:times[0],next:times[1],minGap:Math.min(...gaps),maxGap:Math.max(...gaps),cv}
}
function experiment(m,g=1,dt=.02,duration=24){
  const e=start(m,g),copy=start(m,g),x=e.x.slice(),y=e.y.slice()
  const ref=e.measure(),events=[[],[]]
  let last=flux(e),overlap=0,rate=0,atOne,drift=0
  for(let n=1;n<=Math.round(duration/dt);n++){
    e.step(dt)
    const v=flux(e),t=n*dt
    for(let k=0;k<2;k++)if(last[k]>0&&v[k]<=0)
      events[k].push(event(e,copy,k,dt))
    last=v
    const probe=read(e)
    assert(probe.reference===1)
    if(n===Math.round(1/dt))atOne=probe.sensitive
    if(t<=8)rate+=probe.sensitive*dt/8
    let re=0,im=0
    for(const i of tiles){
      re+=x[i]*e.x[i]+y[i]*e.y[i]
      im+=x[i]*e.y[i]-y[i]*e.x[i]
    }
    if(t>=.5)overlap=Math.max(overlap,Math.hypot(re,im)/ref.norm)
    if(n%20===0){
      const r=e.measure()
      drift=Math.max(drift,Math.abs(r.norm-ref.norm),Math.abs(r.energy-ref.energy))
    }
  }
  const radius=Math.sqrt(ref.norm/2),speed=e.maxRow+g*radius/(1-radius)
  const ceiling=overlap+dt*speed/2
  assert(ceiling<.7&&drift<1e-9)
  return {m,g,dt,duration,arrival:summarize(events[0]),coreTurn:summarize(events[1]),
    atOne,meanRate8:rate,overlap,ceiling,drift}
}
function run(){
  const rows=[]
  let error=0
  for(const m of [0,1,-1]){
    const r=experiment(m),s=experiment(m,1,.01)
    for(const k of ['arrival','coreTurn']){
      assert(r[k].cv>.1&&r[k].count===s[k].count)
      for(const f of ['first','next','minGap','maxGap','cv'])
        error=Math.max(error,Math.abs(r[k][f]-s[k][f]))
    }
    assert(r.atOne<1&&r.meanRate8<1)
    rows.push(r)
  }
  assert(error<1e-7)
  for(const r of rows.slice(1)){
    assert(r.arrival.first<rows[0].arrival.first)
    assert(r.coreTurn.first>rows[0].coreTurn.first)
  }
  const control=experiment(1,0,.02,8)
  assert(Math.abs(control.meanRate8-1)<1e-11&&control.atOne===1)
  return {rows,control,error}
}
module.exports={run,experiment}
if(require.main===module)console.log(JSON.stringify(run(),null,2))
