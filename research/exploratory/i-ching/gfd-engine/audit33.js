'use strict'
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict')
const lab=require('./time33'),w=require('./walk32')
const write=process.argv.includes('--write')
function save(file,text){
  const location=path.join(__dirname,file)
  if(write)fs.writeFileSync(location,text)
  else assert(fs.readFileSync(location,'utf8')===text,file+' changed from the archived run')
}
const reports={}
for(const name of ['formation','phase','registration','clocks','spatial','acceleration']){
  const result=require('./'+name+'33').run()
  reports[name]=result
  save('data33/'+name+'.json',JSON.stringify(result,null,2)+'\n')
  console.log('PASS',name)
}
const {formation,phase,registration,clocks,spatial,acceleration}=reports
const near=(a,b,t=1e-10)=>assert(Math.abs(a-b)<t,a+' differs from '+b)
for(const r of formation.rows){
  const {rows,lock,hits}=lab.scan(r)
  const p=phase.find(a=>a.mask===r.mask&&a.tile===r.tile&&a.model===r.model&&!a.parity)
  assert.equal(hits,r.hits)
  const rms=Math.sqrt(rows.reduce((acc,v)=>acc+v.cycle**2,0)/400)
  near(rms,r.cycleRMS)
  if(p){near(p.lock,lock);near(p.cycleRms,rms)}
  if(r.tile===6&&r.model==='corner')save('data33/A012-mask'+r.mask+'.csv',lab.csv(rows))
}
for(const r of clocks.registration){
  const target=registration.rows.find(a=>a.tile===6&&a.amplitude===r.amplitude&&a.g===1&&a.model===r.model)
  near(r.arrival,target.arrival,.001);near(r.coreTurn,target.coreTurn,.001)
}
assert.equal(spatial.isolatedHits,lab.scan().hits)
const atlas=require('./circulation').pascal()
for(const [i,a] of w.atlas.entries()){
  assert(a.sign===atlas[i].sign&&a.tile===atlas[i].tile)
  assert.equal(!!a.sign,atlas[i].weight===105)
}
const bench=acceleration.prediction.map((p,i)=>{
  near(spatial.rows[0].samples[i].inward[0],p.inward)
  return [p.t,p.inward,...[1,6].map(tile=>acceleration.rows.find(r=>r.tile===tile&&r.t===p.t).acc)]
})
save('bench33.js','const Bench33='+JSON.stringify(bench)+'\n')
console.log('PASS 64 Pascal addresses, live replay, loop, phase, rate, timing and gradient cross-checks')
