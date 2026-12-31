// Reuse the actual Study 31 integrator, contact law, and signed bond current.
const {launch} = require('../../gfd-engine/core31')
const order = [0,5,1,3,2,4]
const tests = JSON.parse(require('fs').readFileSync(0,'utf8'))
const out = {}
for (const [name, [x,y]] of Object.entries(tests)) {
  const e=launch('base',1,1,'corner')
  e.x.set(x); e.y.set(y)
  const initial = e.measure(), rows=[]
  for (let n=0;n<=400;n++) {
    if (n) e.step(.025)
    const {norm,energy}=e.measure()
    const sums = [1,2].map(s=>order.reduce((v,a,i)=>
        v+e.current(128+a,128+order[(i+s)%6]),0))
    const flow = [0,0]
    for(let j=128;j<134;j++)for(let k=e.H.ptr[j];k<e.H.ptr[j+1];k++){
      const i=e.H.j[k]
      if(i<128)flow[i>>6]+=e.current(i,j,e.H.v[k])
    }
    rows.push([e.time,norm-initial.norm,energy-initial.energy,...sums,
              ...order.map(j=>e.x[128+j]),...order.map(j=>e.y[128+j]),...flow])
  }
  out[name]=rows
}
console.log(JSON.stringify(out))
