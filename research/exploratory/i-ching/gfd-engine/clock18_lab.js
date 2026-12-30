const Clock18Lab=(()=>{
  'use strict'
  const p=typeof module==='undefined'?Closure18:require('./closure18')
  const d=typeof module==='undefined'?Clock18Data:require('./clock18_data')
  const fmt=x=>x.toPrecision(5)
  function graph(rows,key,xlabel,ylabel,series,stats,setup,finding,limit){
    return {x:rows.map(q=>q[key]),xlabel,ylabel,stats,setup,finding,limit,
      series:series.map(([name,k])=>({name,values:rows.map(typeof k==='function'?k:q=>q[k])}))}
  }
  const live=(label,run)=>({label,run})
  const saved=(label,...args)=>({label,...graph(...args)})
  const clocks=scale=>graph(p.trace(.92566,scale),'t','Model time','Normalized read',
    [['Pascal arrival','arr'],['Reference','ref']],
    [['Radius','0.92566'],['Power','32'],['Energy','152']],
    'Launch two simultaneous signals. Read the signed A projection and the normalized intensity contrast at A000. '+(scale===1?'Use native time.':'For this control advance all degrees of freedom at half speed.'),
    scale===1?'The heavily occupied signed channel takes about five reference intervals to arrive.':'An imposed common rescaling slows both readings by the same factor.',
    'The reference occupies tiles outside the nonlinear contacts. The test checks a common time multiplier.')
  const t=d.ticks.rows,o=d.open.rows,w=d.work.rows,b=d.throat.rows,a=d.lapse.phases,m=d.motion.rows,g=d.gravity.rows
  return {timing:[
    live('Two clocks in one cell',()=>clocks(1)),
    live('Common slowdown control',()=>clocks(.5)),
    live('Transfer and return',()=>{
      const rows=t.map(q=>p.peak(q.R))
      return graph(rows,'R','Initial radius','Time to first A peak',[['First peak','peak'],['Return',q=>2*q.peak]],
        [['Critical',p.critical().toFixed(7)],['At 0.92566',fmt(rows[17].peak)],['At 0.92568',fmt(rows[18].peak)]],
        'Detect the first flux reversal in the isolated nonlinear cell. The return takes twice as long.',
        'The first peak changes from complete exchange to partial reflection. The critical interval diverges.',
        'The exact critical point is excluded. The curve connects sampled points across a singularity.')
    }),
    live('Rephase four pairs',()=>graph(w.map(q=>({...p.peak(.5,1,q.theta),theta:q.theta})),'theta','Mark angle (rad)','Fraction arriving',
      [['A peak','share']],[['Power','6'],['Active pairs','12'],['Rephased','4']],
      'Rotate both members of four signed pairs at fixed initial radii and energy.',
      'The original signed launch transfers fully. A mark changes transfer efficiency without changing initial tile powers.',
      'A partial peak does not count as a full registration.')),
    saved('Completion rate',t,'R','Contact radius','Rate or fraction',
      [['Completions','rate'],['Peak share','share']],[['Threshold',d.ticks.critical.toFixed(7)],['Clock','Arrival'],['At 0.92566',fmt(t[17].rate)]],
      'Integrate the exact first integral and count intact transfers relative to the small-amplitude rate.',
      'Above the threshold the completed-transfer rate vanishes. Partial oscillations persist.',
      'Zero completions is not evidence of stopped proper time.'),
    saved('Open the ports',o,'R','Contact radius','Power fraction at first peak',
      [['Isolated A','maximum'],['17 cells A','share'],['Outside center','escaped']],[['Cells','17'],['At 0.92566',fmt(o[10].share)],['At 0.92568',fmt(o[11].share)]],
      'Release the signed chamber at the center of a diamond ball. Integrate all neighbors and compare with isolation.',
      'Near the isolated threshold, the connected field reaches about 81% on either side.',
      'Later revivals are separate from the first peak.'),
    saved('Three snapshots',w,'theta','Mark angle (rad)','Register dimension',
      [['Linear','linearDimension'],['Nonlinear','dimension']],[['Snapshots','3'],['Linear','19'],['With contact','21']],
      'Sample eight central amplitudes at 0.15, 0.30 and 0.45 and measure ranks in three invariant blocks.',
      'Nonlinear motion opens the full rank pattern for each tested nonzero mark. Transfer times still differ.',
      'Dimension describes the space with the measured ranks. Zero denotes an empty read.'),
    saved('Field Origin test',b,'gain','Origin coupling fraction','Time to first A peak',
      [['Signed','signed'],['One flip','flipped'],['Unsigned','even']],[['Signed',fmt(b[10].signed)],['Flipped',fmt(b[10].flipped)],['Unsigned',fmt(b[10].even)]],
      'Scale only the links to the four Field Origin coordinates. Gain one is the native model.',
      'The signed pattern bypasses the Origin. Other preparations respond to the change.',
      'Removing links is a diagnostic intervention. Most peaks are incomplete.'),
    saved('Local clock shift',a,'theta','Launch phase (rad)','Rate deficit (ppm)',
      [['Near',q=>(1-q.near)*1e6],['Far',q=>(1-q.far)*1e6]],[['Carrier μ','48'],['Near ppm',fmt((1-a[0].near)*1e6)],['Far ppm',fmt((1-a[0].far)*1e6)]],
      'Time the first local signed peak in a weak pulse. Divide its vacuum time by its time beside a stationary source.',
      'The near response is slower. The inferred rate depends on pulse phase.',
      'A site-dependent delay does not establish universal clock dilation.'),
    saved('Rest release',m,'t','Model time','Excess centroid acceleration',
      [['A','accA'],['B','accB'],['A rotated','quarterA'],['B rotated','quarterB']],[['Bond slope',fmt(d.motion.slope)],['A at zero',fmt(m[0].accA)],['B at zero',fmt(m[0].accB)]],
      'Launch matched TIME packets at rest between sites 1 and 5. Subtract vacuum accelerations and repeat at a quarter turn.',
      'The clock gradient predicts inward motion. Centroid responses depend on internal state and phase.',
      'Initial shifts here are from local exchange. See the separate intersite transport control in the report.'),
    saved('Two beat shifts',g,'k','Wave number','Change in log rate per drive',
      [['Even','plus'],['Odd','minus']],[['At 0.001','Log shifts'],['Even',fmt(g[0].plus)],['Odd',fmt(g[0].minus)]],
      'Differentiate two first-peak times in a periodic background of power 6 under the same weak static energy drive.',
      'The signed beats shift in opposite directions even at long wavelengths.',
      'These are linear responses to a held energy-shaped drive.'),
    saved('Long-range clock test',g,'k','Wave number','Normalized k² response',
      [['Even',q=>q.polePlus/g.at(-1).polePlus],['Odd',q=>q.poleMinus/g.at(-1).poleMinus],['Phase',q=>q.phase/g.at(-1).phase]],
      [['At 0.001','Raw k² values'],['Even',fmt(g[0].polePlus)],['Phase',fmt(g[0].phase)]],
      'Multiply each response by k² and normalize by its own scaled value at k = 0.1. A 1/r tail needs a nonzero limit.',
      'The phase control has a pole. Both clock signals lack it on this branch.',
      'The phase control requires an external phase reference. All values use model units.')
  ]}
})()
if(typeof module!=='undefined')module.exports=Clock18Lab
