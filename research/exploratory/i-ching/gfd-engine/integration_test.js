'use strict'
const assert=require('node:assert/strict')
const fs=require('node:fs'),os=require('node:os'),path=require('node:path')
const {spawnSync}=require('node:child_process')
const {Engine}=require('./engine')
const D=require('./diagnostics'),T=require('./timeline')
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'gfd-cli-'))
function run(...args){
  const result=spawnSync(process.execPath,[path.join(__dirname,'simulate.js'),...args],{cwd:tmp,encoding:'utf8'})
  if(result.error)throw result.error
  return result
}
const execute=(...args)=>{
  const r=run(...args)
  assert.equal(r.status,0,r.stderr)
  return r.stdout
}
function save(x){fs.writeFileSync(path.join(tmp,'input.json'),JSON.stringify(x));return 'input.json'}
try{
  const results=JSON.parse(execute('--check'))
  assert.equal(results.length,10)
  for(const result of results)assert.ok(result.passed,JSON.stringify(result))
  for(const config of [{mode:'return'},{mode:'coarse',count:2},{count:5,g:1,omega:.5,phase:23}]){
    const csv=execute(save({config,interval:.02,samples:2})).trim().split('\n')
    const e=new Engine(config)
    assert.equal(csv.length,4)
    assert.equal(csv[0],D.header(e).join(','))
    for(const line of csv.slice(1)){
      const m=e.measure(),p=D.record(e,m)
      assert.equal(D.row(p).length,D.header(e).length)
      assert.equal(line,D.row(p).join(','))
      if(config.mode)assert.deepEqual(line.split(',').slice(6,12),Array(6).fill(''))
      assert.ok(Math.abs(T.values(p,'power').reduce((s,x)=>s+x)-100)<1e-10)
      e.step(.02)
      assert.notDeepEqual(e.x,p.x)
    }
  }
  const pair=new Engine({count:2,port:3,seed:'bridge'})
  pair.step(.5)
  const rows=D.links(pair).slice(1)
  assert.equal(rows.length,256)
  assert.equal(rows.filter(row=>row[8]>0).length,49)
  assert.ok(Math.abs(rows.reduce((s,r)=>s+r[11],0)-pair.measure().flux[0])<1e-14)
  const e=new Engine({mode:'fine',seed:'transfer'})
  e.step(.3)
  const snap=e.snapshot(),raw=execute(save(snap)).trim().split('\n')
  assert.equal(raw[1],D.row(D.observe(e,e.measure())).join(','))
  const file=save({snapshot:snap,samples:3,interval:.2})
  execute(file,'saved.json')
  for(let i=0;i<3;i++)e.step(.2)
  const saved=()=>JSON.parse(fs.readFileSync(path.join(tmp,'saved.json'),'utf8'))
  assert.deepEqual(saved(),e.snapshot())
  assert.notEqual(run(file,'saved.json').status,0)
  assert.deepEqual(saved(),e.snapshot())
  for(const bad of [{snapshot:null},{snapshot:snap,config:{}},{interval:'0.1'},{sampels:5},null,[],
      {samples:-1},{...snap,version:0},{config:snap.config,x:snap.x,y:snap.y}]){
    assert.notEqual(run(save(bad)).status,0)
  }
  console.log('PASS ten built-in checks, CLI samples, direct resume, output protection and invalid inputs')
}finally{fs.rmSync(tmp,{recursive:true,force:true})}
const points=[.2,.25,.8,1.2].map(time=>({time}))
assert.deepEqual([-1,50,54,95,143,999].map(x=>T.pick(points,x,157)),[0,0,1,2,3,3])
const cluster=new Engine({count:17,seed:'origin'})
cluster.step(.9)
const m=cluster.measure(),p=D.record(cluster,m)
const expected=m.flux.reduce((s,f,i)=>s+f*(+(cluster.cells.bonds[i][0]===0)-(cluster.cells.bonds[i][1]===0)),0)
assert.equal(T.values(p,'flux')[0],expected)
assert.equal(D.withinLimits(m,cluster.reference),true)
for(const edit of [{norm:1.01},{energy:1},{energy:NaN},{norm:0}]){
  assert.equal(D.withinLimits({...m,...edit},cluster.reference),false)
}
console.log('PASS state copies, history selection, cell-0 flux and conservation guards')
