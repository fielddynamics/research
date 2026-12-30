// Discrete Helmholtz decomposition on the 12 octahedral bonds of cell zero.
const Observe31=(()=>{
  'use strict'
  const node=typeof module!=='undefined'
  const {dot,core,val}=node?require('./engine'):GFD
  const c=node?require('./core31'):Core31
  const obs=node?require('./observe30'):Observe30
  const bonds=[]
  for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)if(!dot(core[i],core[j]))bonds.push([i,j])
  function split(flow){
    const d=Array(6).fill(0)
    bonds.forEach(([i,j],k)=>{d[i]+=flow[k];d[j]-=flow[k]})
    // Eigenvalues of the unweighted graph Laplacian on odd and even contrasts.
    const potential=d.map((x,i)=>(x-d[(i+3)%6])/8+dot(c.Q[i],d)/6)
    const gradient=bonds.map(([i,j])=>potential[i]-potential[j])
    const cycle=flow.map((v,k)=>v-gradient[k])
    return {gradient,cycle}
  }
  function read(e){
    const axial=e.stride===134
    const b=[e.x,e.y].map(a=>a.slice(128,e.stride))
    const p=axial?b.map(c.project):b
    const out=obs.read(e,p)
    const dark=axial?b.reduce((s,a)=>s+c.Q.reduce((t,r)=>t+dot(r,a)**2,0),0):0
    const flow=bonds.map(([i,j])=>axial?e.current(128+i,128+j):0)
    const {cycle,gradient}=split(flow)
    const corePower=b[0].reduce((s,v,i)=>s+val(...b,i),0)
    let drive=0,medial=0,shell=0
    for(let j=128;j<e.stride;j++)for(const a of [e.x,e.y]){
      let z=0
      for(let k=e.H.ptr[j];k<e.H.ptr[j+1];k++)if(e.H.j[k]<128)z+=a[e.H.j[k]]*e.H.v[k]
      drive+=z*z
    }
    for(let i=0;i<128;i++){
      const {f,c,chi}=e.local.nodes[i],z=val(e.x,e.y,i)
      if(f===c)medial+=z
      if(chi)shell+=z
    }
    const second=e.stride+128
    const receiverCycle=e.config.count>1&&axial?Math.hypot(...split(bonds.map(([i,j])=>e.current(second+i,second+j))).cycle):0
    return {...out,receiverCycle,corePower,dark,medial,shell,drive,cycle:Math.hypot(...cycle),gradient:Math.hypot(...gradient),
      ...Object.fromEntries(bonds.map(([i,j],k)=>['J'+i+j,flow[k]]))}
  }
  function* watch(e,steps=400,dt=.01){
    if(!Number.isSafeInteger(steps)||steps<0||!Number.isFinite(dt)||dt<=0)throw Error('Invalid sampling window')
    yield read(e)
    for(let j=0;j<steps;j++){e.step(dt);yield read(e)}
  }
  return {read,split,bonds,watch}
})()
if(typeof module!=='undefined'){
  module.exports=Observe31
  if(require.main===module){
    const [model='oct',arg='off',steps='400',dt='.01',count='1',g='1',port='0']=process.argv.slice(2)
    const e=require('./core31').launch(/^\d+$/.test(arg)?Number(arg):arg,+count,+g,model,+port)
    for(const row of Observe31.watch(e,+steps,+dt)){
      if(row.t===0)console.log(Object.keys(row).join(','))
      console.log(Object.values(row).join(','))
    }
  }
}
