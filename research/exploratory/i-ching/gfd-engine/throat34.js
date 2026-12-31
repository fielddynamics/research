'use strict'
const assert=require('node:assert/strict')
const {launch}=require('./core31'),{loop}=require('./engine')
const {measure,experiment}=require('./phase33')
const p=[0,3,1,2],orbit=[6,13,11],ms=[0,1,-1]
function next(i){
  if(i>=128)return 128+3*Math.floor((i-128)/3)+(i-128+2)%3
  return (i&64)+16*p[i>>4&3]+4*p[i>>2&3]+p[i&3]
}
// Form the three projectors by averaging rotated fields at every address.
function powers(e,start,n){
  return ms.map(m=>{
    let sum=0
    const c=m?-.5:1,s=m*Math.sqrt(3)/2
    for(let i=start;i<start+n;i++){
      const j=next(i),k=next(j)
      const a=e.x[i]+c*(e.x[j]+e.x[k])+s*(e.y[j]-e.y[k])
      const b=e.y[i]+c*(e.y[j]+e.y[k])-s*(e.x[j]-e.x[k])
      sum+=(a*a+b*b)/9
    }
    return sum
  })
}
function orientation(e,start,indices){
  const points=indices.map(i=>e.local.nodes[i+start].pos)
  let area=0
  for(const [j,a] of points.entries()){
    const b=points[(j+1)%points.length]
    area+=a.reduce((s,v,i)=>s+(start?1:-1)*v*(b[(i+1)%3]-b[(i+2)%3]),0)
  }
  return Math.sign(area)
}
function rim(e,start){
  const j=loop.map((v,i)=>e.current(start+v,start+loop[(i+1)%loop.length]))
  const directed=j.every(x=>x>1e-8)||j.every(x=>x< -1e-8)
  let winding=null
  if(directed){
    let angle=0
    for(const [i,v] of loop.entries()){
      const a=start+v,b=start+loop[(i+1)%12]
      angle+=Math.atan2(e.x[a]*e.y[b]-e.y[a]*e.x[b],e.x[a]*e.x[b]+e.y[a]*e.y[b])
    }
    winding=Math.round(angle/(2*Math.PI))*(start?1:-1)
  }
  return {directed,winding,
    sum:j.reduce((s,x)=>s+x,0)*(start?1:-1)}
}
function trial(m,n=400){
  const e=launch(6,1,1,'corner')
  if(m!==null)orbit.forEach((i,j)=>{
    e.x[i]=.75*Math.cos(2*Math.PI*m*j/3)/Math.sqrt(3)
    e.y[i]=.75*Math.sin(2*Math.PI*m*j/3)/Math.sqrt(3)
  })
  const initial=e.measure()
  assert(Math.abs(initial.norm-.5625)<1e-12)
  for(const i of [0,64]){
    assert.equal(orientation(e,i,orbit),i?-1:1)
    assert.equal(orientation(e,i,loop),i?1:-1)
    loop.forEach((v,j)=>assert.equal(next(i+v),i+loop[(j+8)%12]))
  }
  let maxLeak=0,re=0,im=0,den=0,both=0,opposed=0,through=0,oppositeThrough=0
  let prev=0,peak=null
  const sides=[0,64].map(()=>({power:[0,0,0],directed:0,winding:{}}))
  for(let j=0;j<n;j++){
    e.step(8/n)
    const r=measure(e)
    let power=0
    for(let i=64;i<128;i++)power+=e.x[i]**2+e.y[i]**2
    if(peak===null&&prev>power)peak=j*8/n
    prev=power
    re+=r.re;im+=r.im;den+=r.size
    const a=[0,64].map((i,l)=>{
      const vals=powers(e,i,16),x=rim(e,i)
      let raw=0
      for(let v=i;v<i+16;v++)raw+=e.x[v]**2+e.y[v]**2
      assert(Math.abs(vals.reduce((s,v)=>s+v,0)-raw)<1e-12)
      vals.forEach((v,k)=>{
        sides[l].power[k]+=v/n
        if(m!==null&&m!==ms[k])maxLeak=Math.max(maxLeak,v)
      })
      if(x.directed){
        sides[l].directed++
        const bins=sides[l].winding
        bins[x.winding]=(bins[x.winding]||0)+1
        if(m!==null)assert((x.winding-(l?-m:m))%3===0)
      }
      return x
    })
    if(a.every(x=>Math.abs(x.sum)>1e-8)){
      both++
      if(a[0].sum*a[1].sum<0)opposed++
    }
    if(a.every(x=>x.directed)){
      through++
      if(a[0].sum*a[1].sum<0)oppositeThrough++
    }
  }
  const end=e.measure()
  assert(Math.abs(end.norm-initial.norm)+Math.abs(end.energy-initial.energy)<1e-9)
  assert(maxLeak<1e-20)
  return {m,sides,maxLeak,both,opposed,through,oppositeThrough,peak,lock:Math.hypot(re,im)/den,final:powers(e,0,134)}
}
function run(){
  const rows=[null,...ms].map(m=>trial(m))
  const compare=experiment(6)
  assert(Math.abs(compare.lock-rows[0].lock)<1e-11)
  assert(rows[1].sides.every(s=>s.directed>0))
  const reference=[.3379789237609776,.34068853404397753,.3213325421950453]
  rows[0].final.forEach((v,i)=>assert(Math.abs(v/.5625-reference[i])<1e-10))
  for(const row of rows.slice(2)){
    assert(row.sides[1].power[ms.indexOf(row.m)]>.001)
    assert(row.opposed>0&&row.opposed<row.both)
  }
  return rows
}
module.exports={run,trial,powers,next}
if(require.main===module)console.log(JSON.stringify(run(),null,2))
