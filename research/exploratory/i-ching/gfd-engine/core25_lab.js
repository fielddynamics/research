const CoreLab25=(()=>{
  'use strict'
  const node=typeof module!=='undefined',d=node?require('./core25_data'):CoreData25,p=node?require('./core25'):Core25
  const a=d.main[5],b=d.main[3],c=d.controls,f=d.probe.reflection.rows
  const src='Integrated phase source',acc='Excess centroid acceleration'
  const changes=x=>x.filter((_,i)=>!(i%96)).slice(1).map((v,i)=>(v-x[96*i])/12)
  function panel(label,x,values,ylabel,setup,finding,limit,count='147',launch='Cropped vortex'){
    return {label,x,xlabel:'Model time',series:Object.entries(values).map(([name,values])=>({name,values})),ylabel,setup,finding,limit,
      stats:[['Cells',count],['Launch',launch],['Samples',String(x.length)]]}
  }
  return {hourglass:[
    {label:'Release the throat',run(){
      const e=p.launch(),t=Array.from({length:101},(_,i)=>i/1000)
      const rows=t.map(v=>{if(v)e.step(.001);return p.read(e)})
      return panel(this.label,t,{'A to Origin':rows.map(r=>r.inlet),'Origin to B':rows.map(r=>r.outlet)},'Current',
        'Release one rescaled site of the periodic TIME vortex into a 17-cell vacuum. Track both sides of the Origin.',
        'The outlet changes sign near 0.015. The two sides can both feed the Origin.',
        'This preparation omits the periodic neighbors. The Origin is one proposed throat.','17')
    }},
    panel('Enclose the source',a.t,{'Core':a.source[0],'5 cells':a.source[1],'17 cells':a.source[2]},src,
      'Release on a real periodic carrier. Integrate the nonlinear phase source inside three nested regions.',
      'Most of the accumulated response forms early. The curves bend and partly reverse.',
      'The vertical coordinate is an integral. Its slope is the instantaneous source.'),
    panel('Source by time interval',[12,24,36,48,60,72],{'Core':changes(a.source[0]),'5 cells':changes(a.source[1]),'17 cells':changes(a.source[2])},'Mean source',
      'Average the source over disjoint intervals of length 12. Each point marks the end of an interval.',
      'The mean drops in magnitude and changes sign after the initial response.',
      'This finite observation cannot rule out a smaller long-term effect.'),
    panel('Where the power went',a.t,{Lost:a.power[0].map(v=>a.power[0][0]-v),Outward:a.flux[0],Source:a.source[0].map(v=>2*v)},'Perturbation power',
      'Integrate twice the phase source and the outward current independently across the core boundary.',
      'The two contributions add to the loss of perturbation power. Most of the loss is transport.',
      'These currents refer to the disturbance relative to the carrier.'),
    panel('Move the boundary',a.t,{'41 cells':b.power[0],'147 cells':a.power[0]},'Core perturbation power',
      'Hold the exterior at the periodic carrier and vary the distance to this boundary.',
      'The two central powers follow similar early trajectories and differ later.',
      'Late differences can include reflections.','41 / 147'),
    panel('Replace the core',c.signed.t,{Vortex:b.source[0].slice(0,97),Reversed:c.reverse.source[0],Rotor:c.oscillator.source[0],Signed:c.signed.source[0]},src,
      'Hold perturbation power fixed and change the single-site launch on the carrier.',
      'The signed Pascal preparation also makes a transient response. Conjugating the vortex does not reverse the accumulated sign at time 12.',
      'Equal power does not imply equal energy.','41','Four states'),
    panel('Reflected probes',f.map(r=>r.t),{'Flip 3':f.map(r=>r.acc[0]),'Flip 2':f.map(r=>r.acc[1])},acc,
      'Subtract each packet’s carrier-only acceleration. Compare two reflected probes with equal initial motion. Outward is positive.',
      'At 0.4 the excess accelerations have opposite signs. The reference trajectories agree.',
      'The probe centroid is a model observable.','83','Matched pair'),
    panel('Rotate the phase',f.map(r=>r.t),{'Flip 3':f.map(r=>r.acc[2]),'Flip 2':f.map(r=>r.acc[3])},acc,
      'Rotate both probes by a quarter turn before launch. Keep the same core and subtract the matching reference.',
      'Both excess signs at 0.4 reverse relative to the original phase.',
      'These are instantaneous responses on a moving background.','83','Quarter turn')
  ]}
})()
if(typeof module!=='undefined')module.exports=CoreLab25
