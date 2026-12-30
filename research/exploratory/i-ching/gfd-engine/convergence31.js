'use strict'
const fs=require('node:fs'),assert=require('node:assert/strict')
const c=require('./core31'),o=require('./observe31')
const dir=process.argv[2]||'../scratch/core31'
for(const seed of ['base','off'])for(const model of ['oct','corner']){
  const e=c.launch(seed,1,1,model)
  const [head,...rows]=fs.readFileSync(dir+'/'+model+'-'+seed+'.csv','utf8').trim().split('\n')
  const fields=head.split(',')
  assert.equal(rows.length,8001)
  let max=0,windingChanges=0,cycleChanges=0
  for(let i=0;i<rows.length;i++){
    if(i){e.step(.005);e.step(.005)}
    const r=o.read(e),a=rows[i].split(',').map(Number),get=k=>a[fields.indexOf(k)]
    for(const k of ['t','corePower','dark','cycle','gradient','drive','shapeSpeed','shell','medial','loopA','loopB'])max=Math.max(max,Math.abs(get(k)-r[k]))
    windingChanges+=Number(r.positive!==get('positive')||r.negative!==get('negative'))
    cycleChanges+=Number((r.cycle>1e-8)!==(get('cycle')>1e-8))
  }
  console.log({model,seed,max,windingChanges,cycleChanges})
  assert(max<1e-5&&cycleChanges===0)
}
