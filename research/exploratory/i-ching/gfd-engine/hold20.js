/* Direct replay of a captured cell and its fixed reflection read. */
const Hold20=(()=>{
  'use strict'
  const node=typeof module!=='undefined', d=node?require('./hold20_data'):HoldData20
  const {Engine}=node?require('./engine'):GFD
  const range=node?require('./range_study'):RangeStudy
  function release(w,g=1){
    if(!Number.isInteger(w)||w<0||w>3)throw Error('Two-bit word required')
    const e=new Engine({count:17,seed:'transfer',g})
    e.x.set(d.state[w][0]);e.y.set(d.state[w][1])
    e.reference=e.measure();e.initial=e.snapshot()
    return e
  }
  function eraseOutside(e){
    e.x.fill(0,132);e.y.fill(0,132);e.reference=e.measure()
  }
  function launch(w,depth=4){
    if(!Number.isInteger(w)||w<0||w>3||![3,4].includes(depth))throw Error('Invalid input')
    const e=range.create(depth)
    e.x.fill(0);e.y.fill(0)
    for(const [b,s] of [6,9].entries())for(let i=0;i<64;i++){
      const q=e.local.nodes[i]
      e.x[s*132+64+i]=q.chi*(q.c===b&&((w>>b)&1)?-1:1)/Math.sqrt(8)
    }
    e.reference=e.measure();e.initial=e.snapshot()
    return e
  }
  function mirror(e,site=0){
    const p=[1,0,2,3]
    let norm=0
    for(let i=0;i<128;i++){
      const {side,f,c,u}=e.local.nodes[i],a=132*site+i,b=132*site+64*side+16*p[f]+4*p[c]+p[u]
      norm+=(e.x[a]+e.x[b])**2+(e.y[a]+e.y[b])**2
    }
    return Math.sqrt(norm/24)
  }
  function live(){
    const rows=[]
    for(const w of [0,1]){
      const e=release(w)
      rows.push(Array.from({length:21},(_,i)=>{
        if(i)e.step(.05)
        return mirror(e)
      }))
    }
    return rows
  }
  return {release,launch,eraseOutside,mirror,live}
})()
if(typeof module!=='undefined')module.exports=Hold20
