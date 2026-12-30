'use strict'
const assert=require('node:assert/strict')
const c=require('./core31'),o=require('./observe31'),closure=require('./closure29'),{dot}=require('./engine')
const near=(a,b,tol=1e-10)=>assert(Math.abs(a-b)<tol,a+' vs '+b)
for(const [idx,model] of c.models.entries())for(const g of [0,1]){
  const e=c.launch('off',1,g,model)
  e.step(1)
  const r=o.read(e)
  const table=[[.06084244249424545,.06084244249424545,.05983945749714101,.20895246381135998],
    [.2384274987467843,.2384274987467843,.18158631225421612,.1940073009162143]]
  near(r.corePower,table[g][idx])
  near(r.dark,model==='corner'?(g?.019024837142407533:.14911300631421817):0)
  const original=e.snapshot(),other=c.restore(original)
  assert.deepEqual(original,other.snapshot())
  const a=closure.inspect(e)
  near(a.defect,a.grades.reduce((s,v)=>s+v))
  assert.deepEqual(original,e.snapshot())
  e.step(1e-6);other.step(-1e-6)
  near((o.read(e).corePower-o.read(other).corePower)/2e-6,r.AtoOrigin-r.OriginToB,1e-7)
}
for(const model of c.models.slice(1))for(const count of [1,2,5,17]){
  const e=c.launch('off',count,1,model)
  assert.equal(e.length,134*count)
  const steps=count>2?1:25
  const f=c.launch('off',count,1,'native')
  for(let n=0;n<steps;n++){
    e.step(.025);f.step(.025)
    const r=o.read(e)
    near(r.power,6);near(r.energy,e.reference.energy)
    if(model==='oct')near(r.cycle,r.originSpin/2)
    if(model==='lift'){
      for(const k of ['x','y'])for(let t=0;t<count;t++){
        for(let i=0;i<128;i++)near(e[k][t*134+i],f[k][t*132+i])
        c.project(e[k].slice(t*134+128,t*134+134)).forEach((v,i)=>near(v,f[k][t*132+128+i]))
      }
    }
  }
  e.step(-steps*.025)
  near(Math.hypot(...e.y),0)
}
const bad=c.launch('off',1,1,'oct').snapshot()
assert.throws(()=>c.restore({...bad,model:'native'}))
assert.throws(()=>c.restore({...bad,x:[1]}))
assert.throws(()=>c.restore({...bad,version:2}))
const flow=o.bonds.map((_,i)=>Math.cos(i))
const {cycle,gradient}=o.split(flow)
near(dot(cycle,gradient),0)
for(let j=0;j<6;j++)near(cycle.reduce((s,v,i)=>s+v*((o.bonds[i][0]===j)-(o.bonds[i][1]===j)),0),0)
console.log('PASS core variants, projection, time reversal, continuity, snapshots, links and cycle projection')

const states=require('./stationary31')
for(const model of ['oct','corner'])for(const s of states[model]){
  const e=c.restore({...c.launch('off',2,1,model).snapshot(),...s})
  for(const dt of [0,1,1]){
    e.step(dt)
    const a=o.read(e)
    near(a.shapeSpeed,0);near(a.power,1)
    assert(a.cycle>.1)
  }
}
for(const model of ['oct','corner']){
  const original=c.launch('transfer',2,1,model),swap=c.launch('swap',2,1,model)
  for(let i=0;i<128;i++)near(original.x[i]**2,swap.x[i]**2)
  original.step(1);swap.step(1)
  const a=o.read(original),b=o.read(swap)
  near(a.corePower,0);near(a.receiverCycle,0);near(a.outside,.241519,1e-6)
  near(b.receiverCycle,model==='oct'?0:.00009207,1e-8)
}
console.log('PASS four stored circulating fields and linked sign-swap comparison')

for(const model of c.models){
  for(const [tile,sign,want] of [[0,1,2],[0,-1,0],[1,-1,.5]]){
    const e=c.launch('off',1,1,model)
    e.x.fill(0)
    e.x[tile]=Math.SQRT1_2;e.x[tile+1]=sign*Math.SQRT1_2
    const extra=model==='corner'?(tile?.5:1/6):0
    near(o.read(e).drive,(tile?0:want)+extra)
  }
}
console.log('PASS identical occupancy, phase-sensitive drive and corner discriminator')
