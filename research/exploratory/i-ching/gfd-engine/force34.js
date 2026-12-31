// Study 34. Free weak-probe response on the five-cell corner graph.
// Compare phases at fixed real-space source occupations, energy and norm.
'use strict'
const assert=require('node:assert/strict')
const {launch}=require('./core31')
const {read}=require('./lapse33')
const times=[.5,1,1.5,2],tiles=[1,6,7],h=.01
const schedule=times.flatMap(t=>[-2,-1,0,1,2].map(k=>t+k*h))
function start(m,g=1,n=5){
  const e=launch(6,n,m===null?0:g,'corner')
  e.x[6]=0
  if(m!==null){
    for(const [j,k] of [6,13,11].entries()){
      const angle=j*m*2*Math.PI/3
      e.x[k]=.75*Math.cos(angle)/Math.sqrt(3)
      e.y[k]=.75*Math.sin(angle)/Math.sqrt(3)
    }
  }
  return e
}
// Resolve both quadratures. The derivative of the empty-field nonlinearity
// vanishes, so the vacuum reference uses g=0 at any sufficiently small load.
function trajectory(tile,m,eps=1e-5,g=1,theta=0){
  const fields=[]
  for(const angle of [theta,theta+Math.PI/2])for(const sign of [1,-1]){
    const e=start(m,g)
    e.x[134+tile]=sign*eps*Math.cos(angle)
    e.y[134+tile]=sign*eps*Math.sin(angle)
    fields.push(e)
  }
  return schedule.map(t=>{
    for(const e of fields)e.step(t-e.time)
    const w=[0,0,0,0,0]
    for(let i=0;i<4;i+=2){
      const a=fields[i],b=fields[i+1]
      for(let k=0;k<a.length;k++){
        const dx=a.x[k]-b.x[k],dy=a.y[k]-b.y[k]
        w[Math.floor(k/134)]+=(dx*dx+dy*dy)/(8*eps*eps)
      }
    }
    const power=w.reduce((a,b)=>a+b,0)
    const x=(w[0]+4*(w[2]+w[3]+w[4])/3)/power
    return {x,power}
  })
}
function response(tile,m,vacuum,eps=1e-5,g=1,theta=0){
  const source=trajectory(tile,m,eps,g,theta)
  const diff=k=>source[k].x-vacuum[k].x
  return times.map((t,i)=>{
    const j=i*5+2
    const d2=n=>(diff(j+n)-2*diff(j)+diff(j-n))/(n*h)**2
    const fine=d2(1),coarse=d2(2)
    return {tile,t,x0:vacuum[j].x,dx:diff(j),power:source[j].power,
      acc:(4*fine-coarse)/3,fine,coarse}
  })
}
function background(m,g=1){
  const e=start(m,g),ref=e.measure()
  assert.deepEqual(e.cells.sites,[[0,0,0],[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
  assert(Math.abs(ref.norm-.75**2)<1e-14)
  const prediction=times.map(t=>{
    e.step(t-e.time)
    const c=read(e,0),p=read(e,1),v=e.measure()
    assert(Math.abs(v.norm-ref.norm)+Math.abs(v.energy-ref.energy)<1e-9)
    const inward=Math.log(p.sensitive/c.sensitive),refLog=Math.log(p.reference/c.reference)
    assert(c.sensitive>0&&p.sensitive>0&&refLog===0)
    return {t,center:c.sensitive,neighbor:p.sensitive,inward,ref:refLog,current:e.current(128,129)}
  })
  return {m,energy:ref.energy,prediction}
}
function clocks(m){
  const e=start(m,1,1)
  const r=require('./clock34').experiment(m,1,.02,8)
  let sum=0,one=0
  for(let j=1;j<=400;j++){
    e.step(.02)
    const {sensitive,reference}=read(e)
    assert(reference===1)
    sum+=sensitive
    if(j===50)one=sensitive
  }
  const error=Math.max(Math.abs(r.atOne-one),Math.abs(r.meanRate8-sum/400))
  assert(error<1e-10&&sum<400)
  return {m,one,mean:sum/400,error}
}
function run(){
  const runs=[0,1,-1].map(m=>({...background(m),rows:[]}))
  const checks={vacuum:0,stencil:0,linear:0,eps:0,phase:0}
  assert(runs.every(r=>Math.abs(r.energy-runs[0].energy)<1e-13))
  const isolated=runs.map(r=>clocks(r.m))
  for(const r of runs){
    for(const p of r.prediction){
      assert(p.inward>0&&p.ref===0)
      assert(r.m===0?Math.abs(p.current)<1e-13:p.current*r.m<-.001)
    }
  }
  assert(background(1,0).prediction.every(p=>p.ref===0&&p.inward===0))
  const vac=tiles.map(tile=>trajectory(tile,null))
  checks.vacuum=Math.max(...vac[1].map((v,i)=>Math.abs(v.x-vac[2][i].x)))
  for(const [j,tile] of tiles.entries()){
    for(const r of runs){
      const rows=response(tile,r.m,vac[j])
      for(const v of rows){
        checks.stencil=Math.max(checks.stencil,Math.abs(v.fine-v.coarse))
        assert(Math.abs(v.power-1)<.001)
      }
      for(const [k,settings] of Object.entries(r.m===1?
          {eps:[5e-6,1],linear:[1e-5,0],phase:[1e-5,1,Math.PI/4]}:{eps:[5e-6,1]})){
        const more=response(tile,r.m,vac[j],...settings)
        checks[k]=Math.max(checks[k],...more.map((x,i)=>Math.abs(x.acc-(k==='linear'?0:rows[i].acc))))
      }
      for(const key of ['acc','fine','coarse']){
        const sign=tile===1?1:-1
        assert(sign*rows[1][key]>1e-4&&sign*rows[2][key]<-1e-4)
      }
      r.rows.push(...rows)
    }
  }
  const compare=(key,field)=>runs[0][key].map((row,i)=>{
    const [z,p,m]=runs.map(r=>r[key][i][field])
    return {t:row.t,...(row.tile?{tile:row.tile}:{}),even:(p+m)/2-z,odd:(p-m)/2}
  })
  const contrasts={prediction:compare('prediction','inward'),rows:compare('rows','acc')}
  const even=(tile,t)=>contrasts.rows.find(r=>r.tile===tile&&r.t===t).even
  assert(even(1,1)<-.0002&&even(6,1)>.0002)
  assert(even(6,2)>2e-5&&even(7,2)<-1e-4)
  assert(contrasts.prediction[3].even>.02)
  assert(checks.vacuum<1e-12&&checks.stencil<2e-5&&checks.linear<1e-7&&checks.eps<1e-6&&checks.phase<1e-6)
  return {runs,contrasts,checks,isolated}
}
module.exports={run,response,background,start,trajectory}
if(require.main===module)console.log(JSON.stringify(run(),null,2))
