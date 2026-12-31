// Five-cell directional response. Measurement only, with no extra force.
'use strict'
const assert=require('node:assert/strict')
const {launch}=require('./core31')
const {read}=require('./lapse33')
const times=[.5,1,1.5,2]
const h=.01
const schedule=times.flatMap(t=>[-2,-1,0,1,2].map(k=>t+k*h))

function centroid(weights){
  const total=weights.reduce((a,b)=>a+b,0)
  // Position along the inward unit in bond lengths, measured from cell 1.
  return (weights[0]+4/3*(weights[2]+weights[3]+weights[4]))/total
}
function runProbe(tile,g,eps,source,phase=0,mask=15){
  // At vanishing amplitude the empty-field tangent equation is exactly g=0.
  const engines=[]
  for(const angle of [phase,phase+Math.PI/2])for(const sign of [1,-1]){
    const e=launch(6,5,source?g:0,'corner')
    if(!source)e.x[6]=0
    // Apply the same reciprocal cut to all cells, including the vacuum run.
    if(mask!==15){
      const {ptr,j,v}=e.H
      for(let i=0;i<e.length;i++){
        if(i%134<128)continue
        for(let k=ptr[i];k<ptr[i+1];k++){
          const m=j[k]
          if(m%134>=128||mask&(1<<((m%134>>4)&3)))continue
          v[k]=0
          for(let l=ptr[m];l<ptr[m+1];l++)if(j[l]===i)v[l]=0
        }
      }
    }
    e.x[134+tile]=sign*eps*Math.cos(angle)
    e.y[134+tile]=sign*eps*Math.sin(angle)
    engines.push(e)
  }
  return schedule.map(t=>{
    for(const e of engines)e.step(t-e.time)
    const power=Array(5).fill(0)
    for(const [a,b] of [[engines[0],engines[1]],[engines[2],engines[3]]]){
      for(let k=0;k<a.x.length;k++){
        const dx=a.x[k]-b.x[k],dy=a.y[k]-b.y[k]
        power[Math.floor(k/134)]+=(dx*dx+dy*dy)/(8*eps**2)
      }
    }
    return {position:centroid(power),power:power.reduce((a,b)=>a+b,0)}
  })
}
function response(tile,g=1,eps=1e-5,phase=0,mask=15){
  const source=runProbe(tile,g,eps,true,phase,mask)
  const vacuum=runProbe(tile,g,eps,false,phase,mask)
  return times.map((t,i)=>{
    const j=5*i+2
    const delta=k=>source[k].position-vacuum[k].position
    const d2=n=>(delta(j+n)-2*delta(j)+delta(j-n))/(h*n)**2
    const fine=d2(1),coarse=d2(2)
    return {t,power:source[j].power,x0:vacuum[j].position,dx:delta(j),acc:(4*fine-coarse)/3,fine,coarse}
  })
}
function predict(){
  const e=launch(6,5,1,'corner')
  assert.deepEqual(e.cells.sites,[[0,0,0],[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
  return times.map(t=>{
    e.step(t-e.time)
    const c=read(e,0),p=read(e,1)
    return {t,center:c.sensitive,neighbor:p.sensitive,inward:Math.log(p.sensitive/c.sensitive),ref:Math.log(p.reference/c.reference)}
  })
}

function run(){
  const prediction=predict()
  const spatial=require('./spatial33').experiment(5)
  const rows=[]
  const checks={gradient:0,amplitude:0,phase:0,linear:0,stencil:0}
  for(const [i,p] of prediction.entries()){
    const s=spatial.samples[i]
    assert(s.t===p.t&&p.inward>0&&p.ref===0)
    checks.gradient=Math.max(checks.gradient,Math.abs(s.inward[0]-p.inward))
  }
  for(const tile of [1,6]){
    const base=response(tile),half=response(tile,1,5e-6),rotate=response(tile,1,1e-5,Math.PI/4),linear=response(tile,0)
    for(const [i,r] of base.entries()){
      rows.push({tile,...r})
      checks.amplitude=Math.max(checks.amplitude,Math.abs(r.acc-half[i].acc))
      checks.phase=Math.max(checks.phase,Math.abs(r.acc-rotate[i].acc))
      checks.linear=Math.max(checks.linear,Math.abs(linear[i].acc))
      checks.stencil=Math.max(checks.stencil,Math.abs(r.fine-r.coarse))
      assert(Math.abs(r.power-1)<1e-4)
      for(const x of [r.acc,r.fine,r.coarse,half[i].acc,rotate[i].acc]){
        if(i===1||i===2)assert(x*(tile===1?1:-1)*(i===1?1:-1)>3e-4)
      }
    }
  }
  assert(checks.gradient<1e-10&&checks.amplitude<1e-6&&checks.phase<1e-6&&checks.linear<1e-7&&checks.stencil<2e-5,JSON.stringify(checks))
  const mirror=response(7),matched=rows.filter(r=>r.tile===6)
  assert(mirror.every((r,i)=>Math.abs(r.x0-matched[i].x0)<1e-12))
  assert(Math.abs(mirror[1].acc-matched[1].acc)>1e-4)
  const timeOnly=[6,7].map(tile=>response(tile,1,1e-5,0,1))
  assert(timeOnly[0].every((r,i)=>Math.abs(r.x0-timeOnly[1][i].x0)<1e-12))
  assert(timeOnly[0][1].acc<0 && timeOnly[1][1].acc>0)
  return {prediction,rows,checks,mirror,timeOnly}
}
module.exports={run,response,predict}
if(require.main===module)console.log(JSON.stringify(run(),null,2))
