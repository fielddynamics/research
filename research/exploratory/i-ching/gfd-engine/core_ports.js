/* Exact signed permutations of the live sparse matrix, plus launch controls. */
'use strict'
const {Engine,S,D}=require('./engine')
const Lab=require('./core_lab')
const assert=require('node:assert/strict')
function certificate(e){
  const {count,port}=e.config
  const addr=[[]]
  if(count===2)addr.push([port])
  else if(count>1)for(const i of D)addr.push([i])
  if(count===17)for(const i of D)for(const j of D)if(i!==j)addr.push([i,j])
  const fixed=new Set(),pairs=new Set(e.pairs.map(q=>q.join()))
  const {ptr,j,v}=e.H
  let tested=0
  for(const a of D)for(const b of D)if(a<b){
    const p=D.map(i=>i===a?b:i===b?a:i)
    if(count===2&&p[port]!==port)continue
    tested++
    const perm=[],sign=[]
    const axes=[0,1,2].map(k=>{
      const col=D.map(i=>S[p[i]][k])
      const origin=[0,1,2].find(l=>D.every(i=>col[i]===col[0]*S[i][l]))
      assert(origin!==undefined)
      return [origin,col[0]]
    })
    for(const [site,word] of addr.entries()){
      const t=addr.findIndex(w=>w.join()===word.map(i=>p[i]).join())
      assert(t>=0)
      if(site===t)fixed.add(t)
      for(const side of [0,64])for(const f of D)for(const c of D)for(const u of D){
        perm.push(132*t+side+16*p[f]+4*p[c]+p[u]);sign.push(1)
      }
      const start=132*site+128
      perm[start]=132*t+128;sign[start]=1
      axes.forEach(([l,s],k)=>{perm[start+l+1]=132*t+129+k;sign[start+l+1]=s})
    }
    assert.equal(new Set(perm).size,e.length)
    for(let i=0;i<e.length;i++){
      assert(Math.abs(e.x[perm[i]]+sign[i]*e.x[i])<1e-14)
      assert.equal(e.y[i],0)
      for(let k=ptr[i];k<ptr[i+1];k++){
        const w=e.weight(perm[i],perm[j[k]])
        assert(Math.abs(w-sign[i]*sign[j[k]]*v[k])<1e-13)
      }
    }
    for(const [i,k] of e.pairs)
      assert(pairs.has([perm[i],perm[k]].join())||pairs.has([perm[k],perm[i]].join()))
  }
  assert.equal(fixed.size,count)
  return tested
}
function scan(count,g,path=false){
  const e=new Engine({count,g,seed:'transfer'})
  if(path){
    e.x.fill(0)
    for(const r of Lab.selected().edges)e.x[r.tile]=e.x[64+r.tile]=1/Math.sqrt(6)
    e.reference=e.measure()
  }
  let peak=0,signal=0
  for(let step=0;step<=80;step++){
    if(step)e.step(.05)
    for(let s=0;s<count;s++){
      let re=0,im=0
      for(const f of D)for(const u of D){
        const t=132*s+20*f+u,w=u===f?3:1
        re+=w*(e.x[t]-e.x[t+64]);im+=w*(e.y[t]-e.y[t+64])
      }
      peak=Math.max(peak,Math.hypot(re,im)/Math.sqrt(96))
      signal=Math.max(signal,Math.abs(e.ring(s,0,0)-e.ring(s,1,0)))
    }
  }
  if(path)assert(peak>.08)
  else assert(peak<1e-12)
  console.log('cells',count,'g',g,path?'1456':'transfer','max |C2|',peak,'max |ΔJ|',signal)
}
let tested=0
for(const count of [1,2,5,17]){
  for(const port of count===2?D:[0])for(const routing of ['uniform','resolved'])
    tested+=certificate(new Engine({count,port,interface:routing,seed:'transfer',omega:1}))
}
console.log('PASS',tested,'signed transformations on engine matrices, launches and contact pairs')
for(const count of [2,5,17]){
  for(const g of [0,1])scan(count,g)
  scan(count,0,true)
}
