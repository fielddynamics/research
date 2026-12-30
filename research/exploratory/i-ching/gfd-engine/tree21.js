/* Four synchronized or phase-shifted inputs, evolved without resets. */
const Tree21=(()=>{
  'use strict'
  const range=typeof module!=='undefined'?require('./range_study'):RangeStudy
  function launch(word,phase=0,depth=2,g=1){
    if(!Number.isInteger(word)||word<0||word>15||![2,3,4].includes(depth)||!Number.isFinite(phase))throw Error('Invalid tree input')
    const e=range.create(depth,{g})
    e.x.fill(0);e.y.fill(0)
    for(const [j,site] of [11,12,14,15].entries()){
      const phi=j<2?0:phase
      for(let i=0;i<64;i++){
        const {chi,c}=e.local.nodes[i],a=chi*(c===1-j%2&&((word>>j)&1)?-.25:.25),k=132*site+64+i
        e.x[k]=a*Math.cos(phi);e.y[k]=a*Math.sin(phi)
      }
    }
    e.reference=e.measure();e.initial=e.snapshot()
    return e
  }
  function read(e){
    const s=[1,0,2,3],u=[0,1,3,2],su=[1,0,3,2]
    let a=0,b=0,m=0,n=0
    for(const z of [e.x,e.y]){
      for(let i=0;i<128;i++){
        const {side,f,c,u:k}=e.local.nodes[i]
        const at=p=>z[64*side+16*p[f]+4*p[c]+p[k]]
        const l=z[i]+at(s),r=at(u)+at(su)
        a+=(l+r)**2;b+=(l-r)**2
      }
      m+=z[128]**2+z[129]**2;n+=(z[130]-z[131])**2
    }
    return [Math.sqrt(a/96),Math.sqrt(b/96),Math.sqrt(m/6),Math.sqrt(n/12)]
  }
  return {launch,read}
})()
if(typeof module!=='undefined')module.exports=Tree21
