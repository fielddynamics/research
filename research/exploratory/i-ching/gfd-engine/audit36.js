'use strict'
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path')
const reg=require('./register36'),{csv}=require('./time33')
const file=k=>path.join(__dirname,'data36',k)
for(const m of ['C','Z','E','R','S']){
  const order=['R','S'].includes(m)?3:2
  for(let i=0;i<64;i++){
    let j=i
    for(let k=0;k<order;k++)j=reg.map(j,m)
    assert.equal(i,j)
  }
}
for(const gate of reg.gates){
  const C=gate.v.map((_,i)=>gate.v[i^63])
  const c=C.reduce((s,v,i)=>s+v*gate.v[i],0)/192
  assert.equal(c,[12,4].includes(gate.block)?-1/3:1)
  assert.equal(gate.signs.reduce((s,v)=>s+v)/3,c)
}
// An R-fixed core has at most two values. All four copies have a zero
// edge on each face independently of the values of the two amplitudes.
for(const perm of reg.translated)for(const face of require('./time33').faces){
  const axes=require('./sectors34').axes
  const orbits=face.map(i=>axes.findIndex(q=>q.includes(perm[i+128])))
  assert(!orbits.includes(-1)&&new Set(orbits).size<3)
}
for(const name of ['signed','symmetric','triple'])for(const g of [1,0]){
  const {rows,err,drift}=reg.scan(name,g)
  const fileName=file(name+g+'.csv')
  if(process.argv.includes('--write'))fs.writeFileSync(fileName,csv(rows))
  const published=fs.readFileSync(fileName,'utf8').trim().split('\n')
  assert.equal(published.length,401)
  assert.equal(published[0],Object.keys(rows[0]).join(','))
  for(let i=0;i<400;i++){
    const a=Object.values(rows[i]),b=published[i+1].split(',').map(Number)
    assert.equal(a.length,b.length)
    a.forEach((x,j)=>assert(Math.abs(x-b[j])<1e-10))
  }
  const hits=rows.filter(r=>r.loops1>0).length
  assert(drift<1e-9)
  for(const r of rows)assert(r.rot0<1e-20&&r.loops0===0)
  if(name==='triple'){
    assert.equal(hits,g?229:222)
    assert(err>.001)
  }else{
    assert(err<1e-12)
    assert.equal(hits,0)
    for(const r of rows){
      assert(Math.abs(r.rot1/r.port1-8*r.nontrivial1/(9*r.port1))<1e-10)
    }
  }
  console.log('PASS',name,g,'drift',drift,'symmetry residual',err,'loop samples',hits)
}
