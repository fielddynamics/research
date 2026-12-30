'use strict'
const assert=require('node:assert/strict')
const {Engine,loop}=require('./engine')
const Fields=require('./fields')
const {linked,embed,compression,reduced,growth,crossing}=Fields.audit
function close(a,b,tol=1e-11){
  assert(Math.abs(a-b)<=tol,`${a} vs ${b}, tolerance ${tol}`)
}

// Exercise nontrivial complex links, including both directions, at all sites.
for(const phi of [0,.8,-Math.PI/2]){
  const {e,angle,holonomy}=linked(phi,'passive')
  close(holonomy,phi)
  close(e.current(64+loop[0],64+loop[1]),.5*Math.sin(phi))
  const base=phi===0?new Engine({seed:'pulse'}):linked(phi).e
  const turn=linked(phi+2*Math.PI).e,reverse=linked(-phi).e
  e.step(.65);base.step(.65);turn.step(.65);reverse.step(-.65)
  close(e.measure().energy,e.reference.energy)
  close(e.measure().norm,e.reference.norm)
  const r=new Float64Array(e.length),s=r.slice()
  e.multiply(e.x,e.y,r,s)
  for(let i=0;i<e.length;i++){
    const c=Math.cos(angle[i]),d=Math.sin(angle[i])
    close(e.x[i],c*base.x[i]-d*base.y[i])
    close(e.y[i],d*base.x[i]+c*base.y[i])
    close(turn.x[i],base.x[i]);close(turn.y[i],base.y[i])
    close(reverse.x[i],base.x[i]);close(reverse.y[i],-base.y[i])
    let out=0
    for(let j=0;j<e.length;j++){
      close(e.current(i,j),-e.current(j,i))
      out+=e.current(i,j)
    }
    close(2*(e.x[i]*s[i]-e.y[i]*r[i]),-out)
  }
}

// Unequal refinements of an interface have the same parent compression.
for(const kappa of [0,1.125,3])for(const law of ['resolved','uniform']){
  const coarse=new Engine({count:2,mode:'coarse',kappa})
  const fine=new Engine({count:2,interface:law,kappa})
  close(compression(fine,coarse),0)
  const seen=new Set()
  for(let i=0;i<coarse.length;i++){
    let norm=0
    for(const [p,w] of embed(i)){
      assert(!seen.has(p));seen.add(p)
      norm+=w*w
      close(fine.x[p],w*coarse.x[i])
    }
    close(norm,1)
  }
  assert.equal(seen.size,fine.length)
}

// Independently evolve all 132 coordinates and read the relative phase
// at the seven-mode crossing time. Compare to GFD64 clock reference data.
for(const omega of [0,1]){
  const sector=reduced(omega),t=crossing(sector,.5,4)
  close(growth(omega),[.4469872804599206,.5104895284016747][omega])
  close(t,[18.5866765,16.59902603][omega],2e-5)
  close(crossing(sector,.5,11),[29.43398324,26.01313678][omega],2e-5)
  close(crossing(sector,1/3,8),crossing(sector,1/3,8,.0025),1e-5)
  const e=new Engine({seed:'opposite',omega,g:1,phase:.001/16*180/Math.PI})
  e.step(t)
  let x=0,y=0,a=0,b=0
  for(let i=0;i<64;i++){
    const c=e.local.nodes[i].chi
    if(i<16){x+=c*e.x[i];y+=c*e.y[i]}
    else {a+=c*e.x[i];b+=c*e.y[i]}
  }
  close(Math.atan2(y*a-x*b,x*a+y*b),.001,1e-8)
}

const [pure,flux,sweep,detail,rates,...clocks]=[...Fields.gauge,...Fields.closure].map(test=>test.run())
for(const res of [pure,flux,sweep,detail,rates,...clocks]){
  assert.equal(res.stats.length,3)
  assert(res.x.every((x,i)=>Number.isFinite(x)&&(!i||x>res.x[i-1])))
  for(const {values} of res.series){
    assert.equal(values.length,res.x.length)
    assert(values.every(Number.isFinite))
  }
}
pure.series[0].values.forEach((v,i)=>close(v,pure.series[1].values[i]))
assert(Math.abs(pure.series[2].values[0])>.1)
close(flux.series[0].values[0],.5)
close(flux.series[1].values[0],-.5)
sweep.x.forEach((x,i)=>close(sweep.series[1].values[i],.5*Math.sin(x*Math.PI/180),1e-8))
close(Math.max(...detail.series[0].values),78.49,.01)
close(Math.max(...detail.series[1].values),102.88,.01)
for(const s of rates.series){
  close(s.values[0],0)
  assert(s.values[8]>0)
}
for(const c of clocks)for(const i of [0,1])close(c.series[i].values.at(-1),Math.log(2+i),.002)
console.log('Field probes, projection and clock checks passed.')
