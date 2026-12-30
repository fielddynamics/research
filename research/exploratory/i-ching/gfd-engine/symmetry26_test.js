// Independent evolution of the five equal-power launches in symmetry26.py.
const {Engine}=require('./engine')
const assert=require('node:assert/strict')
const expected=[
  [.924360345,.923363394,.923363394,.923363394,.923612634],
  [.256698577,.153847905,.153847905,.153847905,.179794685],
  [.274917258,.162857018,.162857018,.162857018,.190287776]
]
let worst=0
for(let k=0;k<5;k++){
  const e=new Engine({mode:'fine',count:1,g:1,seed:'transfer'})
  e.x.fill(0); e.y.fill(0)
  if(k<4)e.x[128+k]=1
  else e.x.fill(.5,128)
  e.reference=e.measure()
  e.initial=e.snapshot()
  for(const [i,t] of [.1,.5,1].entries()){
    e.step(t-e.time)
    const m=e.measure()
    assert(Math.abs(m.norm-1)<1e-8 && Math.abs(m.energy)<1e-8)
    let power=0
    for(let j=128;j<132;j++)power+=e.x[j]**2+e.y[j]**2
    const diff=Math.abs(power-expected[i][k])
    assert(diff<2e-8)
    worst=Math.max(worst,diff)
  }
}
console.log('PASS. 15 Origin power values vs rounded Python results. Maximum difference',worst)
