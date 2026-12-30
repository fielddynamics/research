'use strict'
const assert=require('node:assert/strict'),a=require('./action')
const close=(x,y,tol=1e-9)=>assert.ok(Math.abs(x-y)<tol,x+' != '+y)
// Replay the actual browser modules with no source of angles or sign table.
const vm=require('node:vm'),fs=require('node:fs')
const restricted=Object.create(Math)
for(const key of ['PI','sin','cos','tan','asin','acos','atan','atan2'])
  Object.defineProperty(restricted,key,{get(){throw Error('Unexpected angle input '+key)}})
const ctx=vm.createContext({Math:restricted,Circulation:{pascal:()=>[]}})
for(const file of ['engine.js','action.js'])
  vm.runInContext(fs.readFileSync(require.resolve('./'+file),'utf8'),ctx)
const blind=vm.runInContext('Action.recover()',ctx)
const measured=vm.runInContext('Action.trip().length',ctx)
const mode=a.recover()
assert.equal(blind.agreement,0)
assert.deepEqual(Array.from(blind.profile),mode.profile)
console.log('Angles and sign table disabled, measured',measured)
close(measured,Math.PI)
assert.deepEqual(mode.ranks,[38,57,60,63])
assert.deepEqual([mode.diagonal,mode.coupling,mode.size,mode.agreement],[3,-2,24,24])
const rows=require('./circulation').pascal()
const orientation=mode.profile[rows.find(r=>r.sign===1).tile]
for(const r of rows){
  close(mode.profile[r.tile],orientation*r.sign)
  assert.equal(!!mode.profile[r.tile],r.weight===105)
}
const fit=a.family()
for(let j=0;j<=100;j++){
  const p=j/100,r=fit(p)
  close(r.swing,2*Math.sqrt(p*(1-p)))
  close(r.length,Math.PI*r.swing)
  close(r.energy,6*(1+4*p))
  if(p===0||p===1){assert.equal(r.perSquared,null);assert.equal(r.perSwing,null)}
  else {close(r.perSwing,Math.PI);close(r.perSquared,Math.PI/r.swing)}
}
for(const [g,E,L,S,angle] of [
  [0,-55.5802231005,Math.PI,0,Math.PI],
  [1,-55.1036652969,3.143839456042,3.191654690,3.31873436],
  [2,-54.65136379848,3.150737777197,6.435581214,3.497568126]]){
  const {last,trace,e}=a.relax(g)
  close(last.energy,E);close(last.norm,6);close(last.speed,0);close(last.signed,0)
  assert.ok(trace.every((m,i)=>!i||m.energy<=trace[i-1].energy+1e-11))
  e.step(.13)
  close(a.inspect(e).speed,0)
  const r=a.trip(g,512)
  close(r.transfer,1);close(r.fidelity,1);close(r.length,L);close(r.action,S,1e-8)
  close(r.holonomy[0],Math.cos(angle),1e-8);close(r.holonomy[1],Math.sin(angle),1e-8)
  close(r.end,2*r.T)
  close(r.length,a.trip(g,128).length,2e-8)
  console.log({g,energy:last.energy,action:r.action,length:r.length,transferTime:r.T,holonomy:r.holonomy})
}
const equal=a.routes([1,1,1])
assert.equal(new Set(equal.map(x=>x.constant+x.slope)).size,1)
const paths=a.routes()
for(const [s,w] of [[-1,'1236'],[.25,'2135'],[.55,'4153'],[1,'1456']]){
  const rank=paths.map(r=>[r.constant+r.slope*s,r.name]).sort((a,b)=>b[0]-a[0])
  assert.equal(rank[0][1],w)
}
assert.throws(()=>fit(-1));assert.throws(()=>a.trip(0,7))
console.log('Action, ray length, ground, Pascal match, six route controls passed')
