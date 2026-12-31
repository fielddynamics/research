// Study 35. Equal-phase orbit, opposite Pascal orientations, full five-cell field.
'use strict'
const assert=require('node:assert/strict')
const s=require('./sectors34'),w=require('./walk32')
const {faces}=require('./time33')
const R=[2,0,1,5,3,4],mirror=[0,2,1,3,5,4]
const port=[1,4,2,3]
const setup=(tile=6,g=1)=>s.start({mode:'zero',count:5,tile,g})
function apply(e,q){
  const a=new Float64Array(q.length),{v,j,ptr}=e.H
  for(let i=0;i<q.length;i++)for(let p=ptr[i];p<ptr[i+1];p++)a[i]+=v[p]*q[j[p]]
  return a
}
function signs(J,d=1e-8){
  const signs={}
  faces.forEach((f,m)=>{
    const j=f.map((i,k)=>J(i,f[(k+1)%3]))
    if(Math.min(...j)>d)signs[m]=1
    if(Math.max(...j)<-d)signs[m]=-1
  })
  return signs
}
function leading(){
  const e=setup(),x=e.x,a=x[6],y=apply(e,x),A=apply(e,y),B=apply(e,A),off=396
  const link=[...y.slice(268,396)].map(v=>Math.round(v*9/a))
  assert.deepEqual(link.flatMap((n,k)=>n?[[k,n]]:[]),[[20,-1],[100,-6],[102,-1]])
  for(let i=0;i<128;i++)assert(Math.abs(y[i+268]-link[i]*a/9)<1e-14)
  assert(y.slice(off,off+6).every(v=>v===0))
  const coeff=(i,j)=>(B[off+i]*A[off+j]-A[off+i]*B[off+j])/12
  const facesAtOnset=signs(coeff,1e-10)
  assert.deepEqual(facesAtOnset,{0:-1,6:1})
  const t=1e-4
  let error=0
  for(const g of [0,1]){
    const field=setup(6,g)
    field.step(t)
    for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)if(j-i!==3)
      error=Math.max(error,Math.abs(field.current(off+i,off+j)/t**5-coeff(i,j)))
  }
  assert(error<1e-9,error)
  return {A:[...A.slice(off,off+6)],B:[...B.slice(off,off+6)],facesAtOnset,
    coefficients:faces.map(f=>f.map((i,k)=>coeff(i,f[(k+1)%3]))),t,error}
}
function run(){
  const e=setup(),b=setup(7),a=w.atlas.filter(v=>[6,11,13].includes(v.tile))
  assert(a.every(v=>v.sign===-1))
  assert(w.atlas.filter(v=>[7,9,14].includes(v.tile)).every(v=>v.sign===1))
  const counts=[0,0,0,0,0],events=faces.map(()=>[0,0])
  let first=null,error=0
  for(let k=1;k<=400;k++){
    e.step(.02);b.step(.02)
    for(let n=0;n<5;n++){
      const base=n*134+128
      const J=(i,j)=>e.current(base+i,base+j)
      const sig=signs(J)
      if(Object.keys(sig).length)counts[n]++
      if(n===2){
        if(first===null&&Object.keys(sig).length)first={t:k*.02,sig}
        for(const [f,d] of Object.entries(sig))events[f][d>0?1:0]++
      }
      const rn=n===0?0:port[n-1],mn=n<3?n:7-n
      for(let i=0;i<6;i++)for(const z of ['x','y'])
        error=Math.max(error,Math.abs(e[z][base+i]-e[z][rn*134+128+R[i]]),
          Math.abs(e[z][base+i]-b[z][mn*134+128+mirror[i]]))
    }
  }
  assert(error<1e-12,error)
  assert.deepEqual(counts,[0,0,229,229,229])
  assert.deepEqual(first,{t:.74,sig:{4:1,5:-1}})
  return {leading:leading(),first,counts,events,error}
}
module.exports={run}
if(require.main===module)console.log(JSON.stringify(run(),null,2))
