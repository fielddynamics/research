/* Exact sampled parent evolution for a linear GFD cell or open pair.
   Each matrix is generated once from basis impulses, independently of the trial. */
const Memory=(()=>{
  'use strict'
  const {Engine,dot}=typeof module==='undefined'?GFD:require('./engine')
  const complex=n=>({x:new Float64Array(n),y:new Float64Array(n)})
  const norm=z=>dot(z.x,z.x)+dot(z.y,z.y)
  function project(z,remove=false){
    const p=complex(z.x.length/132*36)
    for(const k of ['x','y']){
      const a=z[k],b=p[k]
      for(let i=0,j=0;i<a.length;j++){
        if(i%132<128){
          const v=(a[i]+a[i+1]+a[i+2]+a[i+3])/2
          b[j]=v
          if(remove)for(let l=0;l<4;l++)a[i+l]-=v/2
          i+=4
        }else{
          b[j]=a[i]
          if(remove)a[i]=0
          i++
        }
      }
    }
    return p
  }
  // Accumulate a complex matrix-vector product, columns stored consecutively.
  function accumulate(next,m,v){
    const n=next.x.length
    for(let j=0,k=0;j<v.x.length;j++){
      const a=v.x[j],b=v.y[j]
      for(let i=0;i<n;i++,k++){
        next.x[i]+=m.x[k]*a-m.y[k]*b
        next.y[i]+=m.y[k]*a+m.x[k]*b
      }
    }
  }
  function kernel(cfg={},steps=60,dt=.05,recover=false){
    const e=new Engine(cfg)
    if(e.stride!==132||e.config.g||e.config.count>2||!Number.isInteger(steps)||steps<1||
       steps>240||!Number.isFinite(dt)||dt<=0||dt>.25)throw Error('Require a linear refined cell or pair, 1–240 steps and 0 < dt ≤ 0.25')
    const n=e.config.count*36
    // Optional child readout for zero initial detail. A separate invariant
    // hidden initial condition can be superposed without changing p.
    const detail=recover?Array.from({length:steps},()=>complex(n*e.length)):null
    function propagate(col){
      const result=[]
      for(let l=0;l<steps;l++){
        e.step(dt)
        result.push(project(e,true)) // retain only Q U z as the next impulse
        if(detail&&col!==undefined){
          detail[l].x.set(e.x,col*e.length)
          detail[l].y.set(e.y,col*e.length)
        }
      }
      return result
    }
    const matrices=Array.from({length:steps},()=>complex(n*n))
    for(let j=0;j<n;j++){
      e.x.fill(0);e.y.fill(0);e.time=0
      const base=Math.floor(j/36)*132,local=j%36
      if(local<32)e.x.fill(.5,base+4*local,base+4*local+4)
      else e.x[base+96+local]=1
      propagate(j).forEach((col,l)=>{
        matrices[l].x.set(col.x,j*n)
        matrices[l].y.set(col.y,j*n)
      })
    }
    function prepare(z){
      if(![z.x,z.y].every(a=>a?.length===e.length&&a.every(Number.isFinite)))throw Error('Invalid initial field')
      e.x.set(z.x);e.y.set(z.y);e.time=0
      const p=project(e,true)
      return {p,drive:norm(e)>0?propagate():null}
    }
    // Only parent amplitudes and the independently specified initial drive enter.
    function solve({p,drive},lags=steps-1){
      if(!Number.isInteger(lags)||lags<0||lags>=steps)throw Error('Invalid memory length')
      const history=[p]
      for(let t=0;t<steps;t++){
        const next=complex(n)
        if(drive){next.x.set(drive[t].x);next.y.set(drive[t].y)}
        for(let l=0;l<=Math.min(t,lags);l++){
          accumulate(next,matrices[l],history[t-l])
        }
        history.push(next)
      }
      return history
    }
    function forcedDetail(history,t){
      if(!detail||!Number.isInteger(t)||t<0||t>steps||t>=history.length)throw Error('Unavailable detail response')
      const out=complex(e.length)
      for(let l=0;l<t;l++)accumulate(out,detail[l],history[t-l-1])
      return out
    }
    return {matrices,prepare,solve,dt,steps,forcedDetail}
  }
  function error(a,b){
    let s=0
    for(let i=0;i<a.x.length;i++)s+=(a.x[i]-b.x[i])**2+(a.y[i]-b.y[i])**2
    return Math.sqrt(s)
  }
  function trial(signed){
    const seed=signed?'opposite':'pulse',cfg={count:2,interface:'resolved'}
    const k=kernel(cfg),e=new Engine({...cfg,seed})
    const scale=Math.sqrt(norm(e))
    for(const v of [e.x,e.y])for(let i=0;i<v.length;i++)v[i]/=scale
    const input=k.prepare(e),exact=k.solve(input),short=k.solve(input,5)
    const other=signed?k.solve({...input,drive:null}):null
    const coarse=new Engine({count:2,mode:'coarse',seed:'origin'})
    coarse.x.set(input.p.x);coarse.y.set(input.p.y)
    const x=[],rows=[[],[],[],[]]
    const power=z=>100*(dot(z.x.subarray(36),z.x.subarray(36))+dot(z.y.subarray(36),z.y.subarray(36)))
    let err=0,cut=0,miss=0
    for(let t=0;t<=k.steps;t++){
      if(t){e.step(k.dt);coarse.step(k.dt)}
      const ref=project(e),baseline=signed?other[t]:coarse
      x.push(t*k.dt)
      ;[ref,exact[t],short[t],baseline].forEach((v,i)=>rows[i].push(power(v)))
      err=Math.max(err,error(ref,exact[t]))
      cut=Math.max(cut,error(ref,short[t]))
      miss=Math.max(miss,error(ref,baseline))
    }
    if(!(err<1e-10&&cut>1e-4&&miss>1e-4))throw Error('Memory comparison failed')
    const names=['Direct projection','Full history','5 lags',signed?'No initial detail':'Parent alone']
    return {x,xlabel:'Model time',ylabel:'Receiving parent power (%)',
      series:names.map((name,i)=>({name,values:rows[i]})),
      stats:[['Full error',err.toExponential(2)],['5 lags error',cut.toFixed(5)],[signed?'No detail error':'Parent error',miss.toFixed(5)]],
      setup:'Two cells, port 0, resolved links, unit norm, κ = 1, g = ω = 0. Every 0.05 time units, compare all 72 complex parent coordinates. Cards show peak vector errors. '+(signed?'Start with the opposite signed Pascal shell.':'Start with uniform-child TetB contrast.'),
      finding:signed?'Every initial parent amplitude vanishes. The hidden signed pattern feeds the receiver through the resolved port. Removing the initial detail term gives identically zero.':'The history prediction coincides with direct projection. Keeping just five previous lags or evolving the parent Hamiltonian alone changes the answer.',
      limit:'Only the retained part of the receiver is plotted. Full history uses a kernel computed from the fine operator. Dropping old lags need not preserve energy or stability.'}
  }
  return {kernel,project,norm,error,memory:[
    {label:'Pair · predict from parent history',run:()=>trial(false)},
    {label:'Pair · signed child input',run:()=>trial(true)}
  ]}
})()
if(typeof module!=='undefined')module.exports=Memory
