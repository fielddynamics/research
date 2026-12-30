// Cross-cell probes in the resolved pair. No prescribed motion after the launch.
'use strict'
const assert=require('node:assert/strict')
const C=require('./core31'),O=require('./observe31'),{quartet}=require('./observe30')
const {S,core,dot,val}=require('./engine')
const sum=a=>a.reduce((s,v)=>s+v,0)
const near=(a,b,t=1e-10)=>assert(Math.abs(a-b)<t,a+' vs '+b)
function launch(kind,model,port,cut=false){
  let e=C.launch(kind==='swap'?'transfer':kind,2,1,model,port)
  if(kind==='swap'){
    const x=e.x.slice()
    assert(x[70]===-x[71]&&Math.abs(x[70])===.5)
    for(const j of [70,71])e.x[j]*=-1
    for(let j=0;j<128;j+=4){
      near(sum(x.slice(j,j+4)),sum(e.x.slice(j,j+4)))
      for(let i=j;i<j+4;i++)near(x[i]**2,e.x[i]**2)
    }
  }
  const state=e.snapshot()
  if(cut)state.config.kappa=0
  e=C.restore(state)
  near(e.reference.norm,6)
  return e
}
// Check a generating pair of transpositions in the stabilizer of the link.
// The identical geometric permutation acts on both cells and the six core sites.
function symmetry(e){
  const port=e.config.port,others=[0,1,2,3].filter(i=>i!==port)
  const {ptr,j,v}=e.H
  for(const b of others.slice(1)){
    const a=others[0],p=t=>t===a?b:t===b?a:t
    const move=i=>{
      const n=i%e.stride,d=i-n
      if(n>=128){
        const k=core.findIndex(y=>S.every((x,t)=>dot(x,core[n-128])===dot(S[p(t)],y)))
        assert(k>=0)
        return d+128+k
      }
      const {side,f,c,u}=e.local.nodes[n]
      return d+64*side+16*p(f)+4*p(c)+p(u)
    }
    const m=Array.from({length:e.length},(_,i)=>move(i))
    assert.equal(new Set(m).size,e.length)
    for(let i=0;i<e.length;i++){
      near(e.x[m[i]],-e.x[i])
      for(let k=ptr[i];k<ptr[i+1];k++)near(e.weight(m[i],m[j[k]]),v[k],1e-13)
    }
    const pair=(a,b)=>Math.min(a,b)*e.length+Math.max(a,b)
    const P=new Set(e.pairs.map(([i,j])=>pair(i,j)))
    for(const [i,j] of e.pairs)assert(P.has(pair(m[i],m[j])))
  }
}
function read(e,m){
  const n=e.stride,k=n+128
  const q=[e.x,e.y].map(a=>a.slice(k))
  const corePower=sum(q.map(a=>dot(a,a)))
  const dark=n===134?sum(q.map(a=>sum(C.Q.map(r=>dot(r,a)**2)))):0
  const cycle=n===134?Math.hypot(...O.split(O.bonds.map(([i,j])=>e.current(k+i,k+j))).cycle):0
  const polarization=sum(Array.from({length:32},(_,j)=>Math.hypot(...quartet(e,n+4*j))))
  const surface=sum(Array.from({length:128},(_,j)=>val(e.x,e.y,n+j)))
  near(corePower+surface,m.cells[1])
  assert(polarization<=surface+1e-10)
  return {received:m.cells[1],corePower,dark,cycle,polarization,timeA:e.ring(1,0,0)}
}
function run(kind,model,port,cut=false,sub=1){
  const e=launch(kind,model,port,cut)
  let drift=0,energy=0,peakCore=0,peakCycle=0,peakOutside=0,integral=0,at1
  const dt=1/240
  for(let k=0;k<=480;k++){
    if(k)for(let j=0;j<sub;j++)e.step(dt/sub)
    const m=e.measure(),r=read(e,m)
    drift=Math.max(drift,Math.abs(m.norm-6))
    energy=Math.max(energy,Math.abs(m.energy-e.reference.energy))
    peakCore=Math.max(peakCore,r.corePower)
    peakCycle=Math.max(peakCycle,r.cycle)
    peakOutside=Math.max(peakOutside,r.received)
    integral+=m.flux[0]*(k===0||k===480?1:k%2?4:2)*dt/3
    if(k===240)at1=r
  }
  const error=Math.abs(integral-e.measure().cells[1])
  assert(drift<1e-10&&energy<1e-9&&error<1e-7,JSON.stringify({drift,energy,error,kind,model,port,cut}))
  if(cut)assert.equal(peakOutside,0)
  if(kind==='transfer'&&!cut)assert(peakCore<1e-24&&at1.received>.2&&at1.polarization>.01)
  return {kind,model,port,cut,at1,peakCore,peakCycle,peakOutside,drift,energy,error}
}
function metadata(){
  for(let port=0;port<4;port++)for(const m of ['oct','corner'])symmetry(launch('transfer',m,port))
  const rows=[]
  for(const m of C.models)for(const k of ['off','transfer','swap']){
    rows.push(run(k,m,0))
    if(m==='oct'||m==='corner')rows.push(run(k,m,2))
  }
  for(const k of ['off','transfer','swap'])rows.push(run(k,'corner',0,true,2))
  const pick=(k,m,p=0)=>rows.find(r=>r.kind===k&&r.model===m&&r.port===p)
  let stepError=0
  for(const k of ['off','transfer','swap']){
    const a=pick(k,'native').at1,b=pick(k,'lift').at1
    for(const j in a)near(a[j],b[j])
    const x=pick(k,'corner').at1,y=run(k,'corner',0,false,2).at1
    for(const j in x)stepError=Math.max(stepError,Math.abs(x[j]-y[j]))
  }
  assert(stepError<1e-10)
  assert(pick('swap','oct').peakCycle<1e-12)
  assert(pick('swap','corner').at1.cycle>8e-5)
  assert(pick('swap','oct',2).at1.cycle>4e-5)
  return {duration:2,dt:1/240,rows,stepError}
}
module.exports={metadata,run}
if(require.main===module)console.log(JSON.stringify(metadata(),null,2))
