/* Source-dependent response with and without child detail. See FEEDBACK.md. */
const Feedback=(()=>{
  'use strict'
  const api=typeof module==='undefined'?GFD:require('./engine')
  const {Engine}=api
  // Apply P = EE^T without changing the four origins per cell.
  function project(a){
    for(let b=0;b<a.length;b+=132)for(let i=b;i<b+128;i+=4){
      const m=(a[i]+a[i+1]+a[i+2]+a[i+3])*.25
      a[i]=a[i+1]=a[i+2]=a[i+3]=m
    }
  }
  // Source s and two real directional derivatives d/dp and d/d(ip).
  // For a constrained trajectory we project every stage velocity, including
  // the differentiated radial force. Initial conditions already lie in P.
  function propagate(engine,amplitude,source,constrained,substeps){
    const {length:n,config:{g},pairs}=engine
    const field=()=>Array.from({length:6},()=>new Float64Array(n))
    const z=field(),temp=field(),k1=field(),k2=field(),k3=field(),k4=field()
    z[0][132*source+128]=amplitude
    z[2][128]=z[5][128]=1
    let maxR=0,normDrift=0
    function rhs(u,v){
      for(let k=0;k<6;k+=2){
        engine.multiply(u[k+1],u[k],v[k],v[k+1])
        for(let i=0;i<n;i++)v[k+1][i]*=-1
      }
      const [x,y]=u
      if(g)for(let l=0;l<pairs.length;l++){
        const i=pairs[l][0],j=pairs[l][1]
        const r=Math.sqrt(.5*(x[i]**2+y[i]**2+x[j]**2+y[j]**2))
        if(!(r<1))throw Error('Vacancy capacity exceeded')
        if(!r)continue
        maxR=Math.max(maxR,r)
        const f=g*r/(1-r)
        for(let k=0;k<6;k+=2){
          const a=u[k],b=u[k+1]
          const df=k===0?0:g*(x[i]*a[i]+y[i]*b[i]+x[j]*a[j]+y[j]*b[j])/(2*r*(1-r)**2)
          v[k][i]+=f*b[i]+df*y[i];v[k+1][i]-=f*a[i]+df*x[i]
          v[k][j]+=f*b[j]+df*y[j];v[k+1][j]-=f*a[j]+df*x[j]
        }
      }
      if(constrained)for(const a of v)project(a)
    }
    function stage(k,h,next){
      for(let j=0;j<6;j++)for(let i=0;i<n;i++)temp[j][i]=z[j][i]+h*k[j][i]
      rhs(temp,next)
    }
    const h=1/(40*substeps)
    const samples=[]
    for(let t=0;t<=40;t++){
      if(t)for(let l=0;l<substeps;l++){
        rhs(z,k1)
        stage(k1,.5*h,k2);stage(k2,.5*h,k3);stage(k3,h,k4)
        for(let j=0;j<6;j++)for(let i=0;i<n;i++)
          z[j][i]+=h/6*(k1[j][i]+2*k2[j][i]+2*k3[j][i]+k4[j][i])
      }
      let norm=0
      for(let i=0;i<n;i++)norm+=z[0][i]**2+z[1][i]**2
      normDrift=Math.max(normDrift,Math.abs(norm-amplitude**2))
      samples.push(z.slice(2).map(a=>a.slice()))
    }
    if(!(normDrift<1e-8))throw Error('Source norm drift')
    return {samples,maxR,normDrift}
  }
  function centroid(z,k,lever){
    let power=0,moment=0
    for(let i=0;i<z[k].length;i++){
      const p=z[k][i]**2+z[k+1][i]**2
      power+=p;moment+=lever[Math.floor(i/132)]*p
    }
    return moment/power
  }
  function distance(a,b,k){
    let s=0
    for(let i=0;i<a[k].length;i++)s+=(a[k][i]-b[k][i])**2+(a[k+1][i]-b[k+1][i])**2
    return Math.sqrt(s)
  }
  function trace({count=17,source=1,amplitude=1,g=1,kappa=1,substeps=8}={}){
    if(![5,17].includes(count)||!Number.isInteger(source)||source<1||source>=count||
       !Number.isFinite(amplitude)||amplitude<0||amplitude>1||
       !Number.isInteger(substeps)||substeps<4||substeps>64)throw Error('Invalid feedback settings')
    const engine=new Engine({mode:'fine',count,seed:'origin',interface:'resolved',g,kappa,omega:0})
    const {sites}=engine.cells
    const lever=sites.map(v=>api.dot(v,sites[source])/Math.hypot(...sites[source]))
    const trajectories=[]
    // Full, no-source full, constrained, no-source constrained.
    for(const constrained of [false,true])for(const a of [amplitude,0])
      trajectories.push(propagate(engine,a,source,constrained,substeps))
    const rows=trajectories[0].samples.map((_,j)=>{
      const [full,free,locked,base]=trajectories.map(d=>d.samples[j])
      const all=[0,2].map(k=>centroid(full,k,lever)-centroid(free,k,lever))
      for(const z of [full,free])for(const a of z)project(a)
      const phase=[0,2].map((k,i)=>{
        const retained=centroid(full,k,lever)-centroid(free,k,lever)
        const uniform=centroid(locked,k,lever)-centroid(base,k,lever)
        return {all:all[i],retained,uniform,feedback:retained-uniform,
          field:distance(full,free,k),control:distance(locked,base,k),memory:distance(free,base,k)}
      })
      if(phase.some(p=>Object.values(p).some(v=>!Number.isFinite(v))))throw Error('Invalid response')
      return {time:j/40,phase}
    })
    return {rows,normDrift:Math.max(...trajectories.map(d=>d.normDrift)),maxR:Math.max(...trajectories.map(d=>d.maxR))}
  }
  const setup='17 open cells, unit scalar source at √3 and an infinitesimal central probe. Unit resolved links and zero depth term.'
  const f=v=>v===0?'0':v.toExponential(3)
  const curve=(rows,key,name,index,scale=1)=>({name,values:rows.map(r=>scale*r.phase[index][key])})
  const max=(rows,key)=>Math.max(...rows.flatMap(r=>r.phase.map(p=>Math.abs(p[key]))))
  const feedback=[
    {label:'Linear memory control',run(){
      const {rows}=trace({g:0})
      return {x:rows.map(r=>r.time),xlabel:'Model time',ylabel:'Field difference norm',
        series:[curve(rows,'memory','Free model gap',0),curve(rows,'field','Source effect · full',0),curve(rows,'control','Source effect · constrained',0)],
        stats:[['Peak model gap',f(max(rows,'memory'))],['Full source effect',f(max(rows,'field'))],['Constrained effect',f(max(rows,'control'))]],
        finding:'Allowing child detail changes the free probe field. Switching on a source leaves the isolated probe unchanged in both linear evolutions.',
        setup:setup+' Vacancy g = 0. Both launch phases give identical norms.',
        limit:'Compare the same retained channels. The gap between free models measures the effect of omitted detail. It cannot by itself demonstrate a source interaction.'}
    }},
    {label:'Nonlinear response',run(){
      const {rows}=trace()
      const last=rows.at(-1).phase
      return {x:rows.map(r=>r.time),xlabel:'Model time',ylabel:'Retained shift × 10⁶',
        series:[curve(rows,'retained','Full · 0°',0,1e6),curve(rows,'uniform','Constrained · 0°',0,1e6),
          curve(rows,'retained','Full · 90°',1,1e6),curve(rows,'uniform','Constrained · 90°',1,1e6)],
        stats:[['Gap at 1 · 0°',f(last[0].feedback)],['Gap at 1 · 90°',f(last[1].feedback)],['Peak gap',f(max(rows,'feedback'))]],
        finding:'Allowing independent child motion changes the source response in the parent channels. At time 1 the gap is '+(last[1].feedback/last[0].feedback).toFixed(2)+' times larger for the 90° launch.',
        setup:setup+' Vacancy g = 1. Each curve subtracts a matched source-free run.',
        limit:'Positive points toward the initial source. Gaps are full minus constrained in raw distance units. This response is conditional on the vacancy law and finite geometry.'}
    }}
  ]
  return {feedback,trace}
})()
if(typeof module!=='undefined')module.exports=Feedback
