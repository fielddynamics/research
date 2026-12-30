'use strict'
const {Engine,tips,core,S,dot,read64,walsh,D,triangle,cluster}=require('./engine')
const assert=require('node:assert/strict')
const close=(a,b,tol=1e-10)=>assert.ok(Math.abs(a-b)<tol,a+' != '+b)
let checks=0
function test(name,fn){fn();checks++;console.log('PASS',name)}
test('Hadamard frame and solid intersection',()=>{
  for(let i of D)for(let j of D)close(dot(S[i],S[j])+1,4*(i===j))
  assert.equal(new Set(tips.map(String)).size,8)
  for(const p of core)assert.ok(tips.every(q=>dot(p,q)<=1))
  for(const f of D){
    let surface=new Set()
    for(const c of D)for(const u of D){
      const t=triangle(0,f,[c,u])
      t.forEach(p=>close(dot(p,S[f]),-1))
      surface.add(t.map(String).sort().join('|'))
    }
    assert.equal(surface.size,16)
  }
})
test('Walsh inverse, prefix powers and signed return on all 15 basis states',()=>{
  const x=Array.from({length:64},(_,i)=>Math.sin(i+.2))
  for(let pass=1;pass<=3;pass++)walsh(walsh(x,pass),pass).forEach((a,i)=>close(a,x[i]))
  close(read64(x,x,0).reduce((a,b)=>a+b),2*dot(x,x))
  for(let j=0;j<15;j++){
    const e=new Engine({mode:'return',seed:'corner'})
    e.x.fill(0);e.x[j]=1;e.step(Math.PI)
    for(let i=0;i<15;i++){
      let target=0
      if(!j)target=+(i===0)
      else if(j<=6)target=+(i===1+(j+2)%6)
      else if(i>=7&&((i-7)>>2)===((j-7)>>2))target=.5-(i===j)
      close(e.x[i],target,1e-12);close(e.y[i],0,1e-12)
    }
  }
})
test('Exact signed transfer at pi/4 and reverse evolution',()=>{
  const e=new Engine({seed:'transfer'})
  e.step(Math.PI/4)
  close(e.measure().power[0],6)
  close(e.measure().power[1],0)
  e.step(-Math.PI/4)
  e.x.forEach((v,i)=>close(v,e.initial.x[i],1e-12))
})
test('Hermiticity and local conservation across all sizes',()=>{
  for(const count of [1,2,5,17])for(const mode of ['coarse','fine']){
    const e=new Engine({count,mode,omega:1,seed:'beam'})
    assert.equal(new Set(cluster(count).sites.map(String)).size,count)
    for(let i=0;i<e.length;i++)for(let k=e.H.ptr[i];k<e.H.ptr[i+1];k++)close(e.weight(e.H.j[k],i),e.H.v[k])
    e.step(.31)
    const m=e.measure()
    close(m.norm,1);close(m.energy,e.reference.energy)
    const j=m.flux.reduce((sum,t,k)=>sum+(e.cells.bonds[k][0]===0?t:0),0)
    e.step(.00001)
    const after=e.measure().cells[0]
    e.step(-.00002)
    close((after-e.measure().cells[0])/.00002,-j,1e-8)
  }
})
test('Pairs transfer probability only when coupled and source-to-origin cubic moment matches W',()=>{
  for(const mode of ['fine','coarse']){
    const e=new Engine({count:2,mode,seed:'origin'})
    const a=new Float64Array(e.length),b=a.slice(),r=a.slice()
    e.multiply(e.x,e.y,a,b);e.multiply(a,b,r,b);e.multiply(r,b,a,b)
    // Real multiplication is independent of the imaginary input (identically zero).
    close(a[2*e.stride-4],-2/3)
    e.step(.5);assert.ok(e.measure().cells[1]>1e-8)
    const f=new Engine({count:2,mode,seed:'origin',kappa:0})
    f.step(.5);close(f.measure().cells[1],0)
  }
})
test('Nonlinear TIME-bias current slopes, symmetry controls and reversibility',()=>{
  for(const bias of [-.125,0,.125]){
    const e=new Engine({bias,g:1,omega:1}),h=.00001
    e.step(h)
    close(e.ring(0,1,0)/h,-4*bias*(1-1/(Math.sqrt(8)-1))*33/32,1e-7)
    for(let f=1;f<4;f++)close(e.ring(0,1,f)/h,0,1e-7)
    e.step(.9);let m=e.measure()
    close(m.energy,e.reference.energy,1e-5)
    close(m.norm,e.reference.norm,1e-10)
    e.step(-.9);e.step(-h)
    e.x.forEach((v,i)=>close(v,e.initial.x[i],1e-10))
  }
})
test('Session round-trip and invalid state rejection',()=>{
  const e=new Engine({count:5,seed:'vortex'})
  e.step(.08)
  const snapshot=JSON.parse(JSON.stringify(e.snapshot()))
  const copy=Engine.from(snapshot)
  copy.step(.36);e.step(.36)
  assert.deepEqual(e.snapshot(),copy.snapshot())
  snapshot.x.pop()
  assert.throws(()=>Engine.from(snapshot))
  const out=new Engine({g:1}).snapshot()
  out.x[6]=2
  assert.throws(()=>Engine.from(out))
})
console.log(checks,'test groups passed')
