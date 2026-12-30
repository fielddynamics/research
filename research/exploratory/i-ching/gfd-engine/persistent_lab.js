const PersistentLab=(()=>{
  'use strict'
  const p=typeof module==='undefined'?Persistent:require('./persistent')
  const d=typeof module==='undefined'?PersistentData:require('./persistent_data')
  const fmt=x=>x.toPrecision(5)
  function graph(rows,key,xlabel,ylabel,series,stats,setup,finding,limit){
    return {x:rows.map(q=>q[key]),xlabel,ylabel,stats,setup,finding,limit,
      series:series.map(([name,k])=>({name,values:rows.map(typeof k==='function'?k:q=>q[k])}))}
  }
  const live=(label,run)=>({label,run})
  const saved=(label,...args)=>({label,...graph(...args)})
  const m=d.modes,v=d.energy.vortex,w=d.wave
  return {persistent:[
    live('Power trapping',()=>graph(d.trap.scan.map(q=>p.floor(q.R)),'R','Initial radius','Energy per power',
      [['Launch','energy'],['Half-power ceiling','cap']],
      [['Crossing',fmt(d.trap.threshold)],['At 0.98','Lower bound'],['B share',fmt(p.floor(.98).lower)]],
      'Start with the 24 alternating Pascal signs at one B chamber. Compare conserved energy per power with its upper bound if half of the power left that chamber.',
      'Above the crossing, conservation and exact tetrahedral symmetry prevent the B share from reaching one half.',
      'A sufficient condition for this family. Lower radii may also trap power.')),
    live('Release the signed words',()=>{
      const a=p.bare(.98),b=p.bare(.5)
      return graph(a.map((q,i)=>({...q,weak:b[i].share})),'t','Time','Central B power fraction',
        [['Radius 0.98','share'],['Radius 0.50','weak']],
        [['Cells','17'],['High minimum',fmt(Math.min(...a.map(q=>q.share)))],['Low minimum',fmt(Math.min(...b.map(q=>q.share)))]],
        'Use the same 24 signs on the resolved lattice and release at two radii without a drive.',
        'The higher radius retains almost all power in the central B chamber through this interval.',
        'A high retained fraction does not determine the strength or range of a force.')
    }),
    live('Localized stationary field',()=>{
      const a=Array.from({length:13},(_,i)=>{
        const mu=24+2*i,{e,residual}=p.localized(mu),q=e.measure().cells
        return {mu,residual,near:Math.log10(Math.sqrt(q.slice(1,5).reduce((s,x)=>s+x))),far:Math.log10(Math.sqrt(q.slice(5).reduce((s,x)=>s+x)))}
      })
      return graph(a,'mu','Rotation frequency','log₁₀ shell norm',[['One bond','near'],['Two bonds','far']],
        [['Cells','17'],['Highest μ','48'],['Residual',fmt(Math.max(...a.map(q=>q.residual)))]],
        'Solve the nonlinear fixed point at each frequency. The center follows the alternating Pascal pattern while neighboring cells adjust.',
        'The field amplitude drops rapidly with distance and with increasing frequency.',
        'The carrier profile measures localization. It is distinct from a static susceptibility.')
    }),
    live('TIME ring release',()=>graph(p.replay(30),'t','Time','Absolute field error',
      [['Full state','error']],[['Frequency','30'],['Winding','−5'],['Edges','12']],
      'Release the certified circulating pair and compare every complex amplitude with the stationary rotating solution.',
      'The current persists after release. Every edge has the same current direction.',
      'The seed sets the orientation. Its conjugate carries the opposite current.')),
    saved('Staggered wave',w.rows,'t','Time','Relative deviation',
      [['Nonlinear','error'],['Predicted','linear'],['Unperturbed','reference']],
      [['Layers','24'],['Growth rate',fmt(w.growth)],['Amplification',fmt(w.rows.at(-1).error/w.epsilon)]],
      'Perturb an unforced real period-four carrier by its growing sideband at π/12.',
      'The measured deviation follows exponential growth while the exact preparation retains its contrast.',
      'The same carrier is unstable to long transverse waves.'),
    saved('Directional instability',m.pattern,'k','Wave number','Growth rate',
      [['Axial','axial'],['Transverse','transverse']],[['Power','6'],['First gap',fmt(m.pattern[0].gapX)],['At k = 0','One soft mode']],
      'Diagonalize both quadratures of the staggered state, retaining complex frequencies.',
      'Long transverse waves grow. Axial growth appears at finite wave number.',
      'Sampled axes cannot exclude additional instabilities elsewhere.'),
    saved('Vortex spectrum',m.vortex,'k','Wave number','Absolute frequency',
      [['Phase','soft'],['Next mode','gap']],[['Frequency','30'],['Next mode',fmt(m.vortex[0].gap)],['At k = 0','One soft mode']],
      'Linearize all 264 complex amplitudes of the circulating pair. Track the first two absolute frequencies.',
      'Only the phase mode approaches zero. The second mode retains a finite gap.',
      'These axial samples do not certify stability throughout the zone.'),
    saved('Energy versus phase',v,'k','Wave number','Normalized k² response',
      [['Energy',q=>q.pole/v.at(-1).pole],['Phase',q=>q.phase/v.at(-1).phase]],
      [['At 0.001','Raw k² values'],['Energy',fmt(v[0].pole)],['Phase',fmt(v[0].phase)]],
      'Multiply each static response by squared wave number and normalize separately at k = 0.1. An inverse-distance term requires a nonzero limit.',
      'The energy signal goes to zero. The phase reference retains its pole.',
      'A common phase reference is an external control.'),
    saved('Staggered energy',d.energy.pattern,'k','Wave number','k² times susceptibility',
      [['Energy','pole'],['Phase','phase']],[['Power','6'],['Ray','1, 0, 0'],['At 0.001',fmt(d.energy.pattern[0].pole)]],
      'Apply the energy test to the real period-four branch along its axis.',
      'The tested energy response stays finite as k shrinks.',
      'This stationary branch is unstable. Exceptional zero-stiffness directions require separate analysis.'),
    saved('Phase anisotropy',d.scale.rows,'mu','Frequency','Transverse / parallel stiffness',
      [['Ratio','anisotropy'],['Isotropic',()=>1]],[['Tuned μ',fmt(d.scale.tuned.mu)],['At 30',fmt(d.scale.rows.at(-1).anisotropy)],['Directions','111 and 1−10']],
      'Recompute the phase curvature tensor on the circulating branch.',
      'Leading static phase stiffness becomes isotropic at a tuned frequency.',
      'The model supplies no selection rule for this tuning or inverse-distance energy response there.'),
    saved('Matched probes',d.probe.rows,'t','Time','Excess axial acceleration',
      [['A','accA'],['B','accB']],[['Time','0.5'],['A',fmt(d.probe.rows[100].accA)],['B',fmt(d.probe.rows[100].accB)]],
      'Compare two initially matched weak signals with their own vacuum controls on the localized carrier at frequency 48.',
      'The centroid accelerations can point in opposite directions.',
      'These are wave centroids in model units. Shape changes also move the centroid.'),
    saved('Average over cycles',d.cycles,'cycles','Complete cycles','Mean excess acceleration',
      [['A','a'],['B','b']],[['Phases','32'],['A at 8',fmt(d.cycles.at(-1).a)],['B at 8',fmt(d.cycles.at(-1).b)]],
      'For each initial phase, subtract the vacuum velocity at the end of each window and divide by elapsed time. Average over phase.',
      'The means differ, with opposite signs over eight cycles.',
      'These are cumulative windows on finite clusters. They do not establish an asymptotic law.')
  ]}
})()
if(typeof module!=='undefined')module.exports=PersistentLab
