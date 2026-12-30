'use strict'
const assert=require('node:assert/strict'),s=require('./source')
const near=(a,b,t=1e-9)=>assert.ok(Math.abs(a-b)<t,a+' vs '+b)
for(const law of ['resolved','uniform']){
  const rows=s.atlas(law),scale=rows[10].gamma
  near(scale,law==='resolved'?.0389934401952:.04034930,1e-8)
  assert.equal(rows.filter(r=>Math.abs(r.gamma)>1e-10).length,24)
  for(const r of rows){
    near(r.energy,3); near(r.power,1); near(r.initial,0)
    near(r.gamma,r.sign*scale); near(r.curvature,-8*r.sign/Math.sqrt(24))
    assert.equal(r.origin>1e-8,r.sign!==0)
    if(!(r.mask&(r.mask-1)))near(r.gamma,0)
  }
}
near(s.gate('nuclear').parent,.25); near(s.gate('king').parent,7/48)
for(let j=1;j<=7;j++){
  const r=s.mark(j)
  assert.deepEqual([r.dim,r.even,r.trace,r.shellDim,r.shellTrace],[21,17,13,8,j===7?0:4])
}
const standing=s.readVortex(0)
assert(standing.variance>1e-8)
for(const h of [-1,-.6,0,.8,1]){
  const r=s.readVortex(h)
  for(const key of ['energy','sideMean','intensity'])near(r[key],standing[key])
  near(r.variance/standing.variance,1-h*h)
  near(r.current,.13028519207958*h)
  ;[64,16,4,1].forEach((n,i)=>near(s.project(s.vortex(h),n).visible,[1,.8096387766239461,0,0][i]))
}
for(const g of [0,1]){
  const [a,b]=s.hidden(g)
  near(a[0].power,b[0].power)
  if(g)assert(Math.abs(a[1].power-b[1].power)>.00005)
  else a.forEach((r,i)=>near(r.power,b[i].power))
  const base=s.cluster(0,g).at(-1),p=s.cluster(10,g).at(-1),n=s.cluster(12,g).at(-1)
  assert(base.transverse>1e-8);near(base.radial,0);near(base.maxScalar,0)
  for(const k of ['sr','si','pr','pi'])near(p[k],-n[k],1e-11)
  near(p.scalarMean,g?4.90335656e-5:5.29821764e-5,1e-11)
  near(p.radialMean,g?7.56649642e-5:7.89859477e-5,1e-11)
  const single=s.cluster(8,g).at(-1)
  near(single.scalarMean,0);assert(single.scalar>1e-8)
  for(const phase of [0,1.17]){
    const r=s.differential({g,phase})
    for(const q of r){near(q.norm,1,2e-8);near(q.emitted,0,1e-13);assert(q.shift>=q.floor-1e-12)}
    near(r.at(-1).lag,g?.12241189847:0,2e-8)
    near(r.at(-1).fraction,g?.99083705941:1,2e-8)
  }
}
const T=Math.PI/2,g=.001
for(const m of [.2,Math.sqrt(1/8),.45]){
  const a=m*Math.SQRT2,w=s.ground('uniform').sigma.slice(0,2).reduce((x,y)=>x+y)
  near(s.shift(m,1).shift,w*((1+Math.asin(a)/T)/Math.sqrt(1-a*a)-1),1e-6)
  near(s.shift(m,.001).delta/1e-6,s.shift(m,0).quadratic,1e-8)
  for(const D of [0,.5,1]){
    const odd=(1-Math.sqrt(1-D*D))/2
    const q=s.differential({law:'uniform',g,m,odd,duration:T,steps:12,eps:1e-6}).at(-1)
    near(q.lag/(g*T),s.shift(m,D).shift,3e-5)
  }
}
near(s.shift(1/3,0).quadratic,0)
assert(s.shift(Math.sqrt(1/8),.1).delta>0&&s.shift(Math.sqrt(1/8),1).delta<0)
console.log('PASS masks, shell propagation, vortex controls, coarse records, probe phase, weak-contact reversal and rank counts')
