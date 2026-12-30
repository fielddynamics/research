const SelectionLab=(()=>{
  'use strict'
  const s=typeof module==='undefined'?Selection:require('./selection')
  const curve=(name,r,f)=>({name,values:r.map(f)})
  const f=n=>n.toFixed(6)
  function launch(){
    const r=s.loopTrace('tile102',320),m=r[304],j=r.findIndex(t=>t.positive===12)
    return {x:r.map(t=>t.time),xlabel:'Model time',ylabel:'Bond current',
      replayTime:7.6,replay:{seed:'tile102',mode:'fine',count:1},
      series:[curve('Minimum edge',r,t=>t.min),curve('Maximum edge',r,t=>t.max),curve('Mean edge',r,t=>t.current/12)],
      stats:[['At t = 7.6',m.positive+' / 12 forward'],['Winding',String(m.winding)],['Loop sum',f(m.current)]],
      setup:'Launch one real unit amplitude on B310, hexagram word 102 on the Yang Hui shell. At each sample inspect all 12 oriented TIME edges. A positive minimum means they all flow forward.',
      finding:'The first sampled all-forward frame is at '+r[j].time+'. The transient winds three times at 7.6, with nonzero central power.',
      limit:'This case was identified in a scan. It is a transient graph circulation, with no imposed phase twist. Replay advances directly to 7.6.'}
  }
  function persistent(){
    const r=s.loopTrace('whirl'),b=s.loopTrace('reverseWhirl'),c=s.loopTrace('transfer')
    return {x:r.map(t=>t.time),xlabel:'Model time',ylabel:'Oriented loop current',
      replay:{mode:'fine',seed:'whirl',count:1},
      stats:[['Winding',String(r[0].winding)],['Forward',r[0].positive+' / 12'],['Min edge',f(r[0].min)]],
      series:[curve('Vortex +',r,t=>t.current),curve('Vortex −',b,t=>t.current),curve('Exchange',c,t=>t.current)],
      setup:'Project a three-phase seed onto the isolated linear eigenspace near 1.414. Compare its conjugate and the signed Pascal transfer in the same orientation.',
      finding:'The two vortices have equal powers and opposite currents. The complete exchange has no within-chamber current.',
      limit:'The stationary vortex is prepared. Its phase winding uses the native real hopping convention. A phase is undefined at a node.'}
  }
  function signal(){
    const r=s.sweep(),moving=r.slice(1,-1),best=moving.reduce((a,b)=>a.efficiency>b.efficiency?a:b)
    return {x:moving.map(q=>q.p),xlabel:'Odd mode power fraction',ylabel:'Normalized readout',
      series:[curve('8 variance',moving,q=>8*q.ac),curve('Efficiency',moving,q=>q.efficiency/best.efficiency),curve('Swing²',moving,q=>q.swing**2)],
      stats:[['Best fraction',f(best.p)],['Variance',f(best.ac)],['Length',f(best.length)]],
      setup:'Recover the signed pattern. Sample 48 powers in one measured cycle. Maximize variance of the A power fraction per unit ray length. Peak-normalize efficiency for the chart.',
      finding:'The variance score picks full exchange. The two power curves coincide. The energy fixes the initial fraction for every linear run.',
      limit:'A readout can rank trajectories. The unforced equations do not perform that optimization.'}
  }
  function contact(){
    const r=Array.from({length:31},(_,i)=>s.response((i+1)/40))
    const err=Math.max(...r.map(q=>Math.max(Math.abs(q.drained-q.m),Math.abs(q.bound-q.m))))
    return {x:r.map(q=>q.m),xlabel:'Tile amplitude m',ylabel:'Local response',
      series:[curve('Phase shift',r,q=>q.x0),curve('Stiffness',r,q=>q.x1)],
      stats:[['Inverse error',err.toExponential(2)],['Ω² at 0.60',f(r[23].omega2)],['Ω² at 0.65',f(r[25].omega2)]],
      setup:'Measure the nonlinear phase shift and the initial curvature of a small imbalance in opposite signed chambers at unit contact strength. Invert both response functions afterward.',
      finding:'The drained and bound formulas recover the same amplitude from different signals. The opposite state becomes unstable as its squared frequency changes sign.',
      limit:'The contact law was supplied. Neither horizontal nor vertical axis measures gravitational acceleration.'}
  }
  function gravity(){
    const r=s.trial()
    return {x:r.x,xlabel:'Model time',ylabel:'Trial coupling',
      series:r.series.map((values,j)=>({name:j?'Quarter turn':'In phase',values})),
      stats:[['In phase',f(r.series[0].at(-1))],['Quarter turn',f(r.series[1].at(-1))],['Open cells','17']],
      setup:'Compare differential probe acceleration with and without a unit source in a neighbouring cell. Multiply the source-induced acceleration by initial distance squared and divide by source power.',
      finding:'The trial coupling changes sign with the phase of the probe. A single positive gravitational constant would fail this test.',
      limit:'The source moves and the cluster is finite. This tests a transient proxy in model units at contact strength one.'}
  }
  function receiver(){
    const r=s.receiver()
    return {x:r.map(q=>q.t),xlabel:'Receiving time',ylabel:'Power fraction',
      series:[curve('Best odd share',r,q=>q.p),curve('Received',r,q=>q.best),curve('Balanced',r,q=>q.balanced)],
      stats:[['Best odd · t = 1',f(r[9].p)],['t = 3',f(r[29].p)],['t = 10',f(r[99].p)]],
      setup:'Connect two resolved cells. Evolve a unit launch on each signed eigenmode independently. Optimize the actual power received over all complex mixtures at each time. Balanced holds the odd share at half and optimizes phase.',
      finding:'The best odd share varies with the receiving time. A real receiving cell rewards different preparations from the isolated chamber meter.',
      limit:'Each time has its own optimum. The curves describe a family of initial states. The uniform interface transmits none of these modes.'}
  }
  function pole(){
    const api=typeof module==='undefined'?GravityPole:require('./gravity_pole')
    const {energy,curvature,rows}=api.measure()
    return {x:rows.map((_,j)=>j+1),xlabel:'Source index',ylabel:'Pole coefficient',
      series:[curve('Amplitude',rows,r=>r.amplitude),curve('Intensity',rows,r=>r.density)],
      stats:[['Band edge',f(energy)],['Curvature',f(curvature)],['Scalar',f(rows[0].amplitude)]],
      setup:'Drive the periodic lattice at its lowest band edge. Measure the coefficient of the inverse momentum squared response for 1 origin, 2 word 102, 3 signed transfer, 4 positive vortex, 5 negative vortex. Compare unit field amplitude to a unit-sum intensity source.',
      finding:'The scalar origin excites the long-range response. Signed exchange and the two vortices lose the pole under amplitude coupling. Intensity coupling restores it for these sources.',
      limit:'An inverse-distance envelope requires tuning and a source rule. This is a linear susceptibility in model units. It supplies no Newton constant.'}
  }
  return {selection:[{label:'Vortex from one tile',run:launch},{label:'Persistent vortex',run:persistent},
    {label:'Power fluctuations',run:signal},{label:'Local response',run:contact},{label:'Gravity test',run:gravity},{label:'Receiving cell',run:receiver},{label:'Gravity at a band edge',run:pole}]}
})()
if(typeof module!=='undefined')module.exports=SelectionLab
