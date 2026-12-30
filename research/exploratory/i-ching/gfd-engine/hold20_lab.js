const HoldLab20=(()=>{
  'use strict'
  const node=typeof module!=='undefined',d=node?require('./hold20_data'):HoldData20,p=node?require('./hold20'):Hold20
  const A=d.pair4,B=d.single4
  const threshold='An unknown global phase is allowed. A worst-pair distance above 0.010 guarantees recovery at 0.5% bounded error relative to the initial field norm.'
  const post='Continue from time 8 with the original field, only the receiver, or only the surrounding field. Each branch uses the native equations after the intervention.'
  function graph(label,x,series,ylabel,setup,finding,limit,stats,xlabel='Elapsed model time'){
    return {label,x,series:Object.entries(series).map(([name,values])=>({name,values})),ylabel,xlabel,setup,finding,limit,stats}
  }
  const standard=[['Cells','83'],['Capture','8'],['Receiver','21']]
  const q=A.capture
  function branches(label,K,finding){
    return graph(label,K.held.t,{'Connected':K.free.child,'Receiver only':K.held.child,'Exterior only':K.empty.child,'Threshold':K.held.t.map(()=>.01)},'Child separation',post,finding,threshold,standard)
  }
  function pulse(t){
    const v=d.pulse4.rows.filter(q=>q.t===t)
    return graph(t?'Clocks after release':'Clocks at capture',v.map(q=>q.word),
      {'Signed':v.map(q=>q.ppm[0]),'Flip (0,1)':v.map(q=>q.ppm[1]),'Flip (1,0)':v.map(q=>q.ppm[2])},
      'Rate deficit (ppm)','Launch three weak phase-averaged clocks at site 6 after clearing the exterior at capture. Wait '+t+' time units before injection.',
      'The two reversed probes shift in opposite directions relative to their own vacuum peaks.',
      'These are first partial peaks in separate probe runs. Timing alone does not establish a universal lapse.',standard,'Message index')
  }
  const x=d.repeat.native.map(q=>q.round)
  const avg=v=>v.reduce((s,x)=>s+x,0)/v.length
  return {retention:[
    {label:'Read the reflection',run:()=>{
      const [a,b]=p.live()
      return graph('Read the reflection',q.t.slice(0,21),{'Equal bits':a,'Different bits':b},'Even amplitude',
        'Move the captured cell to a fresh 17-cell lattice and evolve it. Measure the part unchanged by swapping labels 0 and 1.',
        'Equal inputs stay dark in this read. Unequal inputs give a signal.',
        'The transmitters used a common phase. A phase offset can change this classification.',[['Cells','17'],['Equal','00'],['Unequal','01']])
    }},
    branches('Two separate senders',A,'Two independently prepared bits remain distinguishable after clearing the surroundings. The surroundings can also restore the message to an emptied cell.'),
    branches('One three-bit sender',B,'The three-bit read falls below threshold after clearing the surroundings. The two launch geometries have different distances and energies.'),
    graph('Long release',A.long.t,{'Child':A.long.child,'Parent':A.long.parent,'Face':A.long.face},'Message separation',post,
      'The two-bit child signal survives through elapsed time 32. Coarser projections retain less.',
      'These sampled trajectories cover a finite time in a finite lattice.',standard),
    graph('Independent inputs',q.t,{'Native':q.mixed,'Linear':d.linear.mixed},'Mixed amplitude',
      'Take the norm of the alternating four-message sum divided by four times the source norm.',
      'Independent contributions cancel in the linear control. The contact force produces a mixed response.',
      'This phase-sensitive combination uses four experiments. It is not a local decoder.',standard),
    graph('Repeated clearing',x,{'Native':d.repeat.native.map(q=>avg(q.power)),'Linear':d.repeat.linear.map(q=>avg(q.power)),'Larger':d.repeat.larger.map(q=>avg(q.power))},
      'Mean retained power','Move cell 21 to a new lattice. Clear its exterior after each two-unit interval.',
      'The intervention removes power at every round, including in the linear control.',
      'Clearing is an imposed operation. The native Hamiltonian conserves total power.',[['Rounds','8'],['Interval','2'],['Cells','17 / 41']],'Round'),
    pulse(0),pulse(8)
  ]}
})()
if(typeof module!=='undefined')module.exports=HoldLab20
