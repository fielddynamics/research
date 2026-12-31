'use strict'
const assert=require('node:assert/strict')
const {launch}=require('./core31')
const {split,bonds}=require('./observe31')

// Orient overlap from A to B by conjugating A. This is a read, not a bond.
function measure(e){
  const {x,y}=e
  let re=0,im=0,a=0,b=0,fromCore=0
  for(let i=0;i<16;i++){
    const j=i+64
    a+=x[i]**2+y[i]**2
    b+=x[j]**2+y[j]**2
    re+=x[i]*x[j]+y[i]*y[j]
    im+=x[i]*y[j]-y[i]*x[j]
    for(let k=128;k<134;k++)fromCore+=e.current(k,j)
  }
  const size=Math.hypot(re,im),bound=Math.sqrt(a*b)
  assert(size<=bound+1e-13)
  return {re,im,size,bound,b,fromCore}
}

function stats(rows){
  let re=0,im=0,total=0,bound=0,flux=0,b=0
  for(const z of rows){
    re+=z.re;im+=z.im;total+=z.size;bound+=z.bound
    flux+=z.fromCore**2;b+=z.b
  }
  assert(total>1e-10)
  return {lock:Math.hypot(re,im)/total,alignment:total/bound,
          fluxRms:Math.sqrt(flux/rows.length),meanB:b/rows.length}
}
function experiment(tile,mask=15,parity=0,model='corner',n=400){
  const e=launch(tile,1,1,model)
  if(parity){
    e.x[tile]/=Math.SQRT2
    e.x[tile+64]=parity*e.x[tile]
  }
  const {ptr,j,v}=e.H
  for(let i=128;i<134;i++)for(let k=ptr[i];k<ptr[i+1];k++){
    const h=j[k]
    if(h>=128 || mask&(1<<(h>>4&3)))continue
    v[k]=0
    for(let m=ptr[h];m<ptr[h+1];m++)if(j[m]===i)v[m]=0
    assert.equal(e.weight(h,i),0)
  }
  for(let i=0;i<16;i++)for(let h=64;h<80;h++)assert.equal(e.weight(i,h),0)
  const ref=e.measure(),rows=[]
  let sum=0
  for(let step=1;step<=n;step++){
    e.step(8/n)
    const r=measure(e)
    if(parity)assert(Math.abs(r.re-parity*r.bound)+Math.abs(r.im)<1e-11)
    rows.push(r)
    const cycle=split(bonds.map(([i,h])=>e.current(128+i,128+h))).cycle
    sum+=cycle.reduce((s,w)=>s+w*w,0)
  }
  const last=e.measure()
  assert(Math.abs(last.norm-.5625)+Math.abs(last.energy-ref.energy)<1e-9)
  return {tile,mask,parity,model,...stats(rows),lateLock:stats(rows.slice(n/2)).lock,cycleRms:Math.sqrt(sum/n)}
}
function run(){
  const rows=[]
  for(const tile of [6,1]){
    for(const mask of [15,1,14])rows.push(experiment(tile,mask))
    rows.push(experiment(tile,15,0,'oct'))
  }
  for(const sign of [1,-1])rows.push(experiment(6,15,sign))
  for(const r of rows){
    assert(r.cycleRms>.001 && r.meanB>.03)
    if(r.mask===14)assert.equal(r.fluxRms,0)
    else assert(r.fluxRms>.002)
    if(r.parity){
      assert(Math.abs(r.lock-1)+Math.abs(r.alignment-1)<1e-11)
    }else{
      assert(r.lock<.6&&r.alignment<.35&&r.lateLock<.6)
      if(r.mask===15&&r.model==='corner'){
        const half=experiment(r.tile,15,0,'corner',800)
        for(const key of ['lock','alignment','lateLock'])assert(Math.abs(r[key]-half[key])<.002)
        for(const key of ['meanB','fluxRms','cycleRms'])assert(Math.abs(r[key]-half[key])<.00006)
      }
    }
  }
  return rows
}
module.exports={run,experiment,measure}
if(require.main===module)console.log(JSON.stringify(run(),null,2))
