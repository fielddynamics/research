/* Local release into an empty graph. The real carrier test is in field25.py. */
const Core25=(()=>{
  'use strict'
  const node=typeof module!=='undefined',d=node?require('./core25_data'):CoreData25
  const range=node?require('./range_study'):RangeStudy
  function launch(depth=2,reverse=false){
    const e=range.create(depth)
    e.x.fill(0);e.y.fill(0)
    e.x.set(d.x);e.y.set(d.y.map(v=>reverse?-v:v))
    e.reference=e.measure()
    e.initial=e.snapshot()
    return e
  }
  function read(e){
    let inlet=0,outlet=0,origin=0
    for(let i=128;i<132;i++){
      origin+=e.x[i]**2+e.y[i]**2
      const {ptr,j,v}=e.H
      for(let k=ptr[i];k<ptr[i+1];k++){
        if(j[k]<64)inlet-=e.current(i,j[k],v[k])
        else if(j[k]<128)outlet+=e.current(i,j[k],v[k])
      }
    }
    return {inlet,outlet,originPower:origin,timeSum:e.ring(0,1,0)}
  }
  return {launch,read}
})()
if(typeof module!=='undefined')module.exports=Core25
