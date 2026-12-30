'use strict'
const assert=require('node:assert/strict')
const o=require('./observe30'),{Engine}=require('./engine')
function close(a,b,tol=1e-10){assert(Math.abs(a-b)<tol,a+' != '+b)}
const tri=require('./tri30').metadata(),throat=require('./throat30').metadata(),core=require('./origin30').metadata()
assert.equal(throat.rows.length,9)
for(const [seed,i] of [['base',0],['off',1]]){
  const e=o.launch(seed),rows=[...o.watch(e,400,.01)]
  const r=rows[100],ref=(i?core.adjacent:core.central).rows.find(r=>Math.abs(r.time-1)<1e-8)
  close(r.scalar,ref.scalar);close(r.vector,ref.vector);close(r.originSpin,Math.hypot(...ref.spin))
  if(!i){
    const s=rows[328]
    assert.deepEqual([s.positive,s.negative,s.winding],[3,3,2])
    close(s.minFlow,.017562336636)
    close(s.loopA,0);close(s.loopB,0)
    assert.deepEqual(tri.native.focusRun,[2.90,4.32])
  }
  for(const m of rows){
    assert(m.polarization<=m.power+1e-10 && m.originSpin<=m.vector+1e-10)
    close(m.power,6);close(m.energy,rows[0].energy)
  }
  const before=e.snapshot(),a=o.read(e)
  assert.deepEqual(before,e.snapshot())
  const back=Engine.from(before),next=Engine.from(before)
  back.step(-1e-6);next.step(1e-6)
  const b=o.read(back),c=o.read(next)
  close((c.scalar+c.vector-b.scalar-b.vector)/2e-6,a.AtoOrigin-a.OriginToB,1e-7)
  const conj=Engine.from(before)
  conj.y=conj.y.map(v=>-v)
  const f=o.read(conj)
  for(const k of ['originX','originY','originZ','loopA','loopB','AtoOrigin','OriginToB'])close(a[k],-f[k])
  close(a.polarization,f.polarization)
}
const pair=o.launch('base',2)
pair.step(1)
assert(o.read(pair).outside>0)
const steady=o.read(o.launch('whirl',1,0))
close(steady.shapeSpeed,0)
assert(Math.abs(steady.loopB)>.1)
assert.throws(()=>o.read(new Engine({mode:'return'})))
console.log('PASS 68 polygons, nine interface controls, Origin, conservation, time-step, conjugation, passive read and pair')
