/* Origin response to one tile in the resolved engine. */
'use strict'
const assert = require('node:assert/strict')
const {Engine,S,val} = require('./engine')
const cfg = {mode:'fine',count:1,interface:'resolved',omega:0,g:1,seed:'origin'}
const A = Math.sqrt(6)
const O = [128,129,130,131]
function launch(i,g=1){
  const snap = new Engine({...cfg,g}).snapshot()
  snap.x.fill(0)
  snap.x[i]=A
  return Engine.from(snap)
}
function geometry(e){
  const r=new Engine({mode:'return'})
  const core=r.local.nodes.filter(n=>n.kind==='Core').length
  const edges=r.local.edges.filter(([i,j])=>i>0&&j<=6&&i!==j).length
  assert.equal(core,6)
  assert.equal(edges,12)
  assert.equal(e.local.nodes.filter(n=>n.kind==='Core').length,0)
  assert.equal(e.local.nodes.filter(n=>n.kind==='Origin').length,4)
  const W=O.map((j,d)=>Array.from(e.x,(_,i)=>{
    const {side,f,c}=e.local.nodes[i]
    const w=side<0||f!==c?0:d===0?-.5:(side?-.5:.5)*S[f][d-1]
    assert.equal(e.weight(i,j),w)
    return w
  }))
  for(const [i,u] of W.entries())for(const [j,v] of W.entries()){
    assert.equal(u.reduce((s,w,k)=>s+w*v[k],0),i===j?8:0)
  }
  const direct=Array.from({length:128},(_,i)=>i).filter(i=>W[0][i])
  const second=i=>W.map(row=>row.reduce((s,w,j)=>s+w*e.weight(j,i),0))
  assert.equal(direct.length,32)
  assert.deepEqual(second(0),[0,0,0,0])
  assert.deepEqual(second(1),[2,-2,0,0])
  // All signed permutations of three axes. A sign product of -1 swaps A and B.
  let symmetries=0
  const orbit=[new Set(),new Set()]
  const key=(i,j)=>Math.min(i,j)*132+Math.max(i,j)
  const pairs=new Set(e.pairs.map(([i,j])=>key(i,j)))
  for(const p of [[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]]){
    for(const t of S.concat(S.map(a=>a.map(x=>-x)))){
      const flip=t[0]*t[1]*t[2]
      const f=S.map(a=>S.findIndex(b=>b.every((v,j)=>v===flip*t[j]*a[p[j]])))
      const perm=e.local.nodes.slice(0,128).map(n=>
        (n.side^(flip<0?1:0))*64+16*f[n.f]+4*f[n.c]+f[n.u])
      for(let i=0;i<2;i++)orbit[i].add(perm[i])
      const sign=Array(132).fill(1)
      perm.push(128)
      for(let i=0;i<3;i++){
        perm[129+p[i]]=129+i
        sign[129+p[i]]=t[i]
      }
      assert.equal(new Set(perm).size,132)
      for(const [i,j,w] of e.local.edges)
        assert.ok(e.weight(perm[i],perm[j])===sign[i]*sign[j]*w)
      for(const [i,j] of e.pairs)assert.ok(pairs.has(key(perm[i],perm[j])))
      symmetries++
    }
  }
  const orbitSizes=orbit.map(o=>o.size)
  assert.deepEqual(orbitSizes,[8,24])
  assert.deepEqual(new Set([...orbit[0],...orbit[1]]),new Set(direct))
  return {direct:direct.length,orbitSizes,symmetries,returnCore:core,returnEdges:edges}
}
function read(e){
  const {x,y,time}=e
  const scalar=val(x,y,128)
  const vector=val(x,y,129)+val(x,y,130)+val(x,y,131)
  const spin=[0,1,2].map(i=>{
    const j=129+(i+1)%3,k=129+(i+2)%3
    return 2*(x[j]*y[k]-x[k]*y[j])
  })
  return {time,scalar,vector,spin,amplitudes:O.map(i=>[x[i],y[i]])}
}
function series(i,g=1){
  const e=launch(i,g),rows=[]
  let normError=0,energyError=0,maxR=0,alignmentError=0
  for(let j=1;j<=256;j++){
    e.step(1/64)
    const m=e.measure(),sample=read(e)
    normError=Math.max(normError,Math.abs(m.norm-6))
    energyError=Math.max(energyError,Math.abs(m.energy-e.reference.energy))
    maxR=Math.max(maxR,m.maxR)
    assert.ok(Math.abs(sample.scalar+sample.vector-m.power[2])<1e-13)
    for(const u of [e.x,e.y]){
      alignmentError=Math.max(alignmentError,Math.abs(u[130]-u[131]))
      if(!i)alignmentError=Math.max(alignmentError,Math.abs(u[129]-u[130]))
    }
    if([16,32,64,128,256].includes(j))rows.push(sample)
  }
  assert.ok(normError<1e-9&&energyError<1e-9&&alignmentError<1e-11)
  return {i,g,normError,energyError,maxR,alignmentError,rows}
}
function metadata(){
  const geometryCheck=geometry(launch(0))
  const early=[0,1].map(i=>{
    const e=launch(i),t=1/16384
    e.step(t)
    const r=read(e)
    const normalized=r.spin.map(v=>v/t**3)
    assert.ok(Math.abs(r.scalar/t**2-1.5)<2e-6&&Math.abs(r.vector/t**2-4.5)<2e-6)
    assert.ok(Math.abs(normalized[1]-6*i)<2e-5)
    return {i,t,scalar:r.scalar/t**2,vector:r.vector/t**2,spin:normalized}
  })
  const central=series(0),adjacent=series(1),linear=series(1,0)
  for(const run of [adjacent,linear])assert.ok(Math.hypot(...run.rows[0].spin)>.05)
  return {geometryCheck,early,central,adjacent,linear}
}
module.exports={metadata}
if(require.main===module)console.log(JSON.stringify(metadata(),null,2))
