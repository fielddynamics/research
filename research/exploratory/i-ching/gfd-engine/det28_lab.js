const DetLab28=(()=>{
  'use strict'
  const node=typeof module!=='undefined',d=node?require('./det28_data'):DetData28
  const engine=node?require('./det28'):Det28
  const rows=d.rows,t=rows.map(r=>r.t),field=k=>rows.map(r=>r[k])
  const ids=d.pins.map((_,i)=>i),series=field
  function panel(label,values,ylabel,setup,finding,limit,x=t,xlabel='Model time'){
    return {label,x,xlabel,ylabel,setup,finding,limit,
      series:Object.entries(values).map(([name,values])=>({name,values})),
      stats:[['Chamber','64'],['Contrasts','21'],['Samples',String(x.length)]]}
  }
  return {determinant:[
    {label:'Let the field return',run(){
      const r=engine.returns()
      return panel(this.label,{Free:r.map(a=>a.free),Filtered:r.map(a=>a.watched),Other:r.map(a=>a.bypass)},'Return power',
        'Launch at B₀. After one time unit keep the entire state, the 21 A₁ contrasts or their complement. Read B₀ after one further unit.',
        'Most of the free return uses paths outside the proposed intermediate register.',
        'Amplitudes add coherently. The two filtered powers can interfere.',ids,'Input index')
    }},
    {label:'Block one contrast',run(){
      const r=ids.map(i=>engine.pin(i))
      return panel(this.label,{Received:r.map(a=>a.projected),Site:r.map(a=>a.remote),Origin:r.map(a=>a.origin)},'Power per trial',
        'Clamp a B₀ direction throughout evolution. Launch each remaining input separately and count the missing trial as zero.',
        'All 21 clamps force the volume to zero. The neighboring chamber, site and Origin still receive power.',
        'These are transient transfers. A gravitational source law remains open.',ids,'Blocked index')
    }},
    panel('Test the current',{Pinned:d.pins.map(a=>a.current),Free:ids.map(()=>d.base.current)},'Inward current',
      'Measure the rate of change of total power on the second site at time 1.',
      'Each clamp leaves a positive inward current at this time.',
      'A transient current cannot establish a sustained source.',ids,'Blocked index'),
    panel('Rotate the blocked basis',{Singer:d.pins.map(a=>a.projected),Cosine:d.rotated.map(a=>a.projected)},'Projected power',
      'Repeat the 21 clamps in a real orthonormal cosine basis.',
      'Both bases retain transfer power despite the missing dimension.',
      'Index labels represent different physical constraints in each basis.',ids,'Blocked index'),
    panel('Compare the return volumes',{Free:series('complete'),Filtered:series('watched')},'log₁₀ volume²',
      'Read the 21-dimensional B₀ return with or without the A₁ filter halfway through.',
      'Serial determinant multiplication applies to the filtered trajectory.',
      'The filter removes the complement without renormalizing.',t,'Half duration'),
    panel('Resolve the other paths',{Free:series('freePower'),Filtered:series('watchedPower'),Other:series('bypassPower')},'Mean return',
      'Average return powers for the same experiment across all inputs.',
      'The free curve includes interference with the complement.',
      'The complement can include power that never left the sending site.',t,'Half duration'),
    panel('Read the grade losses',{First:series('first'),Middle:series('middle').map(a=>a/4),Last:series('last').map(a=>a/16)},'Loss per input',
      'Average the diagonal of minus log₁₀ of the power matrix in each grade.',
      'The loss per direction depends on the grade and the clock.',
      'This matrix logarithm is an extra measurement choice.'),
    panel('Test the topology ratio',{Weighted:series('ratio'),Counts:t.map(()=>17/13)},'Ratio',
      'Compare outer losses divided by signed losses against the equal-weight topology prediction.',
      'The weighted ratio varies across the reference.',
      'The weighting is a diagnostic extension of the topology formula.')
  ]}
})()
if(typeof module!=='undefined')module.exports=DetLab28
