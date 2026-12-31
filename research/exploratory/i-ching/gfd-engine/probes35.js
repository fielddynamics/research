// Weak responses of the TIME neighbor under a three-core hopping intervention.
'use strict'
const assert=require('node:assert/strict')
const {start}=require('./cluster35')
const times=[2,4,6,8],tiles=[1,6,7],h=.005,eps=1e-5
const schedule=times.flatMap(t=>[-4,-2,-1,0,1,2,4].map(i=>t+i*h))
function trace(tile,active,epsilon,theta=0){
  // epsilon=0 requests the exact empty-field linear propagation.
  const vacuum=epsilon===0
  const e0=vacuum?start({active,g:0}):null
  const weights=schedule.map(()=>new Float64Array(5))
  if(vacuum){
    e0.x.fill(0);e0.x[134+tile]=1
    schedule.forEach((t,i)=>{
      e0.step(t-e0.time)
      for(let k=0;k<e0.length;k++)
        weights[i][Math.floor(k/134)]+=e0.x[k]**2+e0.y[k]**2
    })
  }else for(const phase of [theta,theta+Math.PI/2]){
    const [a,b]=[1,-1].map(sign=>{
      const e=start({active})
      e.x[134+tile]=sign*epsilon*Math.cos(phase)
      e.y[134+tile]=sign*epsilon*Math.sin(phase)
      return e
    })
    const ini=[a.measure(),b.measure()]
    schedule.forEach((t,i)=>{
      for(const e of [a,b])e.step(t-e.time)
      for(let k=0;k<a.length;k++)
        weights[i][Math.floor(k/134)]+=((a.x[k]-b.x[k])**2+(a.y[k]-b.y[k])**2)/(8*epsilon**2)
    })
    ;[a,b].forEach((e,j)=>{
      const fin=e.measure()
      assert(Math.abs(fin.norm-ini[j].norm)+Math.abs(fin.energy-ini[j].energy)<1e-9)
    })
  }
  return weights.map(w=>{
    const power=w.reduce((a,b)=>a+b,0)
    assert(Math.abs(power-1)<(vacuum?1e-10:.05))
    return {power,moment:w[0]+4*(w[2]+w[3]+w[4])/3}
  })
}
function centroid(traces){
  return schedule.map((_,i)=>traces.reduce((a,x)=>a+x[i].moment,0)/traces.reduce((a,x)=>a+x[i].power,0))
}
function response(source,free){
  const x=centroid(source),v=centroid(free)
  const dx=j=>x[j]-v[j]
  return times.map((t,i)=>{
    const j=7*i+3
    function d2(n){return (dx(j+n)-2*dx(j)+dx(j-n))/(h*2**(n-1))**2}
    return {t,x0:v[j],dx:dx(j),acc:(4*d2(1)-d2(2))/3,coarse:(4*d2(2)-d2(3))/3}
  })
}
function contrast(a,b){
  return a.map((r,i)=>({t:r.t,on:r.acc,off:b[i].acc,acc:r.acc-b[i].acc,coarse:r.coarse-b[i].coarse}))
}
function run(){
  const groups=[[0],[1],[2],[1,2],[0,1,2]]
  const settings=[7,0].map(active=>{
    const free=tiles.map(k=>trace(k,active,0))
    const source=tiles.map(k=>trace(k,active,eps))
    const responses=groups.map(ix=>response(ix.map(i=>source[i]),ix.map(i=>free[i])))
    return {active,free,responses}
  })
  const rows=groups.map((ix,i)=>({tiles:ix.map(j=>tiles[j]),samples:contrast(...settings.map(r=>r.responses[i]))}))
  const checks={vacuum:0,stencil:0,epsilon:0}
  for(const {responses:r} of settings){
    for(let i=0;i<times.length;i++)
      checks.vacuum=Math.max(checks.vacuum,Math.abs(r[1][i].x0-r[2][i].x0))
  }
  for(const row of rows)for(const r of row.samples)checks.stencil=Math.max(checks.stencil,Math.abs(r.acc-r.coarse))
  const half=settings.map(r=>{
    const traces=tiles.map(k=>trace(k,r.active,eps/2))
    return groups.map(ix=>response(ix.map(j=>traces[j]),ix.map(j=>r.free[j])))
  })
  rows.forEach((row,j)=>{
    contrast(half[0][j],half[1][j]).forEach((q,i)=>{
      const r=row.samples[i]
      checks.epsilon=Math.max(checks.epsilon,Math.abs(q.acc-r.acc))
      assert(q.acc*r.acc>0&&r.coarse*r.acc>0)
    })
  })
  assert(checks.vacuum<1e-12&&checks.stencil<1e-7&&checks.epsilon<2e-7)
  assert(rows[1].samples[0].acc>0&&rows[2].samples[0].acc<0)
  for(const j of [0,3])assert(rows[3].samples[j].acc*rows[4].samples[j].acc<0)
  return {times,h,eps,rows,checks}
}
module.exports={run,trace,response}
if(require.main===module)console.log(JSON.stringify(run(),null,2))
