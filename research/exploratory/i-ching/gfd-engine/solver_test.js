'use strict'
const {Engine}=require('./engine')
const assert=require('node:assert/strict')
const error=(a,b)=>Math.max(...a.x.map((v,i)=>Math.hypot(v-b.x[i],a.y[i]-b.y[i])))
function bound(name,value,tol){
  assert.ok(Number.isFinite(value)&&Math.abs(value)<tol,name+' '+value)
  console.log('PASS',name,Math.abs(value))
}
function drift(e,tol){
  const m=e.measure()
  bound('norm drift',m.norm-e.reference.norm,tol)
  bound('energy drift',m.energy-e.reference.energy,tol)
}
function stressed(scale){
  const s=new Engine({g:1,seed:'opposite',phase:37}).snapshot()
  for(const k of ['x','y'])s[k]=s[k].map(x=>scale*x)
  return Engine.from(s)
}

// Independent SciPy DOP853 samples from compare.py at t=2, zero-based indices.
const reference=[
  [6,-.014089053414503507,-.2051448485520658],
  [15,.11863148018754162,.041437705279701816],
  [70,-.10144911493300468,.4545076038392207],
  [73,.2012952130806065,.16316019480198088]
]
const pulse=new Engine({omega:1,g:1})
pulse.step(2)
bound('DOP853 sample error',Math.max(...reference.map(([k,x,y])=>Math.hypot(x-pulse.x[k],y-pulse.y[k]))),1e-10)
drift(pulse,1e-10)
const resumed=Engine.from(JSON.parse(JSON.stringify(pulse.snapshot())))
resumed.step(-2)
pulse.step(-2)
assert.deepEqual(resumed.snapshot(),pulse.snapshot())
console.log('PASS nonlinear checkpoint resumes the same trajectory')
bound('nonlinear reversal',error(pulse,pulse.initial),1e-10)

const near=stressed(1.8),fine=Engine.from(near.snapshot())
near.step(.1)
for(let i=0;i<100;i++)fine.step(.001)
assert.ok(near.measure().maxR>.98&&near.measure().maxR<1)
drift(near,1e-8)
bound('near capacity subdivision error',error(near,fine),1e-9)
near.step(-.1)
bound('near capacity reversal',error(near,near.initial),1e-9)
const limited=stressed(1.98)
assert.throws(()=>limited.step(.1),/Capacity/)
assert.deepEqual(limited.snapshot(),limited.initial)
console.log('PASS unresolved near-capacity trajectory rolls back')

for(const g of [0,1]){
  const e=new Engine({count:17,omega:g,g,bias:.125})
  const t=performance.now()
  for(let i=0;i<10;i++)e.step(.1)
  console.log('17 cells, g = omega =',g,'ms per 0.1 step',((performance.now()-t)/10).toFixed(2))
  drift(e,1e-10)
  e.step(-1)
  bound('17-cell reversal',error(e,e.initial),1e-10)
}
const extreme=new Engine({omega:3,g:2,kappa:3,count:2,bias:.5,phase:180,seed:'opposite'})
extreme.step(Math.PI)
drift(extreme,1e-8)
extreme.step(-Math.PI)
bound('two-cell reversal at maximum settings',error(extreme,extreme.initial),1e-8)

for(const c of [null,[],{typo:1},{omega:'1'},{g:-1},{count:3},{seed:'corner',bias:.1},
  {mode:'return',seed:'tile'},{mode:'return',seed:'pulse'},{mode:'coarse',seed:'opposite',bias:.1}]){
  assert.throws(()=>new Engine(c))
}
const corner=new Engine({mode:'return'})
assert.equal(corner.config.seed,'corner')
assert.equal(corner.x[7],1)
const old=corner.snapshot()
old.config.seed='pulse';old.version=1;delete old.config.interface;delete old.config.port
assert.deepEqual(Engine.from(old).snapshot(),corner.snapshot())
const snap=stressed(1.8).snapshot(),x=snap.x.slice()
delete x[2]
for(const edit of [{version:3},{time:Infinity},{time:1e99},{x},{x:snap.x.map(()=>NaN)},
  {x:snap.x.map(()=>2)},{config:undefined},{x:snap.x.map(()=>0),y:snap.y.map(()=>0)}]){
  assert.throws(()=>Engine.from({...snap,...edit}))
}
for(const dt of [NaN,Infinity,1001,'0.1'])assert.throws(()=>corner.step(dt))
assert.deepEqual(corner.snapshot(),corner.initial)
console.log('PASS malformed configurations, snapshots and durations rejected, legacy return restored')
