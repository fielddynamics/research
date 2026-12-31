'use strict'
const assert=require('node:assert/strict'),fs=require('node:fs')
const w=require('./walk32'),p=require('./pi32.json'),core=require('./core31')
const rows=require('./circulation').pascal()
const check=(a,b,t=1e-12)=>assert(Math.abs(a-b)<t,a+' vs '+b)
assert.equal(require('./core_clock').walk().steps.map(x=>x.digit).join(''),p.digits)
assert.equal(new Set(w.atlas.map(r=>r.tile)).size,64)
for(const [i,r] of w.atlas.entries()){
  check(r.sign,rows[i].sign)
  assert.equal(r.tile,rows[i].tile)
  assert.equal(!!r.sign,rows[i].weight===105)
}
const reverse=[...p.digits].reverse(),fast=w.shortest()
function verifyCSV(name,lines){
  const path='scan32/'+name+'.csv',data=lines.join('\n')+'\n'
  if(process.argv.includes('--write'))fs.writeFileSync(path,data)
  else assert.equal(fs.readFileSync(path,'utf8')===data,true,path+' differs from replay')
}
const log={}
for(const [ds,name] of [[p.digits,'pi'],[reverse,'reverse'],[fast,'shortest']]){
  const walk=w.sample(ds)
  const milestones={}
  for(const [k,n] of Object.entries({vertices:8,rank:7,bonds:12,directions:24,addresses:64}))
    milestones[k]=walk.find(r=>r[k]===n)?.step
  if(name==='shortest'){
    assert.equal(ds.length,64)
    assert.deepEqual([milestones.bonds,milestones.directions,milestones.addresses],[12,24,64])
  }else{
    for(const [k,n] of Object.entries(milestones))if(k!=='vertices')assert.equal(n,p[name][k==='rank'?'rank7':k])
  }
  for(const r of walk)if(r.bonds===12)check(r.frozenRead,r.frozen)
  if(name==='pi'){
    const loop=[[3,5],[5,6],[6,3]].map(([a,b])=>w.atlas[8*a+b])
    assert(loop.every(e=>e.sign===-1&&!walk.slice(0,40).some(r=>r.bond===e.bond)))
    assert.equal(walk[40].bond,loop[0].bond)
    const r=walk[98]
    assert(r.current<0&&r.latestRead>0)
    assert.deepEqual([walk.at(-1).a,walk.at(-1).b],[3,2])
    const doubled=w.sample(ds,.005)
    for(let i=0;i<166;i++)check(walk[i].current,doubled[2*i+1].current,1e-10)
  }
  log[name]=milestones
  verifyCSV(name,[Object.keys(walk[0]).join(','),...walk.map(r=>Object.values(r).join(','))])
}
const results=['model,g,side,a,b,word,tile,sign,current,cycle']
for(const model of ['oct','corner'])for(const g of [0,1])for(const side of [0,1]){
  const ref=w.experiment(6,model,g)
  let hits=0
  for(const {a,b,tile,sign,word} of w.atlas){
    const {current,cycle}=w.experiment(tile+64*side,model,g)
    if(Math.abs(current)>1e-9)hits++
    check(current,model==='corner'?-sign*ref.current:0)
    results.push([model,g,side,a,b,word,tile,sign,current,cycle].join(','))
  }
  assert.equal(hits,model==='oct'?0:24)
}
for(const t of [.03,.015]){
  const e=core.launch(6,1,0,'corner')
  e.step(t)
  check(w.signed(w.currents(e))/(.75**2*t**7),4/9,.005)
}
verifyCSV('launches',results)
console.log('PASS BBP prefix, Pascal atlas, rank, steps, two chambers, both contact laws, 512 launches, timing and order-seven scaling',log)
