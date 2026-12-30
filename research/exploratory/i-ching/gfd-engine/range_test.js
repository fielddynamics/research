'use strict'
const assert=require('node:assert/strict')
const {Engine,S}=require('./engine'),s=require('./range_study'),packet=require('./packet')
const near=(a,b,tol=1e-10)=>assert(Math.abs(a-b)<tol,a+' vs '+b)
for(const [d,n] of [1,5,17,41,83,147,239,363].entries()){
  const {sites,bonds,layer}=s.ball(d),degree=Array(n).fill(0)
  assert.equal(sites.length,n)
  assert.equal(new Set(sites.map(a=>a.join())).size,n)
  assert.equal(new Set(bonds.map(([a,b])=>a+','+b)).size,bonds.length)
  for(const [a,b,j] of bonds){
    assert.equal(layer[a]%2,0);assert.equal(layer[b]%2,1)
    assert.deepEqual(sites[b].map((v,i)=>v-sites[a][i]),S[j])
    degree[a]++;degree[b]++
  }
  for(let i=0;i<n;i++)if(layer[i]<d)assert.equal(degree[i],4)
}
const ref=new Engine({seed:'transfer',count:17,g:1}),a=s.create(2)
assert.deepEqual(a.H,ref.H);assert.deepEqual(a.pairs,ref.pairs)
assert.deepEqual(a.x,ref.x)
near(s.bound(),.8753692220392701)
const r=s.scan({depth:2,steps:2})
r[1].shells.forEach((q,i)=>{
  near(q.mean,[.21805120125,.02201329010,.000279703349][i])
  near(q.span,[0,.000675192336,.000027701442][i])
})
for(const q of s.scan({depth:2,g:0,duration:1,steps:2}))near(q.square,0)
let last
for(const d of [4,5]){
  const rows=s.scan({depth:d,steps:4})
  assert(rows.every(r=>r.square<s.bound()))
  const q=rows.at(-1).shells
  q.slice(1,4).forEach((v,i)=>near(v.mean,[.027666049926,.0016452607875,.000116186975][i],1e-9))
  if(last)for(let i=0;i<4;i++)near(q[i].mean,last[i].mean,1e-9)
  if(d===5){
    const orbit=rows.at(-1).sites.filter(v=>Math.hypot(v[1],v[2])>1e-13)
    assert.equal(orbit.length,24)
    for(let k of [1,2])near(orbit.reduce((n,v)=>n+v[k],0),0,1e-16)
    near(Math.hypot(...orbit[0].slice(1)),5.3305e-9,1e-12)
  }
  last=q
}
assert.equal(s.cost(24).at(-1).count,12292)
near(s.cost(24).at(-1).cost,42.6115455742386)
for(const [link,expected] of [[[100,6],.01509692],[[103,54],-.00016734131]]){
  const a=packet.run({link,eps:1e-6})
  near(a[0].sourceVelocity,-2*Math.SQRT2/3)
  near(a[10].acceleration,expected,2e-7)
}
console.log('PASS diamond balls, native 17-cell equality, phase and distance rates, conservation and budget')
if(process.argv.includes('--depth')){
  for(const depth of [2,3,4,5,6])for(const phase of [0,Math.PI/2]){
    const t=packet.run({phase,makeEngine:o=>s.create(depth,o),steps:10})
    console.log(depth,phase,t[0].sourceVelocity,t[5].delta,t[5].acceleration,t[10].delta,t[10].acceleration,t[10].norm)
    assert(t[5].acceleration>0&&t[10].acceleration<0)
    if(depth>=5)near(t[10].delta,phase?.001429556167:.001323657217)
  }
}
