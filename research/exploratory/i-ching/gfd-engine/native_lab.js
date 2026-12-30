/* Executable lab cases. The BBP reference is evaluated only after the event read. */
const NativeLab=(()=>{
  'use strict'
  const node=typeof module!=='undefined'
  const {Engine}=node?require('./engine'):GFD
  const flow=node?require('./native_flow'):NativeFlow
  const series=(name,values)=>({name,values})
  const range=n=>Array.from({length:n},(_,i)=>i)
  function single(){
    const replay={seed:'tile',count:1,mode:'fine'}
    const e=new Engine(replay),q=flow.projection(e).power
    const x=range(161).map(i=>i/25),whole=[],mode=[],fraction=[]
    for(const t of x){
      if(t)e.step(t-e.time)
      const p=flow.projection(e)
      whole.push(flow.measure(e).D);mode.push(p.D/q);fraction.push(p.power/e.reference.norm)
    }
    const time=flow.events(replay,2)[1].time,signed=flow.events(replay,2,.05,'signed')[1].time
    return {x,replay,xlabel:'Model time',ylabel:'Normalized signal',
      series:[series('Whole cell',whole),series('Pascal',mode),series('Power share',fraction)],
      stats:[['Signed share','1 / 24'],['First total peak',time.toFixed(6)],['First signed peak',signed.toFixed(6)]],
      setup:'Excite a single TetB tile, word 123. Compare the chamber power difference with its signed component. Each difference is divided by its own initial power. Detect peaks independently from the time derivative.',
      finding:'The signed projection oscillates regularly. It carries only one twenty-fourth of the power. The other modes shift the peaks of the whole cell.',
      limit:'This is a filtered observation of a linear cell. A tile with a repeated digit has zero overlap with this clock.'}
  }
  function spacing(){
    const replay={seed:'transfer',count:1,mode:'fine'},x=range(8).map(i=>i+1)
    const seriesList=[['Isolated',{}],['Contact g=1',{g:1}],['Pair, port 1',{count:2,port:1}]].map(([label,cfg])=>{
      const data=flow.events(cfg,9)
      return series(label,x.map(i=>data[i].time-data[i-1].time))
    })
    return {x,replay,series:seriesList,xlabel:'Tick',ylabel:'Interval between extrema',
      stats:seriesList.map(r=>[r.name+' · first',r.values[0].toFixed(6)]),
      setup:'Launch signed transfer in cell 0. Bracket zero crossings of the chamber power derivative with a 0.05 scan step, then refine each by 40 bisections. The coupled control has an empty resolved neighbour.',
      finding:'The isolated cell alternates between complete transfers. Contact changes the spacing. Resolved coupling makes the intervals vary.',
      limit:'The isolated field repeats up to an overall phase after two events. These ticks alone cannot distinguish eight positions.'}
  }
  function adjacent(){
    const replay={seed:'transfer',count:2,mode:'fine',port:1}
    const data=flow.events(replay,17),x=range(data.length)
    const seriesList=[series('Outside 0',data.map(s=>s.delta[0])),series('Outside 1',data.map(s=>s.delta[1])),
      series('Top–middle',data.map(s=>s.xy)),series('Middle–base',data.map(s=>s.yz))]
    const residual=Math.min(...data.map(s=>Math.hypot(...s.delta)))
    return {x,replay,series:seriesList,xlabel:'Imbalance extremum',ylabel:'Mixed difference in digit power',
      stats:[['Port','1'],['Events',String(x.length)],['Min residual',residual.toFixed(6)]],
      setup:'Group tile powers by the upper minus lower trigram modulo eight, conditioned on tile power in the source cell. Compare the outer-line mixed differences at both middle-bit values with the adjacent differences at spectator bit zero.',
      finding:'Neighbouring lines interact, and the two outside differences never vanish together in these samples. The measured digit weights fail the adjacent-only test.',
      limit:'This tests a specified intensity measurement. The exact one-port theorem covers joint adjacency and nonzero BBP weights for the signed launch.'}
  }
  function traversal(){
    const clock=flow.root(336),decoded=flow.decode(clock)
    const reference=(node?require('./core_clock'):CoreClock).walk().steps
    const steps=decoded.steps.slice(0,reference.length),x=steps.map(s=>s.n)
    const matches=steps.filter((s,i)=>s.digit===reference[i].digit&&s.a===reference[i].a&&s.b===reference[i].b).length
    if(matches!==reference.length||decoded.closure!==steps.length)throw Error('Independent walk mismatch')
    return {x,xlabel:'Octal place',ylabel:'Number of distinct pairs',
      series:[series('Event root',steps.map(s=>s.size)),series('BBP check',reference.map(s=>s.size))],
      stats:[['Matched',matches+' / '+steps.length],['First coverage',String(decoded.closure)],['Data bits',String(3*steps.length)]],
      setup:'Verify the two-mode reduction of the actual matrix. Enclose the scaled first extremum with integer bounds. Convert the common prefix to octal and add each digit modulo eight. Then check against the BBP extractor.',
      finding:'Both curves coincide. The exact transfer angle supplies the same digits as BBP without using a stored digit sequence.',
      limit:'The high-precision calculation and base-eight register are external operations. This does not show a field packet moving between those tiles.',clock,steps}
  }
  return {native:[
    {label:'Clock inside one tile',run:single},
    {label:'Contact and clock drift',run:spacing},
    {label:'Adjacent and outer lines',run:adjacent},
    {label:'From an extremum to 64 pairs',run:traversal}]}
})()
if(typeof module!=='undefined')module.exports=NativeLab
