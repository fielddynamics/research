/* Finite launch code for uniform parents plus invariant hidden modes.
   The time kernel is derived from GFD before encoding the trial. */
const Effective=(()=>{
  'use strict'
  const {Engine}=typeof module==='undefined'?GFD:require('./engine')
  const M=typeof module==='undefined'?Memory:require('./memory')
  const R=typeof module==='undefined'?Reduction:require('./reduction')
  const zeros=n=>new Float64Array(n)
  const state=n=>({x:zeros(n),y:zeros(n)})
  const list=(n,f)=>Array.from({length:n},(_,i)=>f(i))
  const peak=a=>Math.max(...a.map(Math.abs))
  const scale=(z,t)=>({x:z.x.map(a=>a*t),y:z.y.map(a=>a*t)})
  const unit=z=>scale(z,1/Math.sqrt(M.norm(z)))
  const sum=(a,b)=>({x:a.x.map((v,i)=>v+b.x[i]),y:a.y.map((v,i)=>v+b.y[i])})
  const current=e=>list(8*e.config.count,i=>e.ring(i>>3,i>>2&1,i&3))
  const gap=(a,b)=>peak(a.map((v,i)=>v-b[i]))
  const loopName=i=>'Cell '+(i>>3)+' · Tet'+('AB'[i>>2&1])+' face '+(i&3)
  function check(z,n){
    if(![z?.x,z?.y].every(a=>a?.length===n&&a.every(Number.isFinite)))throw Error('Invalid launch amplitudes')
  }
  function lift(p){
    const a=state(p.x.length/36*132)
    for(const k of ['x','y'])for(let i=0;i<p.x.length;i++){
      const j=i%36,off=132*Math.floor(i/36)
      if(j<32)a[k].fill(.5*p[k][i],off+4*j,off+4*j+4)
      else a[k][off+j+96]=p[k][i]
    }
    return a
  }
  function compact(config={},steps=60,dt=.05,target='instant'){
    const model=R.build(config,target),dark=model.hiddenBasis()
    const all=target==='instant'?model:R.build(config,'instant')
    const kernel=M.kernel(config,steps,dt,target==='instant')
    const detector=new Engine(config),n=36*detector.config.count
    const dimension=n+dark.length
    function hidden(code,t){
      const out=state(detector.length)
      dark.forEach(({v,energy},j)=>{
        const c=Math.cos(energy*t),s=Math.sin(energy*t)
        const x=c*code.x[n+j]+s*code.y[n+j],y=c*code.y[n+j]-s*code.x[n+j]
        for(let i=0;i<v.length;i++){out.x[i]+=v[i]*x;out.y[i]+=v[i]*y}
      })
      return out
    }
    function encode(z){
      check(z,detector.length)
      const p=M.project(z),code=state(dimension)
      for(const k of ['x','y']){
        code[k].set(p[k])
        dark.forEach(({v},j)=>{code[k][n+j]=v.reduce((a,b,i)=>a+b*z[k][i],0)})
      }
      // Validate against the full admissible space, even when the target
      // permits discarding one or more signed directions.
      const err=M.error(sum(lift(p),all.decode(all.encode(z),true)),z)
      if(!(err<=1e-9*Math.sqrt(M.norm(z))))throw Error('Launch has additional visible child detail. Use the instant model.')
      return code
    }
    function solve(code){
      check(code,dimension)
      const history=kernel.solve({p:{x:code.x.slice(0,n),y:code.y.slice(0,n)}})
      if(target!=='instant'){
        const initial=sum(lift(history[0]),hidden(code,0))
        const means=target==='mean'?model.mean(model.encode(initial)):undefined
        return history.map((p,i)=>({time:i*dt,p,means}))
      }
      return history.map((p,i)=>{
        // The hidden amplitudes do not influence this history. Add them
        // coherently BEFORE forming the quadratic current to keep cross terms.
        const base=sum(lift(p),kernel.forcedDetail(history,i))
        detector.x.set(base.x);detector.y.set(base.y)
        const without=current(detector),z=sum(base,hidden(code,i*dt))
        detector.x.set(z.x);detector.y.set(z.y)
        return {time:i*dt,p,loops:current(detector),without}
      })
    }
    return {dimension,encode,solve,steps,dt}
  }
  function history(config,which){
    const m=compact(config),e=new Engine({...config,seed:'pulse'})
    const full=R.build(config,'instant')
    const local=new Engine({...config,seed:'hidden'})
    const dark=unit(full.decode(full.encode(local),true))
    const input=unit(sum(unit(e),dark))
    e.x.set(input.x);e.y.set(input.y)
    const trace=m.solve(m.encode(input))
    const exact=[],x=[]
    let pErr=0,jErr=0
    trace.forEach(({time,p,loops},i)=>{
      if(i)e.step(m.dt)
      x.push(time)
      const all=current(e)
      pErr=Math.max(pErr,M.error(p,M.project(e)))
      jErr=Math.max(jErr,gap(loops,all))
      exact.push(all[which])
    })
    if(!(Math.max(pErr,jErr)<1e-10))throw Error('Joint reconstruction failed')
    const series=[{name:'Full field',values:exact},{name:'History + hidden',values:trace.map(row=>row.loops[which])},
      {name:'History only',values:trace.map(row=>row.without[which])}]
    const loss=gap(exact,series[2].values)
    const geometry=config.count===2?'Pair · '+config.interface+' port '+config.port:'Single cell'
    return {x,xlabel:'Model time',ylabel:loopName(which)+' current',series,
      stats:[['Launch amplitudes',String(m.dimension)],['Parent error',pErr.toExponential(2)],['All-loop error',jErr.toExponential(2)]],
      setup:geometry+'. Combine equal power in uniform-child TetB contrast and the normalized invisible part of the Hidden current seed for this geometry. Unit norm, unit hopping, g = ω = 0. Each step spans 0.05.',
      finding:'Parent history predicts the same parent field in both runs. Omitting the hidden part changes this loop by up to '+loss.toFixed(5)+'. Restoring the hidden amplitudes before measuring current recovers every loop.',
      limit:'The count refers to launch data. The solver also stores response matrices and parent history. Initial child detail that later feeds the parents requires a more general model.',
      diagnostics:{parentError:pErr,loopError:jErr,omissionError:loss,dimensions:full.dimensions,geometry}}
  }
  function compare(snapshot){
    const e=Engine.from(snapshot),models=['parent','mean','instant'].map(target=>R.build(e.config,target))
    const codes=models.map(m=>m.encode(e)),means=models.map((m,j)=>m.mean(codes[j]))
    const dt=.05,x=list(81,i=>i*dt),ref=[],traces=models.map(()=>[])
    let pErr=0,jErr=0
    const errors=means[0].map(()=>0)
    for(let i=0;i<x.length;i++){
      if(i)e.step(dt)
      const p=M.project(e),all=current(e)
      ref.push(all)
      models.forEach((m,j)=>{
        if(i)m.step(codes[j],dt)
        const pred=m.read(codes[j])
        traces[j].push(pred.loops)
        pErr=Math.max(pErr,M.error(p,pred))
        if(j===2)jErr=Math.max(jErr,gap(all,pred.loops))
        if(j===0)all.forEach((v,l)=>{errors[l]=Math.max(errors[l],Math.abs(v-pred.loops[l]))})
      })
    }
    const avgErr=gap(means[1],means[2]),scale=Math.max(1,M.norm(e))
    if(!(Math.max(pErr,jErr,avgErr)<1e-9*scale))throw Error('Spectral comparison failed')
    const l=peak(errors)<1e-10?4:errors.indexOf(peak(errors))
    const names=['Direct','All currents','Mean model','Parent model']
    const series=[ref,traces[2],traces[1],traces[0]].map((s,i)=>({name:names[i],values:s.map(r=>r[l])}))
    const dims=models[0].dimensions
    return {x,xlabel:'Elapsed model time',ylabel:loopName(l)+' current',series,
      stats:['Parents','Parents + means','Parents + traces'].map((v,i)=>[v,String(dims[i])]),
      setup:'Linear spectral evolution from t = '+snapshot.time.toFixed(4)+'. '+(e.config.count===1?'Isolated cell.':'Pair with '+e.config.interface+' coupling on port '+e.config.port+'.')+' Unit hopping, g = ω = 0. Plot the loop with the largest error from ignoring the hidden modes, or B0 for a null result.',
      finding:'The numbers count complex amplitudes for arbitrary initial states. Peak parent error across all three models is '+pErr.toExponential(2)+'. The full current model matches all loops within '+jErr.toExponential(2)+'.',
      limit:'Curves show instantaneous currents. The mean model guarantees only long-time averages. For this loop the exact mean is '+means[2][l].toPrecision(5)+' and the parent-only estimate is '+means[0][l].toPrecision(5)+'.',
      diagnostics:{parentError:pErr,loopError:jErr,meanError:avgErr,dimensions:dims,means,omissionErrors:errors,loop:l},snapshot}
  }
  const configs=[{}, {count:2,interface:'resolved',port:3},{count:2,interface:'uniform',port:0}]
  const labels=['Single cube','Resolved pair','Uniform pair']
  const effective=configs.map((cfg,i)=>({label:labels[i]+' · parent history',run:()=>history(cfg,4)}))
  const realization=configs.map((cfg,i)=>({label:labels[i]+' · general launch',run:()=>{
    const e=new Engine({...cfg,seed:'hidden'})
    // Include a complex visible/hidden mixture, with the same norm across laws.
    const pulse=new Engine({...cfg,seed:'pulse'}),signed=new Engine({...cfg,seed:'opposite'})
    const z=unit(sum(e,sum(unit(pulse),unit(signed))))
    e.x.set(z.x);e.y.set(z.y)
    return compare(e.snapshot())
  }}))
  function vacancy(){
    const cfg={g:1},trial=new Engine(cfg),parent=R.build({},'parent'),reduced=R.contact(cfg)
    const initial=unit(sum(unit(trial),unit(new Engine({seed:'opposite'}))))
    const control=new Engine(cfg),p=parent.decode(parent.encode(initial))
    trial.x.set(initial.x);trial.y.set(initial.y)
    control.x.set(p.x);control.y.set(p.y)
    const z=reduced.encode(initial),x=[],series=['Full field','Contact model','Discard all hidden'].map(name=>({name,values:[]}))
    let err=0,lost=0
    for(let i=0;i<=80;i++){
      if(i){trial.step(.05);control.step(.05);reduced.step(z,.05)}
      x.push(.05*i)
      const a=M.project(trial),b=reduced.read(z),c=M.project(control)
      err=Math.max(err,M.error(a,b))
      lost=Math.max(lost,M.error(a,c))
      ;[a,b,c].forEach((s,j)=>series[j].values.push(100*M.norm(s)))
    }
    if(!(err<1e-9&&lost>1e-3))throw Error('Vacancy projection test failed')
    return {x,xlabel:'Model time',ylabel:'Parent power (%)',series,
      stats:[['Parent minimum','125 → '+reduced.dimension],['Parent error',err.toExponential(2)],['Lost signal',lost.toFixed(5)]],
      setup:'One cell, g = 1, ω = 0. Mix equal power in TetB contrast and the opposite signed Pascal pattern. Compare full evolution, the exact parent reduction and a control that discards the entire initially invisible part. No renormalization.',
      finding:'The signed component changes the later parent field. Five additional coordinates preserve every parent amplitude under the nonlinear contact law.',
      limit:'This reduction targets the parent field. It omits two modes that can affect loop currents. Lost signal is the peak parent vector error in the control.'}
  }
  realization.push({label:'Vacancy law · when hidden signs return',run:vacancy})
  return {effective,realization,compact,compare}
})()
if(typeof module!=='undefined')module.exports=Effective
