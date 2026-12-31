// Open diamond balls. Keep the same ports, contact law and time integrator as Engine.
const RangeStudy=(()=>{
  'use strict'
  const node=typeof module!=='undefined'
  const {Engine,S,dot}=node?require('./engine'):GFD

  function ball(depth){
    if(!Number.isInteger(depth)||depth<0||depth>32)throw Error('Choose an integer depth from 0 through 32')
    const sites=[[0,0,0]],index=new Map([['0,0,0',0]]),bonds=[],layer=[0]
    for(let i=0;i<sites.length;i++){
      if(layer[i]===depth)break
      const side=layer[i]%2
      S.forEach((s,port)=>{
        const q=sites[i].map((v,j)=>v+(side?-1:1)*s[j]),key=q.join()
        if(!index.has(key)){
          index.set(key,sites.length)
          sites.push(q);layer.push(layer[i]+1)
        }
        const k=index.get(key)
        if(k>i)bonds.push(side?[k,i,port]:[i,k,port])
      })
    }
    return {sites,bonds,layer}
  }
  // Research clusters have their own geometry. They are never passed to the
  // main scene renderer or loaded as base Engine snapshots.
  function create(depth,options={}){
    if(depth>7)throw Error('The live solver supports up to seven layers')
    class Extended extends Engine{
      build(){
        this.cells=ball(depth)
        this.config.count=this.cells.sites.length
        this.length=this.stride*this.config.count
        this.x=new Float64Array(this.length)
        this.y=new Float64Array(this.length)
        super.build()
      }
    }
    return new Extended({seed:'transfer',g:1,...options,mode:'fine',count:1})
  }
  function probe(law='resolved'){
    const source=node?require('./source'):SourceStudy
    const u=source.ground(law).u
    return [0,132].map(k=>{
      const v=u.slice(k,k+132),n=Math.sqrt(dot(v,v))
      return v.map(a=>a/n)
    })
  }
  // Evaluate the 2x2 real Hessian on the phase plane of a local unit probe.
  function read(e,modes=probe(e.config.interface)){
    const {x,y,cells:{layer,sites},config:{g}}=e
    const data=sites.map((p,i)=>({r2:dot(p,p),layer:layer[i],mean:0,cos:0,sin:0}))
    for(const [i,j] of e.pairs){
      const site=Math.floor(i/132),q=data[site],v=modes[q.layer%2]
      const r=Math.hypot(x[i],x[j],y[i],y[j])/Math.SQRT2
      if(!r)continue
      const a=v[i%132],b=v[j%132],p=x[i]*a+x[j]*b,h=y[i]*a+y[j]*b
      const c=g/(4*r*(1-r)**2)
      q.mean+=g*r/(1-r)*(a*a+b*b)+c*(p*p+h*h)
      q.cos+=c*(p*p-h*h);q.sin+=2*c*p*h
    }
    for(const q of data)q.span=Math.hypot(q.cos,q.sin)
    return data
  }
  function shells(data){
    const groups=new Map()
    for(const q of data){
      if(!groups.has(q.r2))groups.set(q.r2,{r:Math.sqrt(q.r2),n:0,mean:0,cos:0,sin:0,span:0})
      const h=groups.get(q.r2)
      h.n++
      for(const k of ['mean','cos','sin','span'])h[k]+=q[k]
    }
    return [...groups.values()].sort((a,b)=>a.r-b.r).map(q=>{
      for(const k of ['mean','cos','sin','span'])q[k]/=q.n
      return q
    })
  }
  function scan({depth=4,g=1,duration=2,steps=20,scale=1}={}){
    if(!(scale>0&&scale<=1&&duration>0&&duration<=10&&Number.isInteger(steps)&&steps>=1&&steps<=500))throw Error('Invalid scan')
    const e=create(depth,{g}),modes=probe()
    for(let i=0;i<132;i++)e.x[i]*=scale
    const ref=e.measure()
    return Array.from({length:steps+1},(_,i)=>{
      if(i)e.step(duration/steps)
      const m=e.measure(),data=read(e,modes)
      if(Math.abs(m.norm-ref.norm)>1e-8||Math.abs(m.energy-ref.energy)>1e-8||m.maxR>.5*scale+1e-8)throw Error('Conservation or contact bound failed')
      const sites=data.map((q,k)=>[q.mean,e.x[k*132+128],e.y[k*132+128]])
      return {t:i*duration/steps,n:data.length,shells:shells(data),sites,maxR:m.maxR,
        square:data.reduce((s,q)=>s+(q.mean+q.span)**2,0)}
    })
  }
  // For an assumed SITE law A/r the minimum squared budget through depth d
  // is A^2 times the cumulative sum of 1/r^2, excluding the source.
  function bound(){
    const pairs=new Engine().local.pairs
    return 108*Math.max(...probe().map(v=>pairs.reduce((n,[i,j])=>n+(v[i]**2+v[j]**2)**2,0)))
  }
  function cost(depth=24){
    const {layer,sites}=ball(depth)
    const out=Array.from({length:depth},(_,i)=>({depth:i+1,cost:0,count:0}))
    for(let i=1;i<sites.length;i++){
      const q=out[layer[i]-1]
      q.cost+=1/dot(sites[i],sites[i]); q.count++
    }
    for(let j=1;j<depth;j++){
      out[j].cost+=out[j-1].cost;out[j].count+=out[j-1].count
    }
    return out
  }
  return {ball,create,probe,read,shells,scan,cost,bound}
})()
if(typeof module!=='undefined')module.exports=RangeStudy
