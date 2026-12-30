// Physical pins and mid-course projections on isolated copies of the periodic engine.
const Det28=(()=>{
  'use strict'
  const node=typeof module!=='undefined',mass=node?require('./mass'):Mass
  const {q}=node?require('./transmission27_data'):TransmissionData27
  const dot=(a,b,offset)=>a.reduce((v,u,j)=>v+u*b[offset+j],0)
  const coeff=(e,off)=>q.map(w=>[dot(w,e.x,off),dot(w,e.y,off)])
  const power=z=>z.reduce((s,[x,y])=>s+x*x+y*y,0)
  function launch(e,v){
    e.time=0;e.x.fill(0);e.y.fill(0);e.x.set(v,64)
  }
  function returns(t=1){
    const e=mass.periodic('resolved',1,0)
    return q.map(v=>{
      launch(e,v)
      e.step(t)
      const c=coeff(e,132)
      e.step(t)
      const free=coeff(e,64)
      e.time=t;e.x.fill(0);e.y.fill(0)
      c.forEach(([a,b],i)=>q[i].forEach((u,j)=>{e.x[132+j]+=u*a;e.y[132+j]+=u*b}))
      e.step(t)
      const mid=coeff(e,64)
      const rest=free.map(([x,y],i)=>[x-mid[i][0],y-mid[i][1]])
      return {free:power(free),watched:power(mid),bypass:power(rest)}
    })
  }
  function pin(index){
    const e=mass.periodic('resolved',1,0),w=q[index],mul=e.multiply.bind(e)
    if(w){
      function project(a){
        const d=dot(w,a,64)
        for(let j=0;j<64;j++)a[64+j]-=d*w[j]
      }
      // PH restricted to the range of P gives the exact PHP generator there.
      e.multiply=(a,b,x,y)=>{mul(a,b,x,y);project(x);project(y)}
    }
    let projected=0,remote=0,origin=0,current=0
    const a=new Float64Array(e.length),b=a.slice()
    for(const v of q){
      if(v===w)continue
      launch(e,v)
      e.step(1)
      if(w&&(Math.abs(dot(w,e.x,64))+Math.abs(dot(w,e.y,64))>1e-12))throw Error('Pin leakage')
      projected+=power(coeff(e,132))
      mul(e.x,e.y,a,b)
      for(let i=132;i<264;i++){
        const p=e.x[i]**2+e.y[i]**2
        remote+=p
        if(i>=260)origin+=p
        current+=2*(e.x[i]*b[i]-e.y[i]*a[i])
      }
    }
    return {projected:projected/21,remote:remote/21,current:current/21,origin:origin/21}
  }
  return {returns,pin}
})()
if(typeof module!=='undefined')module.exports=Det28
