/* Event and occupancy data shared by the notebook, numerical checks and exports. */
const NativeTrial=(()=>{
  'use strict'
  const node=typeof module!=='undefined'
  const {Engine}=node?require('./engine'):GFD
  const {pascal}=node?require('./circulation'):Circulation
  const flow=node?require('./native_flow'):NativeFlow
  const atlas=pascal()
  function experiment(config,h=.05){
    const e=new Engine(config),q0=flow.projection(e).power,has=q0>1e-12
    const record=[]
    for(let i=0;i<=160;i++){
      if(i)e.step(.04)
      const p=flow.projection(e)
      record.push({t:e.time,whole:flow.measure(e).D,mode:has?p.D/q0:null,power:p.power/e.reference.norm})
    }
    const total=flow.events(config,9,h)
    const signed=has?flow.events(config,9,h,'signed'):null
    return {record,total,signed,share:q0/e.reference.norm}
  }
  function reference(){
    const clock=flow.root(336),path=flow.decode(clock)
    if(!path.closure)throw Error('Incomplete register')
    const steps=path.steps.slice(0,path.closure)
    const tick=flow.events({seed:'transfer'},2,.04)[1].time
    return {clock,steps,tick}
  }
  function score(config,ref){
    // The state evolves unobserved during each step. No target enters step().
    const e=new Engine(config),ticks=[]
    for(let j=0;j<ref.steps.length;j++){
      e.step(ref.tick)
      const powers=atlas.map(({tile:k})=>(e.x[k]**2+e.y[k]**2+e.x[k+64]**2+e.y[k+64]**2)/e.reference.norm)
      const peak=Math.max(...powers),leaders=powers.filter(v=>peak-v<=1e-9).length
      const target=ref.steps[j],idx=8*target.a+target.b
      ticks.push({...target,powers,peak,leaders,onTarget:powers[idx],isLeader:peak-powers[idx]<=1e-9})
    }
    return {ticks,mean:ticks.reduce((s,v)=>s+v.onTarget,0)/ticks.length,
      wins:ticks.filter(t=>t.isLeader&&t.leaders===1).length,tied:ticks.filter(t=>t.isLeader&&t.leaders>1).length}
  }
  return {experiment,reference,score}
})()
if(typeof module!=='undefined')module.exports=NativeTrial
