// Check exactly which single-cell predictions survive an empty neighbor.
'use strict'
const Bridge=(()=>{
  const {Engine} = typeof module==='undefined'?GFD:require('./engine')
  const {project} = typeof module==='undefined'?Memory:require('./memory')
  const {pascal} = typeof module==='undefined'?Circulation:require('./circulation')
  const modes = ['W','Z','S'].map(()=>new Float64Array(132))
  for (const {tile, sign} of pascal()) {
    const f=tile>>4, i=(tile>>2)&3, j=tile&3
    for(const side of [0,1]){
      const n=64*side+tile, a=1-2*side
      if(f===i) modes[j===f?1:0][n]=a/Math.sqrt(j===f?8:24)
      modes[2][n]=sign*a/Math.sqrt(48)
    }
  }
  function launch(config, sign, angle=0) {
    const e=new Engine({count:2,...config})
    e.x.fill(0); e.y.fill(0)
    e.x.set(modes[0].map((v,i)=>(Math.cos(angle)*v+Math.sin(angle)*modes[1][i]+sign*modes[2][i])/Math.SQRT2))
    e.reference=e.measure()
    return e
  }
  function run(config, n) {
    const pair=[1,-1].map(sign=>launch(config,sign))
    const [plus,minus]=pair
    let power=0,parent=0,leak=0,signal=0,inverse=0,early,late
    for(let k=0;k<=n;k++){
      const t=k*Math.PI/(2*n)
      const p=pair.map(e=>{
        if(k) e.step(t-e.time)
        const coords=['x','y'].map(key=>modes.map(mode=>mode.reduce((s,m,i)=>s+m*e[key][i],0)))
        let residual=0
        for(const [a,key] of ['x','y'].entries())for(let i=0;i<e.length;i++){
          const fit=i<132?modes.reduce((s,m,b)=>s+coords[a][b]*m[i],0):0
          residual+=(e[key][i]-fit)**2
        }
        leak=Math.max(leak,residual)
        return project(e)
      })
      for(let i=0;i<plus.length;i++)
        power=Math.max(power,Math.abs(plus.x[i]**2+plus.y[i]**2-minus.x[i]**2-minus.y[i]**2))
      const parent2=p[0].x.reduce((s,v,i)=>s+(v-p[1].x[i])**2+(p[0].y[i]-p[1].y[i])**2,0)
      parent=Math.max(parent,Math.sqrt(parent2))
      const diff=Array.from({length:8},(_,l)=>plus.ring(0,l>>2,l&3)-minus.ring(0,l>>2,l&3))
      for(const d of diff)signal=Math.max(signal,Math.abs(d-Math.sin(t)**3/Math.SQRT2))
      if(k===n/2)early=diff
      if(k===n)late=diff
    }
    for(let l=0;l<8;l++){
      const alpha=Math.SQRT2*late[l], beta=(alpha-4*early[l])/Math.sqrt(3)
      inverse=Math.max(inverse,Math.hypot(alpha-1,beta))
    }
    return [leak,power,parent,signal,inverse]
  }
  return {launch,run}
})()
if(typeof module!=='undefined')module.exports=Bridge
if(typeof module!=='undefined' && require.main===module){
  const assert=require('node:assert/strict')
  const {run}=Bridge
  console.log('interface kappa max_outside_power max_site_difference max_parent_norm_difference max_signal_error max_inversion_error')
  for(const routing of ['uniform','resolved']) for(const kappa of [0,.25,.5,1]){
    const cfg={interface:routing,kappa,port:0}
    const actual=run(cfg,128), coarse=run(cfg,64)
    actual.forEach((x,i)=>assert(Math.abs(x-coarse[i])<1e-4))
    if(!kappa)assert(actual.every(x=>x<1e-12))
    else {
      assert(actual[0]>1e-6 && actual[3]>1e-6 && actual[4]>1e-6)
      if(routing==='uniform')assert(actual[2]<1e-12)
      else assert(actual[2]>1e-6)
    }
    console.log(routing,kappa,...actual.map(v=>v.toPrecision(6)))
  }
}
