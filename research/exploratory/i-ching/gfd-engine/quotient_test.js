'use strict'
const assert=require('node:assert/strict')
const {Engine,dot}=require('./engine')
const {project,norm}=require('./memory')
const {quotient,quotientAudit:{model,restrict,witness,raw}}=require('./quotient')
const e=new Engine(),m=model()
const list=(n,f)=>Array.from({length:n},(_,i)=>f(i))
function close(x,y,tol=1e-11){assert(Math.abs(x-y)<tol,`${x} vs ${y}`)}
// A nonzero minor modulo 1009 certifies a lower bound on rational rank.
// Eliminate by cross multiplication. All intermediate integers stay exact.
function rank(rows){
  const p=1009,refs=[]
  for(const input of rows){
    assert(input.every(Number.isSafeInteger))
    const row=Array.from(input,x=>x%p)
    for(let i=0;i<row.length;i++)if(row[i]){
      if(!refs[i]){refs[i]=row;break}
      const a=refs[i][i],b=row[i]
      for(let j=i;j<row.length;j++)row[j]=(a*row[j]-b*refs[i][j])%p
    }
  }
  return refs.filter(Boolean).length
}
const H=list(132,i=>list(132,j=>2*e.weight(i,j)))
const apply=u=>H.map(row=>dot(row,u))
const parent=list(36,i=>list(132,j=>Number(i<32?Math.floor(j/4)===i:j===96+i)))
function eigen(u,energy,dark=true){
  apply(u).forEach((v,i)=>assert(v===2*energy*u[i]))
  if(dark)for(const row of parent)assert(dot(row,u)===0)
}
// The numerical projector proposes integer vectors. Validate each candidate
// against the original graph exactly before using it as a certificate.
const V=[m.opposite,m.equal]
for(let j=0;j<132&&V.length<7;j++){
  const u=list(132,i=>Math.round(192*m.space.reduce((s,v)=>s+v[i]*v[j],0)))
  eigen(u,5)
  if(rank([...V,u])>V.length)V.push(u)
}
assert.equal(rank(V),7)
eigen(m.opposite,5);eigen(m.equal,1);eigen(m.bright,6,false)
assert.equal(rank(H.map((row,i)=>row.map((v,j)=>v-10*(i===j)))),126)
let block=parent,rows=[]
const ranks=[]
for(let k=0;k<=8;k++){
  rows.push(...block)
  ranks.push(rank(rows))
  if(ranks.at(-1)===125)break
  block=block.map(apply)
}
assert.equal(ranks.at(-1),125)
const matrices=restrict(e,V)
for(const M of matrices){
  assert.equal(rank(M),4)
  for(const row of M)assert(row[0]===0&&row[1]===0)
}
assert.equal(rank(matrices.flat()),5)
console.log('Parent observation rank lower bounds',ranks,'· dark dimension 7 · stacked current rank 5')

// Polarize the complex quadratic forms over the entire seven-dimensional
// space. Check every basis pair and arbitrary complex superpositions.
function verify(z){
  const predicted=m.read(m.encode(z))
  e.x.set(z.x);e.y.set(z.y)
  raw(e).forEach((v,l)=>close(v,predicted[l]))
}
for(const x of V)for(const y of V)verify({x,y})
for(let k=1;k<=24;k++){
  for(const [key,f] of [['x',Math.cos],['y',Math.sin]])
    e[key].set(list(132,i=>V.reduce((s,v,j)=>s+v[i]*f(.19*k*(j+1))/64,0)))
  const q=m.encode(e)
  assert.equal(q.x.length,5)
  assert.equal(q.y.length,5)
  const predicted=m.read(q)
  e.step(.28)
  raw(e).forEach((v,l)=>close(v,predicted[l]))
  close(norm(project(e)),0,1e-22)
}
const stationary=quotient[0].run()
stationary.x.forEach((a,i)=>{
  const phi=a*Math.PI/180
  const j=7*Math.sin(phi)/(4*(35-12*Math.cos(phi)))
  for(const s of stationary.series.slice(0,2))close(s.values[i],j)
  close(stationary.series[2].values[i],0)
})

// The bright partner detects each omitted sign separately. Test the
// alternative energy-1 sign too, including the chamber reversal.
for(const [energy,s] of [[5,m.opposite],[1,m.equal]]){
  const R=restrict(e,[m.bright,s])
  assert.equal(dot(m.bright,m.bright),32)
  assert.equal(dot(s,s),48)
  assert(m.bright.every((u,i)=>u*s[i]===0))
  const a=witness(m,1,energy),b=witness(m,-1,energy)
  for(const field of [a,b]){
    close(field.measure().norm,1)
    close(field.measure().energy,(6+energy)/2)
    close(norm(m.encode(field)),0,1e-22)
  }
  for(let k=0;k<=20;k++){
    if(k){a.step(.093);b.step(.093)}
    const J=raw(a),K=raw(b)
    for(let l=0;l<8;l++){
      const sign=energy===1&&l>=4?-1:1
      assert.equal(R[l][0][1],sign*24)
      close(J[l],sign*Math.sqrt(3/32)*Math.sin((6-energy)*k*.093))
      close(K[l],-J[l])
    }
    const A=project(a),B=project(b)
    for(const key of ['x','y'])A[key].forEach((v,i)=>close(v,B[key][i]))
    a.x.forEach((v,i)=>close(v*v+a.y[i]**2,b.x[i]**2+b.y[i]**2))
  }
}
const mixed=quotient[1].run()
close(mixed.series[0].values[30]-mixed.series[1].values[30],Math.sqrt(3/8))
console.log('PASS quotient · exact rank and kernel, seven-mode polarization, both signed witnesses')
