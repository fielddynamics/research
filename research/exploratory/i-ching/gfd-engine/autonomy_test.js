'use strict'
const assert=require('node:assert/strict')
const fs=require('node:fs'),path=require('node:path')
const {D,Engine,S,loop}=require('./engine')
const {autonomy,autonomyAudit:{prepare,sample}}=require('./autonomy')
function close(v,w,tol=1e-11){assert(Math.abs(v-w)<tol,`${v} vs ${w}`)}
function permutations(a){
  return a.length?a.flatMap(i=>permutations(a.filter(j=>i!==j)).map(b=>[i,...b])):[[]]
}

// Check each S4 action on the full sparse Hamiltonian, aperture pairs and
// oriented loops. The polar origin transforms by the induced signed axes.
for(const omega of [0,1]){
  const e=new Engine({omega}),pairs=new Set(e.pairs.map(([i,j])=>132*Math.min(i,j)+Math.max(i,j)))
  for(const p of permutations(D)){
    const parity=p.reduce((a,b,i)=>a*(p.slice(0,i).filter(j=>j>b).length%2?-1:1),1)
    const map=e.local.nodes.slice(0,128).map(({side,f,c,u})=>side*64+16*p[f]+4*p[c]+p[u])
    const sign=Array(129).fill(1)
    map.push(128)
    for(const axis of [0,1,2]){
      const col=[0,1,2].map(k=>D.reduce((s,f)=>s+S[p[f]][k]*S[f][axis],0)/4)
      const k=col.findIndex(v=>Math.abs(v)===1)
      assert(k>=0)
      sign.push(col[k]);map.push(129+k)
    }
    assert.equal(new Set(map).size,132)
    for(let i=0;i<132;i++){
      if(i<128)close(e.local.nodes[map[i]].chi,parity*e.local.nodes[i].chi)
      for(let j=0;j<132;j++)
        close(e.weight(map[i],map[j]),sign[i]*sign[j]*e.weight(i,j))
    }
    for(const [i,j] of e.pairs){
      const a=map[i],b=map[j]
      assert(pairs.has(132*Math.min(a,b)+Math.max(a,b)))
    }
    for(const f of D){
      const image=loop.map(k=>map[k^(21*f)]^(21*p[f]))
      const start=loop.indexOf(image[0])
      image.forEach((k,i)=>assert.equal(k,loop[(start+12+parity*i)%12]))
    }
  }
}

// Uniform and hidden preparations have identical complex parent data.
function parents(x){return Array.from({length:32},(_,i)=>x.slice(4*i,4*i+4).reduce((s,v)=>s+v,0)/2)}
const pulse=prepare('pulse')
for(const marker of ['face',...D]){
  const e=prepare('pulse',1,marker),m=sample(e)
  assert.deepEqual(parents(e.x),parents(pulse.x))
  assert.deepEqual(parents(e.y),parents(pulse.y))
  close(e.reference.norm,11)
  close(m.detail,300/11)
  close(m.signed,0)
  m.faces.forEach(v=>close(v,25))
  m.loops.forEach(v=>close(v,0))
  e.step(1e-5)
  // B00 has no direct nonlinear term. Its slope reveals child data.
  close(parents(e.y)[16]/1e-5,marker===0||marker==='face'?-.75:.25,1e-8)
}
const shared=prepare('pulse',1,'face')
shared.step(1)
sample(shared).loops.forEach(v=>close(v,-.053340249237105))
const r=Math.sqrt(1/6)
close(pulse.reference.energy/8,1.217139471699318)
close(1+12*(-Math.log1p(-r)-r-r*r/2),1.397038214140762)

// Independent full-coordinate DOP853 data from GFD64 trajectories.py.
const reference=fs.readFileSync(path.join(__dirname,'reference/gfd64/power.csv'),'utf8').trim()
  .split('\n').slice(1).map(row=>row.split(',').map(Number))
const unforced=autonomy[0].run(),hidden=autonomy[1].run()
unforced.x.forEach((t,i)=>{
  const [total,opposite,linear,scalar]=unforced.series.map(s=>s.values[i])
  close(reference[i*5][0],t)
  close(total,reference[i*5][1],1e-8)
  assert(opposite>=0&&opposite<=total+1e-12)
  close(linear,0);close(scalar,0)
})
close(Math.max(...unforced.series[1].values),.95630472304446,1e-9)
const runs=D.map(a=>prepare('pulse',1,a))
for(const [k,t] of hidden.x.entries()){
  if(t)for(const e of runs){e.step(.025);e.step(.025)}
  const J=runs.map(e=>sample(e).loops)
  for(const a of D){
    close(J[a][0],hidden.series[a].values[k])
    close(J[a][0],J[0][a])
  }
}
close(hidden.series[2].values[20],-.94596109527309)
console.log('Autonomy passed · all 24 permutations, parent projection, signed power, hidden currents')
