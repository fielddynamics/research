'use strict'
const assert=require('node:assert/strict')
const {Engine}=require('./engine')
const M=require('./memory')
const R=require('./reduction')
const E=require('./effective')
const {quotientAudit}=require('./quotient')
const close=(a,b,tol=1e-10)=>assert(Math.abs(a-b)<tol,a+' vs '+b)
for(const cfg of [{g:.5},{omega:1},{kappa:0},{count:5},{mode:'coarse'},{mode:'return'}])
  assert.throws(()=>R.build(cfg))
assert.throws(()=>R.build({},'unknown'))
for(const [config,dimensions] of [[{},[36,41,43]],[{count:2,interface:'uniform'},[72,82,86]],[{count:2,port:3},[72,78,78]]]){
  const full=R.build(config)
  const e=new Engine({...config,seed:'vortex'})
  // Nonzero parent input and every independent dark coordinate in both quadratures.
  full.hiddenBasis().forEach(({v},j)=>{
    for(let i=0;i<v.length;i++){
      e.x[i]+=Math.cos(j+1)*v[i]
      e.y[i]+=Math.sin(7*j)*v[i]
    }
  })
  const z=full.encode(e),means=full.mean(z)
  const initial=full.decode(z)
  full.step(z,4.5);full.step(z,-4.5)
  close(M.error(initial,full.decode(z)),0)
  assert.throws(()=>full.step(z,Infinity))
  assert.throws(()=>full.encode({x:[0],y:[NaN]}))
  const trials=['parent','mean','instant'].map((target,i)=>{
    const bank=E.compact(config,8,.04,target)
    assert.equal(bank.dimension,dimensions[i])
    assert.throws(()=>bank.encode(new Engine({...config,seed:'tile'})),/detail/)
    assert.throws(()=>bank.solve(e),/launch/)
    const code=bank.encode(e)
    assert.equal(code.x.length,dimensions[i])
    return bank.solve(code)
  })
  for(let i=0;i<=8;i++){
    if(i)e.step(.04)
    for(const trial of trials)close(M.error(M.project(e),trial[i].p),0)
    for(let l=0;l<means.length;l++){
      close(trials[1][i].means[l],means[l])
      close(trials[2][i].loops[l],e.ring(l>>3,l>>2&1,l&3))
    }
  }
  console.log('PASS compact launch codes',dimensions,'parents, mean currents, transient currents, rejection and reversal')
}
const m=quotientAudit.model()
for(const energy of [1,5]){
  const w=quotientAudit.witness(m,1,energy)
  const r=E.compare(w.snapshot())
  close(r.diagnostics.parentError,0)
  close(r.diagnostics.meanError,0)
  close(r.diagnostics.loopError,0)
  assert(Math.max(...r.diagnostics.omissionErrors)>.3)
}
console.log('PASS both omitted Pascal signs recover transient current in general model')
