const assert=require('node:assert/strict'),d=require('./child24_data'),p=require('./child24'),tree=require('./tree21')
let worst=0,n=0
function check(e,q){
  function near(u,v){
    const delta=Math.abs(u-v)
    assert(delta<2e-7,[e.time,u,v])
    worst=Math.max(worst,delta);n++
  }
  for(const [i,t] of d.t.entries()){
    if(i)e.step(.05)
    const m=e.measure()
    near(m.time,t);near(m.norm,e.reference.norm);near(m.energy,q.energy??e.reference.energy)
    for(const [k,v] of Object.entries(p.read(e)))near(v,q[k][i])
    if(q===d.resolved){
      const c=Math.cos(t*d.frequency),s=Math.sin(t*d.frequency)
      for(let j=0;j<132;j++){
        near(e.x[j],c*q.x[j]+s*q.y[j])
        near(e.y[j],c*q.y[j]-s*q.x[j])
      }
    }
  }
}
assert.throws(()=>p.launch('other'))
for(const key of ['resolved','uniform','mirror'])check(p.launch(key),d[key])
check(p.launch('resolved',1),d.star)
check(p.launch('resolved',2),d.tree)
for(const w of process.argv.includes('--full')?d.words.keys():[1,2,5,7])check(tree.launch(w),d.words[w])
console.log(n,'scalar comparisons, max absolute difference',worst)
