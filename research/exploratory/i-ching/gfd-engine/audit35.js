'use strict'
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path')
const file=f=>path.join(__dirname,f)
const saved=k=>require('./data35/'+k+'.json')
const [main,linear]=saved('closure'),T=saved('tangent'),H=saved('schur'),A=saved('aqual')
const bench='const Bench35='+JSON.stringify({modes:saved('pascal').modes,units:saved('synthesis').codata,matrix:saved('hybrid').directGateMatrix,pair:saved('hybrid').pascalIndices,alpha:H.alpha,5:T[0].combined,17:T[1].combined,native:H.native.map(r=>r.B)})+'\n'
if(process.argv.includes('--write'))fs.writeFileSync(file('bench35.js'),bench)
assert.equal(fs.readFileSync(file('bench35.js'),'utf8'),bench)
const triad=require('./triad35'),{start}=require('./cluster35'),{csv}=require('./time33')
for(const r of [main,linear]){
  const test=triad.scan({g:r.g})
  assert.equal(test.hits,r.closed)
  assert.equal(test.both,r.both)
  assert.deepEqual(test.paths[test.peak],r.peak.loop)
  const data=csv(test.rows),f=file('data35/contact'+r.g+'.csv')
  if(process.argv.includes('--write'))fs.writeFileSync(f,data)
  assert.equal(fs.readFileSync(f,'utf8'),data)
  const avg=test.rows.slice(1).reduce((a,b)=>a+b.sensitive/400,0)
  assert(Math.abs(avg-saved('clock').rows.find(x=>x.g===r.g&&!x.cut).parentRate)<1e-12)
}
assert.equal(triad.scan({active:0}).hits,0)
assert.equal(triad.scan({tile:9}).hits,main.closed)
assert.deepEqual(saved('selection').counts,[0,0,229,229,229])
const full=start(),cut=start({active:0})
assert.deepEqual(full.H.ptr,cut.H.ptr)
assert.deepEqual(full.H.j,cut.H.j)
let changes=0
for(let i=0;i<full.length;i++)for(let k=full.H.ptr[i];k<full.H.ptr[i+1];k++){
  const j=full.H.j[k]
  if(full.H.v[k]===cut.H.v[k])continue
  assert(i!==j&&i%134>=128&&j%134>=128&&i>=268&&Math.floor(i/134)===Math.floor(j/134))
  assert.equal(cut.H.v[k],0)
  changes++
}
assert.equal(changes,72)
for(const r of T){
  const delta=r.combined
  for(let i=0;i<5;i++)for(let j=0;j<4;j++){
    const a=k=>r.cases[k][i][j]
    assert(Math.abs(delta[i][j]-a(7)+a(0))<1e-14)
    if(r.cells===5){
      assert(Math.abs(delta[i][j]-saved('probes').rows[i].samples[j].acc)<3e-8)
      assert(Math.abs(a(7)-a(6)-a(5)-a(3)+a(4)+a(2)+a(1)-a(0)-r.interaction[i][j])<1e-14)
    }
  }
  assert(delta[1][0]>0&&delta[2][0]<0)
}
for(const r of saved('hybrid').samples){
  const a=Math.cos(r.gi*r.t)**2,b=Math.cos(r.gt*r.t)**2
  assert(Math.abs(a**19*b**2/r.detPower-1)<1e-10)
  assert(Math.abs(r.speeds[1]/r.speeds[2]-17/13)<1e-12)
}
assert(H.candidates.length===30&&H.candidates.every(r=>r.maximum>.995))
assert(H.multiplicities.every(row=>row[3]<=row[4]))
assert(Math.abs(H.native[0].B[0]-Math.sin(2)**2)<1e-12)
assert(saved('depth').rows.every(r=>r.moments[0].partner==='0'&&r.moments[2].partner!=='0'))
for(let i=0;i<2;i++){
  assert(Math.abs(A.active.timeMean[i]-saved('native').active.timeMean[i])<1e-12)
  assert(Math.abs(A.active.timeMean[i]/A.disabled.timeMean[i]-1)<.02)
  assert(Math.abs(A.active.timeMean[i]/saved('aqual147').active.timeMean[i]-1)<.002)
}
const late=saved('late'),early=saved('circuits')
assert(early[0].walk===0&&early[3].walk===32&&late.every(r=>r.walk>0))
assert(Math.abs(early[3].first-late[2].first)<.02)
if(process.argv.includes('--tracks')){
  for(const k of ['selection','closure','clock','probes','circuits']){
    const got=require('./'+k+'35').run()
    assert.deepEqual(JSON.parse(JSON.stringify(got)),saved(k))
  }
  assert.deepEqual(late,require('./circuits35').longRuns())
}
console.log('PASS Study 35 · resolved paths, reciprocal cuts, clocks, probe responses, exterior cuts and Schur controls')
