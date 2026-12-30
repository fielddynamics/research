/* Cross-chamber square, ordered with its normal along positive x. */
const Square22=(()=>{
  'use strict'
  const tree=typeof module!=='undefined'?require('./tree21'):Tree21
  const ring=Object.freeze([1,107,20,126])
  function launch(word,phase=0,depth=2,g=1){
    const e=tree.launch(word,phase,depth,g)
    for(const [k,i] of ring.entries()){
      const j=ring[(k+1)%4]
      if(!e.local.edges.some(([a,b,h])=>h===-2&&a===Math.min(i,j)&&b===Math.max(i,j)))throw Error('Missing square edge')
    }
    return e
  }
  function read({x,y}){
    let turn=0
    const flow=ring.map((i,k)=>{
      const j=ring[(k+1)%4],s=x[i]*y[j]-y[i]*x[j]
      turn+=Math.atan2(s,x[i]*x[j]+y[i]*y[j])
      return 4*s/6
    })
    const directed=flow.every(a=>a>1e-10)||flow.every(a=>a< -1e-10)
    return {flow,net:flow.reduce((a,b)=>a+b),turn:directed?Math.round(turn/(2*Math.PI)):0}
  }
  return {launch,read,ring}
})()
if(typeof module!=='undefined')module.exports=Square22
