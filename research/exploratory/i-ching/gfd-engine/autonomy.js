/* Unforced face selection in the full GFD64 cell. */
const Autonomy=(()=>{
  'use strict'
  const {Engine,D,read64}=typeof module==='undefined'?GFD:require('./engine')
  const range=a=>Math.max(...a)-Math.min(...a)
  const peak=a=>Math.max(...a.map(Math.abs))
  const sci=x=>x.toExponential(2)
  const percent=x=>x.toFixed(3)+'%'

  // All preparations are real. A hidden term has zero mean over each
  // quartet, so it leaves the normalized parent amplitudes unchanged.
  function prepare(seed,g=1,pattern=null){
    const e=new Engine({seed,g})
    if(pattern!==null){
      if(seed!=='pulse'||(pattern!=='face'&&!D.includes(pattern)))throw Error('Unknown child pattern')
      for(let i=64;i<128;i++){
        const {u,f}=e.local.nodes[i],label=pattern==='face'?f:pattern
        e.x[i]+=(4*Number(u===label)-1)/8
      }
      e.reference=e.measure()
      e.initial=e.snapshot()
    }
    return e
  }
  function sample(e){
    const m=e.measure(),norm=e.reference.norm
    if(Math.abs(m.norm-norm)>1e-9||Math.abs(m.energy-e.reference.energy)>1e-9)
      throw Error('Unforced trajectory drift')
    let x=0,y=0
    for(let i=0;i<64;i++){
      const c=e.local.nodes[i].chi
      x+=c*(e.x[i]-e.x[64+i])
      y+=c*(e.y[i]-e.y[64+i])
    }
    const loops=D.map(f=>e.ring(0,1,f))
    const faces=D.map(f=>{
      let p=0
      for(let i=64+16*f;i<80+16*f;i++)p+=e.x[i]**2+e.y[i]**2
      return 100*p/norm
    })
    const detail=read64(e.x,e.y,0)[3]+read64(e.x,e.y,64)[3]
    return {loops,faces,detail:100*detail/norm,signed:100*m.signed/norm,
            opposite:100*(x*x+y*y)/(48*norm)}
  }
  function chart(runs,names,extract){
    const x=Array.from({length:121},(_,k)=>k/20)
    const series=names.map(name=>({name,values:[]}))
    x.forEach((t,k)=>{
      if(k)for(const e of runs)e.step(.05)
      extract(...runs.map(sample)).forEach((v,j)=>series[j].values.push(v))
    })
    return {x,xlabel:'Model time',series}
  }
  function unforced(){
    const runs=[prepare('origin'),prepare('pulse'),prepare('pulse',0)]
    // At g=1 Jensen's inequality puts a floor on the energy of a
    // wholly signed pair aχ,bχ at fixed norm (GFD64 current.py).
    const {norm,energy}=runs[1].reference,r=Math.sqrt(norm/48)
    const minimum=1+96*(-Math.log1p(-r)-r-r*r/2)/norm
    if(!(energy/norm<minimum))throw Error('Signed energy exclusion failed')
    let originDetail=0,contrast=0
    const data=chart(runs,['Contrast · signed','Contrast · opposite signed','Linear · signed','Origin · signed'],
      (origin,contrastRun,linear)=>{
        originDetail=Math.max(originDetail,origin.detail)
        for(const m of [origin,contrastRun,linear]){
          contrast=Math.max(contrast,range(m.loops))
          if(range(m.faces)>1e-9||peak(m.loops)>1e-9)throw Error('Face symmetry lost')
        }
        if(Math.max(origin.signed,linear.signed)>1e-9)throw Error('Forbidden signed power')
        return [contrastRun.signed,contrastRun.opposite,linear.signed,origin.signed]
      })
    return {...data,ylabel:'Fraction of initial norm (%)',
      stats:[['Peak signed',percent(peak(data.series[0].values))],['Origin detail',percent(originDetail)],['Max loop spread',sci(contrast)]],
      setup:'One cell, ω = 0. Compare a scalar origin pulse and a real TetB contrast with uniform children at g = 1. Repeat the contrast at g = 0. No signed orbit or phase kick is supplied.',
      finding:'The contact interaction generates some signed power, including the opposite-chamber component. All four face currents remain zero within numerical precision.',
      limit:'The opposite component is part of the signed total. The contrast has energy per norm '+(energy/norm).toFixed(4)+'. A wholly signed state requires at least '+minimum.toFixed(4)+' at this norm.'}
  }
  function hidden(){
    const runs=[prepare('pulse',1,'face'),...D.map(a=>prepare('pulse',1,a))]
    let error=0,spread=0,commonPeak=0
    const data=chart(runs,D.map(a=>'Child label '+a),(common,...marked)=>{
      commonPeak=Math.max(commonPeak,peak(common.loops))
      error=Math.max(error,range(common.loops),range(common.faces))
      for(const a of D)for(const f of D){
        const delta=marked[a].loops[f]-marked[0].loops[f^a]
        const dp=marked[a].faces[f]-marked[0].faces[f^a]
        error=Math.max(error,Math.abs(delta),Math.abs(dp))
      }
      const time=marked.map(m=>m.loops[0])
      spread=Math.max(spread,range(time))
      return time
    })
    if(error>1e-9)throw Error('Permutation control failed')
    return {...data,ylabel:'TetB TIME loop current',
      stats:[['Peak spread',spread.toFixed(4)],['Shared loop peak',commonPeak.toFixed(4)],['Relabel error',sci(error)]],
      setup:'At g = 1, ω = 0, add a real child pattern with zero parent mean to the same TetB contrast. Move the preferred child label through 0–3. A fifth control follows the face label instead.',
      finding:'Equal initial parent amplitudes can give different TIME currents. Moving the child pattern permutes the four face readings. The control can circulate equally on all faces.',
      limit:'The choice of child label already breaks symmetry in each colored trial. This is a sensitivity test. Autonomous TIME selection remains unestablished.'}
  }
  return {autonomy:[
    {label:'Does signed power pick TIME?',run:unforced},
    {label:'Move the hidden child pattern',run:hidden}
  ],autonomyAudit:{prepare,sample}}
})()
if(typeof module!=='undefined')module.exports=Autonomy
