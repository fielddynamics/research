'use strict'
const fs=require('node:fs'),assert=require('node:assert/strict'),path=require('node:path')
const s=require('./sectors34'),time=require('./time33'),atlas=require('./walk32').atlas
const near=(a,b,t=1e-10)=>assert(Math.abs(a-b)<t,a+' vs '+b)
const load=k=>require('./data34/'+k+'.json')
function file(name,str){
  const f=path.join(__dirname,name)
  if(process.argv.includes('--write'))fs.writeFileSync(f,str)
  else assert(fs.readFileSync(f,'utf8')===str,name+' differs from replay')
}
function compare(a,b){
  if(typeof a==='number')return near(a,b,1e-9)
  if(!a||typeof a!=='object')return assert.equal(a,b)
  assert.deepEqual(Object.keys(a),Object.keys(b))
  for(const k of Object.keys(a))compare(a[k],b[k])
}
if(process.argv.includes('--tracks')){
  for(const k of ['population','throat','clock','force','survey']){
    const report=require('./'+k+'34').run()
    if(process.argv.includes('--write'))file('data34/'+k+'.json',JSON.stringify(report,null,2)+'\n')
    else compare(report,load(k))
    console.log('PASS',k)
  }
}
const pascal=require('./circulation').pascal()
assert.equal(s.triples.length,22)
assert.equal(s.triples.flat().length,64)
assert.equal(new Set(s.triples.flat()).size,64)
for(const [k,r] of atlas.entries()){
  const b=atlas[8*r.b+(r.a^r.b)]
  assert.equal(b.tile,s.R(r.tile))
  near(r.sign,pascal[k].sign)
  assert.equal(!!r.sign,pascal[k].weight===105)
}
for(const count of [1,5,17]){
  const e=s.start({count}),perm=[]
  for(const o of s.globalOrbits(e))o.forEach((i,k)=>perm[i]=o[(k+1)%o.length])
  assert.equal(new Set(perm).size,e.length)
  const {ptr,j,v}=e.H
  for(let i=0;i<e.length;i++)for(let k=ptr[i];k<ptr[i+1];k++)
    near(e.weight(perm[i],perm[j[k]]),v[k])
  const key=(i,j)=>Math.min(i,j)*e.length+Math.max(i,j)
  const pairs=new Set(e.pairs.map(([i,j])=>key(i,j)))
  for(const [i,j] of e.pairs)assert(pairs.has(key(perm[i],perm[j])))
}
const norm=.5625,ref=s.start({mode:'zero'}).reference
for(const [i,mode] of Object.keys(s.modes).entries()){
  const {rows,energy,hits}=s.scan({mode})
  const r=load('population').rows.find(r=>r.tag===mode)
  file('data34/'+mode+'.csv',time.csv(rows))
  for(const [j,key] of ['fixed','plus','minus'].entries()){
    near(rows[0][key],r.initial[j])
    near(rows.at(-1)[key],r.final[j])
  }
  for(const a of rows){
    near(a.fixed+a.plus+a.minus,1)
    near(a.a0+a.b0+a.o0,a.fixed)
    near(a.ap+a.bp+a.op,a.plus)
    near(a.am+a.bm+a.om,a.minus)
    near(a.outside,0)
  }
  if(i<3){
    near(energy,ref.energy)
    const a=load('clock').rows[i]
    near(a.atOne,rows[50].sensitive)
    near(a.meanRate8,rows.slice(1).reduce((v,r)=>v+r.sensitive/400,0))
    assert.equal(hits,i?400:0)
    if(i)assert(rows.slice(1).every(v=>[v.flow0,v.flow1,v.flow2].every(x=>x*(i===1?-1:1)>1e-8)))
    const test=s.scan({mode,count:5},100)
    for(const p of load('force').runs[i].prediction){
      const row=test.rows[Math.round(50*p.t)]
      near(p.current,row.J)
      near(p.center,row.sensitive)
    }
  }
}
assert(s.scan({mode:'dual',g:0}).rows.at(-1).minus<1e-20)
const data=load('gravity')
file('bench34.js','const Bench34='+JSON.stringify(data)+'\n')
for(const r of data.runs)assert(r.even[1][3]>0&&r.even[2][3]<0)
console.log('PASS all 64 Pascal addresses, global symmetry, energy, five sector replays, clocks and probe comparisons')
