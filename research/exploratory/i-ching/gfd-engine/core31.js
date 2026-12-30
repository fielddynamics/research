const Core31=(()=>{
  'use strict'
  const node=typeof module!=='undefined'
  const {Engine,core,dot}=node?require('./engine'):GFD
  const obs=node?require('./observe30'):Observe30
  const U=core.map(p=>[1/Math.sqrt(6),...p.map(x=>x/Math.SQRT2)])
  const Q=U.map((r,i)=>U.map((s,j)=>(i===j?1:0)-dot(r,s)))
  const models=['native','lift','oct','corner']
  function topology(local,model){
    const nodes=local.nodes.slice(0,128).concat(core.map((pos,j)=>({pos,kind:'Core',side:-1,label:['+X','+Y','+Z','−X','−Y','−Z'][j]})))
    const edges=local.edges.filter(([,j])=>j<128)
    const W=Array.from({length:128},()=>[0,0,0,0])
    for(const [i,j,w] of local.edges)if(j>=128)W[i][j-128]=w
    for(let i=0;i<128;i++){
      const {f,c,tri}=nodes[i]
      if(f!==c)continue
      const axis=core.findIndex(p=>tri.some(t=>t.every((v,k)=>p[k]===v)))
      for(let j=0;j<6;j++)edges.push([i,128+j,dot(W[i],U[j])+(model==='corner'&&axis>=0?Q[j][axis]:0)])
    }
    if(model!=='lift')for(let i=0;i<6;i++){
      edges.push([128+i,128+i,1])
      for(let j=i+1;j<6;j++)if(!dot(core[i],core[j]))edges.push([128+i,128+j,-.5])
    }
    return {...local,nodes,edges}
  }
  // Reuse the engine's sparse builder, link kernels, adaptive integrator and energy.
  class Axial extends Engine{
    constructor(e,model){
      super(e.config)
      this.model=model
      this.local=topology(this.local,model)
      this.stride=134;this.length=this.stride*this.config.count
      this.pairs=[]
      for(const key of ['x','y']){
        const a=this[key]=new Float64Array(this.length)
        for(let n=0;n<this.config.count;n++){
          const b=e[key].slice(n*132,(n+1)*132)
          a.set(b.slice(0,128),n*134)
          a.set(U.map(r=>dot(b.slice(128),r)),n*134+128)
        }
      }
      this.build();this.time=e.time
      this.reference=this.measure();this.initial=this.snapshot()
    }
    snapshot(){return this.model?{...super.snapshot(),version:31,model:this.model}:super.snapshot()}
  }
  function extend(e,model='oct'){
    if(!models.includes(model)||e.stride!==132||e.config.omega)throw Error('Expected resolved field, zero depth penalty and valid core')
    return model==='native'?e:new Axial(e,model)
  }
  function launch(seed='base',count=1,g=1,model='oct',port=0){
    const e=obs.launch(seed==='swap'?'transfer':seed,count,g)
    if(seed==='swap'){
      e.x[70]*=-1;e.x[71]*=-1
      e.reference=e.measure();e.initial=e.snapshot()
    }
    if(port!==0)return extend(Engine.from({...e.snapshot(),config:{...e.config,port}}),model)
    return extend(e,model)
  }
  function restore(s){
    if(s.version!==31)return Engine.from(s)
    if(!s.model||s.model==='native'||!Number.isFinite(s.time))throw Error('Invalid core snapshot')
    const e=extend(new Engine(s.config),s.model)
    for(const k of ['x','y']){
      if(!Array.isArray(s[k])||s[k].length!==e.length||!s[k].every(v=>Number.isFinite(v)&&Math.abs(v)<1e4))throw Error('Invalid core data')
      e[k].set(s[k])
    }
    e.time=s.time;e.reference=e.measure()
    if(!e.reference.norm||!Number.isFinite(e.reference.energy))throw Error('Invalid state or capacity')
    e.initial=e.snapshot()
    return e
  }
  function project(a){
    return [0,1,2,3].map(k=>a.reduce((s,v,i)=>s+v*U[i][k],0))
  }
  return {launch,extend,restore,U,Q,project,models}
})()
if(typeof module!=='undefined')module.exports=Core31
