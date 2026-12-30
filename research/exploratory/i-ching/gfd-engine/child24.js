/* Reuse the native graph and integrator. Only the initial state is changed. */
const Child24=(()=>{
  'use strict'
  const node=typeof module!=='undefined',d=node?require('./child24_data'):ChildData24
  const range=node?require('./range_study'):RangeStudy
  const ring=[1,107,20,126]
  function launch(kind='resolved',depth=0){
    if(!['resolved','uniform','mirror'].includes(kind))throw Error('Unknown oscillator')
    const e=range.create(depth)
    for(const k of ['x','y']){
      e[k].fill(0)
      e[k].set(d[kind][k])
    }
    e.reference=e.measure()
    e.initial=e.snapshot()
    return e
  }
  function read({x,y,reference:{norm}}){
    let a=0,b=0,c=0,f=0,current=0,root=0,detail=0
    const u=d.resolved
    for(let i=0;i<132;i++){
      root+=x[i]**2+y[i]**2
      a+=u.x[i]*x[i]+u.y[i]*y[i]; b+=u.x[i]*y[i]-u.y[i]*x[i]
      c+=u.x[i]*x[i]-u.y[i]*y[i]; f+=u.x[i]*y[i]+u.y[i]*x[i]
    }
    for(const v of [x,y])for(let j=0;j<128;j+=4){
      const m=(v[j]+v[j+1]+v[j+2]+v[j+3])/4
      for(let i=j;i<j+4;i++)detail+=(v[i]-m)**2
    }
    ring.forEach((i,k)=>{
      const j=ring[(k+1)%4]
      current+=4*(x[i]*y[j]-y[i]*x[j])
    })
    return {current:current/norm,root:root/norm,detail:detail/norm,
      same:(a*a+b*b)/(norm*d.power),reverse:(c*c+f*f)/(norm*d.power)}
  }
  return {launch,read}
})()
if(typeof module!=='undefined')module.exports=Child24
