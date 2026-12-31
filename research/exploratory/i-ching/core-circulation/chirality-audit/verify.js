// From the engine root run node /path/to/verify.js
const assert=require('node:assert/strict')
const path=require('node:path'),fs=require('node:fs')
const {powers}=require(path.resolve('sectors34'))
const {launch}=require(path.resolve('core31'))
const rows=fs.readFileSync(path.join(__dirname,'real.csv'),'utf8').trim().split('\n').slice(1).map(row=>row.split(',').map(Number))
function check(tile,contact=1,delta=1e-4){
  const e=launch(tile,1,contact,'corner')
  for (let i=0;i<128;i++)e.x[i]=.4*e.local.nodes[i].chi
  const sign=e.local.nodes[tile].chi
  e.x[tile]-=delta*sign
  const scale=Math.sqrt(48)*.4/Math.hypot(...e.x)
  for(let i=0;i<128;i++)e.x[i]*=scale
  const initial=e.measure()
  let pos=0,neg=0,drift=0,err=0,peak=0
  for(let k=0;k<=3200;k++){
    if(k)e.step(.05)
    const currents=[128,131].flatMap(i=>[0,1,2].map(j=>e.current(i+j,i+(j+1)%3)))
    const lo=Math.min(...currents),hi=Math.max(...currents)
    pos+=lo>1e-8
    neg+=hi<-1e-8
    let core=0
    for(let i=128;i<134;i++)core+=e.x[i]**2+e.y[i]**2
    peak=Math.max(peak,core)
    if(tile===6&&contact&&delta===1e-4){
      const [fixed,m,p]=powers(e)
      let waist=0
      for(let i=131;i<134;i++)for(let j=128;j<131;j++)if(i-j!==3)waist+=e.current(i,j)
      const vals=[fixed+m+p,m+p,p-m,core,null,lo,hi,waist]
      vals.forEach((v,i)=>{if(v!==null)err=Math.max(err,Math.abs(v-rows[k][i]))})
    }
    if(k%20===0){
      const a=e.measure()
      drift=Math.max(drift,Math.abs(initial.energy-a.energy),Math.abs(initial.norm-a.norm))
    }
  }
  console.log(JSON.stringify({tile,sign,contact,delta,pos,neg,peak,drift,err}))
  assert(drift<1e-7&&err<1e-7)
  if(contact&&delta===1e-4)assert.deepEqual([pos,neg],sign===-1?[1859,444]:[444,1859])
  if(!contact)assert(peak<1e-8)
}
for(const j of [6,7,9,11,13,14])check(j)
check(6,0)
check(6,1,-1e-4)
