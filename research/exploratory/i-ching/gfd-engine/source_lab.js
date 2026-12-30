const SourceLab=(()=>{
  'use strict'
  const s=typeof module==='undefined'?SourceStudy:require('./source')
  const curve=(name,r,key)=>({name,values:r.map(q=>typeof key==='function'?key(q):q[key])})
  const fmt=x=>x.toFixed(6),sci=x=>x.toExponential(2)
  function changes(){
    const r=s.atlas(),on=r.filter(q=>Math.abs(q.gamma)>1e-10)
    return {x:r.map(q=>q.mask),xlabel:'Mask index',ylabel:'Signed projection or amplitude',
      series:[curve('Band overlap',r,'gamma'),curve('Origin at 1',r,'origin')],
      stats:[['Active',on.length+' / 64'],['One-line hits',String(on.filter(q=>!(q.mask&(q.mask-1))).length)],['Magnitude',fmt(Math.abs(on[0].gamma))]],
      setup:'Flip the chosen lines on every word of the normalized signed launch. Measure its overlap with the lowest periodic mode, then independently evolve an isolated cell to time 1. The same 24 masks give a scalar origin response.',
      finding:'Only the one-hit Yang Hui masks open the channel. Every single-line change stays silent. All 64 launches have the same initial energy and zero parent amplitudes.',
      limit:'A line change is an externally specified preparation. There is no autonomous instruction in the solver to perform this permutation.'}
  }
  function ports(){
    const r=Array.from({length:21},(_,i)=>s.readVortex((i-10)/10))
    return {x:r.map(q=>q.rho),xlabel:'Signed circulation relative to vortex',ylabel:'Received fraction',
      series:[1,2,3].map(i=>curve('Port '+i,r,q=>q.ports[i])),
      stats:[['Energy',fmt(r[0].energy)],['Mean',fmt(r[0].sideMean)],['Vortex current',fmt(r.at(-1).current)]],
      setup:'Prepare real and imaginary components of one degenerate mode with varying relative weights. Attach each of the three side ports separately and measure receiver power at time 1.',
      finding:'A standing wave and both vortices agree in energy and mean reception. The spread across ports distinguishes the magnitude of the current.',
      limit:'This tests a two-dimensional linear mode space. The mean here excludes port zero. A scalar mass interpretation requires a separate law.'}
  }
  function probe(){
    const r=s.differential()
    return {x:r.map(q=>q.t),xlabel:'Model time',ylabel:'Amplitude or phase in radians',
      series:[curve('No probe',r,'emitted'),curve('Phase lag',r,'lag'),curve('Mode loss',r,t=>1-t.fraction)],
      stats:[['Lag at 1',fmt(r.at(-1).lag)],['Peak emission',sci(Math.max(...r.map(q=>q.emitted)))],['Shift floor',fmt(r[0].floor)]],
      setup:'Use the periodic pair at zero momentum with unit contact strength and power 6 on signed B. Compare free evolution to probes of opposite amplitude 0.0001 on the normalized lowest mode. Divide the difference by twice the probe amplitude.',
      finding:'The signed source has zero direct projection. A pre-existing probe accumulates a phase lag relative to its free evolution.',
      limit:'The instantaneous projected frequency shift bounds a local response. The measured phase includes mode mixing. Neither quantity is an absolute potential.'}
  }
  function spread(){
    const r=s.cluster('transfer',1)
    return {x:r.map(q=>q.t),xlabel:'Model time',ylabel:'Outer origin amplitude · RMS',
      replay:{mode:'fine',count:17,seed:'transfer',g:1},
      series:[curve('Transverse',r,'transverse'),curve('Radial',r,'radial'),curve('Scalar',r,'scalar')],
      stats:[['Outer fraction',sci(r.at(-1).outer)],['Transverse',sci(r.at(-1).transverse)],['Peak scalar',sci(Math.max(...r.map(q=>q.maxScalar)))]],
      setup:'Place a signed B launch in the centre of 17 resolved cells. Split each outer origin vector into components along and perpendicular to its position, then take root mean squares over twelve sites.',
      finding:'Power crosses both shells. The outer vectors are tangential. The radial and scalar signals vanish by symmetry.',
      limit:'Two shells of an open graph cannot determine a continuum decay exponent. The claim concerns this signed launch and these field coordinates.'}
  }
  function memory(){
    const [a,b]=s.hidden(1),ref=s.hidden(0)[0]
    return {x:a.map(q=>q.time),xlabel:'Model time',ylabel:'Parent power',
      series:[curve('Positive',a,'power'),curve('Negative',b,'power'),curve('Linear',ref,'power')],
      stats:[['Start',fmt(a[0].power)],['Positive at 0.2',fmt(a.at(-1).power)],['Negative at 0.2',fmt(b.at(-1).power)]],
      setup:'Add opposite imaginary signed components to the same real background on two parent groups. Read the normalized sum on A tiles 4 through 7. Compare the case with contact disabled.',
      finding:'The initial parent fields, tile powers and local energies match. Opposite initial slopes appear at unit contact strength.',
      limit:'Coarse histories are identical in the linear control. Energy and power sums alone cannot close the nonlinear equations.'}
  }
  function crossover(){
    const x=Array.from({length:41},(_,j)=>j/40)
    return {x,xlabel:'Chamber swing',ylabel:'Change in shift per unit contact strength',
      series:[.2,Math.sqrt(1/8),.45].map(m=>({name:'m = '+m.toFixed(3),values:x.map(d=>s.shift(m,d).delta)})),
      stats:[['Small swing zero','1 / 3'],['At 0.20',fmt(s.shift(.2,1).delta)],['At 0.45',fmt(s.shift(.45,1).delta)]],
      setup:'Compare cycle-averaged probe shifts for equal power with and without oscillation. Use the weak-contact limit on the uniform interface and an isolated signed oscillation on one site.',
      finding:'The added shift from a small swing changes sign at amplitude one third. At fixed power 6 it reverses again as the swing grows.',
      limit:'The absolute shift is positive. These differences refer to the balanced baseline at the same total power.'}
  }
  function normalization(){
    const r=Array.from({length:7},(_,j)=>s.mark(j+1))
    return {x:r.map(q=>q.index),xlabel:'Nonzero trigram mark',ylabel:'Dimension or trace',
      series:[curve('All contrasts',r,'dim'),curve('Even rank',r,'even'),curve('Trace',r,'trace'),curve('On support',r,'shellTrace')],
      stats:[['Contrast rank',String(r[0].dim)],['Active rank',String(r[0].shellDim)],['Full determinant','0']],
      setup:'Count threefold orbits on ordered trigram pairs and remove the common direction. Compare the marked orientation trace on all contrasts with its trace on the native signed contact support.',
      finding:'The structural counts are 21, 17 and 13. The normalized instantaneous quadrature response uses only eight of the 21 directions.',
      limit:'The zero determinant concerns this restricted derivative of the contact term. A physical coupling from the full determinant has yet to be established.'}
  }
  return {source:[{label:'Six-line changes',run:changes},{label:'Vortex and standing wave',run:ports},
    {label:'Probe or source?',run:probe},{label:'Field across 17 cells',run:spread},{label:'Hidden phase',run:memory},
    {label:'Response reversal',run:crossover},{label:'Coupling polynomial',run:normalization}]}
})()
if(typeof module!=='undefined')module.exports=SourceLab
