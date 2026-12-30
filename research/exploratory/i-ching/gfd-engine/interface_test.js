'use strict'
const assert=require('node:assert/strict')
const {Engine,S,D,dot}=require('./engine')
const close=(a,b,tol=2e-13)=>assert.ok(Math.abs(a-b)<tol,a+' != '+b)
const mix=(p,q,t=.5)=>p.map((x,k)=>x+(q[k]-x)*t)
const side=(p,q,r)=>(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
const area=t=>Math.abs(t.reduce((sum,p,i)=>sum+side([0,0],p,t[(i+1)%t.length]),0))/2
// Independent check in the actual Flower midplane. Drop z in both
// sections. The common area scale cancels in the overlap fractions.
function clip(t,b){
  for(let k=0;k<3&&t.length;k++){
    const p=b[k],q=b[(k+1)%3],s=Math.sign(side(p,q,b[(k+2)%3]))
    const next=[]
    for(let j=0;j<t.length;j++){
      const v=t[j],w=t[(j+1)%t.length]
      const a=s*side(p,q,v),d=s*side(p,q,w)
      if(a>=0)next.push(v)
      if(a*d<0)next.push(mix(v,w,a/(a-d)))
    }
    t=next
  }
  return area(t)
}
function tiles(i,fine){
  const s=S[i],others=D.filter(j=>i!==j),Q={}
  for(const j of others){
    Q[j]=mix(s,mix(s,S[j]),.75)
    close(dot(s,Q[j]),1.5)
  }
  // The source hinge point m_k belongs to both lateral j and the base.
  // Its image lies opposite section corner k, on that same shared edge.
  const hinge={}
  for(const k of others)hinge[k]=mix(...others.filter(j=>j!==k).map(j=>Q[j]))
  return [...others,i].flatMap(f=>{
    const p=D.map(k=>k===i?Q[f]:hinge[k])
    const tri=D.filter(k=>k!==f).map(k=>p[k])
    if(!fine)return [tri]
    return D.map(u=>u===f?tri.map((v,k)=>mix(v,tri[(k+1)%3])):tri.map(v=>mix(p[u],v)))
  })
}
function permutations(a){
  return a.length?a.flatMap(i=>permutations(a.filter(j=>i!==j)).map(v=>[i,...v])):[[]]
}
// Exact fraction-free elimination of the integer active submatrix.
function determinant(a){
  let divisor=1n,sign=1n
  for(let k=0;k<a.length-1;k++){
    if(!a[k][k]){
      const j=a.findIndex((row,index)=>index>k&&row[k])
      assert.ok(j>k)
      ;[a[k],a[j]]=[a[j],a[k]]
      sign=-sign
    }
    for(let i=k+1;i<a.length;i++)for(let j=k+1;j<a.length;j++){
      const value=a[i][j]*a[k][k]-a[i][k]*a[k][j]
      assert.equal(value%divisor,0n)
      a[i][j]=value/divisor
    }
    divisor=a[k][k]
  }
  return sign*a.at(-1).at(-1)
}
const engines=D.map(port=>new Engine({count:2,port,kappa:1.5}))
for(const i of D){
  const e=engines[i],coarse=new Engine({count:2,port:i,mode:'coarse'})
  const legacy=new Engine({count:2,port:i,interface:'uniform'})
  assert.deepEqual(e.cells.sites,[[0,0,0],S[i]])
  assert.deepEqual(e.cells.bonds,[[0,1,i]])
  assert.equal(e.config.interface,'resolved')
  assert.equal(e.interfaces[0].length,49)
  assert.equal(legacy.interfaces[0].length,208)
  const w=e.portWeights(),C=coarse.portWeights(),U=legacy.portWeights()
  const active=w.map((_,k)=>k).filter(k=>w[k].some(Boolean))
  assert.equal(active.length,13)
  assert.equal(determinant(active.map(j=>active.map(k=>BigInt(9*w[j][k])))),10201788n)
  for(const [matrix,fine] of [[w,true],[C,false]]){
    const source=tiles(i,fine),target=source.map(t=>t.map(p=>p.map((v,k)=>S[i][k]-v)))
    for(const [j,t] of source.entries())for(const [k,r] of target.entries()){
      close(matrix[j][k],clip(t,r)/area(t))
      assert.equal(matrix[j][k],matrix[k][j])
    }
  }
  for(const j of D)for(const k of D){
    let sum=0
    for(const u of D)for(const v of D){
      sum+=w[4*j+u][4*k+v]
      close(U[4*j+u][4*k+v],C[j][k]/4)
    }
    close(sum/4,C[j][k])
  }
  // All simultaneous relabellings, including orientation reversals.
  const rows=e.local.ports[0][i].flat().map(k=>e.local.nodes[k])
  for(const p of permutations(D)){
    const target=engines[p[i]],matrix=target.portWeights()
    const cols=target.local.ports[0][p[i]].flat().map(k=>target.local.nodes[k])
    const perm=rows.map(r=>cols.findIndex(t=>p[r.f]===t.f&&p[r.u]===t.u))
    assert.equal(new Set(perm).size,16)
    for(let a=0;a<16;a++)for(let b=0;b<16;b++)assert.equal(w[a][b],matrix[perm[a]][perm[b]])
  }
  const off=new Engine({count:2,port:i,kappa:0})
  assert.deepEqual(off.portWeights(),w)
  assert.ok(off.interfaces[0].every(([a,b,v])=>v===0&&off.weight(a,b)===0))
}
console.log('PASS direct midplane clipping, rank 13, W compression, 24 permutations and zero coupling on all ports')

// The squared norm of the first neighbour derivative is the leading
// coefficient in the neighbour's probability expansion.
for(const port of D)for(const type of ['resolved','uniform']){
  const e=new Engine({count:2,port,seed:'bridge',interface:type,kappa:1.5})
  const a=new Float64Array(e.length),b=a.slice()
  e.multiply(e.x,e.y,a,b)
  close(dot(a.slice(e.stride),a.slice(e.stride)),type==='resolved'?1.5**2*17/81:0)
}
console.log('PASS zero-mean child pair distinguishes the two lifts at first order')

for(const rule of ['uniform','resolved']){
  const e=new Engine({count:17,interface:rule,kappa:.875})
  for(let i=0;i<e.length;i++){e.x[i]=Math.sin(i+.25)/10;e.y[i]=Math.cos(.37*i)/10}
  const ledger=e.cells.sites.map(()=>0),m=e.measure()
  e.cells.bonds.forEach(([a,b,i],index)=>{
    const p=e.local.ports[0][i].flat(),q=e.local.ports[1][i].flat()
    const W=e.portWeights(i)
    for(const [u,v,h] of e.interfaces[index]){
      close(h,e.weight(u,v));close(h,e.weight(v,u))
      close(h,-e.config.kappa*W[p.indexOf(u-a*e.stride)][q.indexOf(v-b*e.stride)])
    }
    ledger[a]-=m.flux[index];ledger[b]+=m.flux[index]
  })
  const x=new Float64Array(e.length),y=x.slice()
  e.multiply(e.x,e.y,x,y)
  for(let i=0;i<e.length;i++)ledger[Math.floor(i/e.stride)]-=2*(e.x[i]*y[i]-e.y[i]*x[i])
  ledger.forEach(t=>close(t,0))
}
console.log('PASS reciprocal directed links and cell-wise current balance on both 17-cell clusters')

const r=new Engine({count:2,port:3})
r.step(.17)
const s=r.snapshot()
assert.equal(s.version,2)
assert.deepEqual(Engine.from(s).snapshot(),s)
for(const key of ['interface','port']){
  const copy=JSON.parse(JSON.stringify(s))
  delete copy.config[key]
  assert.throws(()=>Engine.from(copy))
}
const older=new Engine({count:2,interface:'uniform'})
const v1=older.snapshot()
v1.version=1
delete v1.config.interface;delete v1.config.port
const loaded=Engine.from(v1)
loaded.step(.23);older.step(.23)
assert.deepEqual(loaded.snapshot(),older.snapshot())
for(const port of [-1,4,'1',1.5,null])assert.throws(()=>new Engine({count:2,port}))
assert.throws(()=>new Engine({interface:'unknown'}))
console.log('PASS v1 migration, explicit v2 settings and invalid port rejection')
