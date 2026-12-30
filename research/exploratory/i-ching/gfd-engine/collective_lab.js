const CollectiveLab=(()=>{
  'use strict'
  const c=typeof module==='undefined'?Collective:require('./collective')
  const fmt=v=>v.toPrecision(5),series=(a,name,f)=>({name,values:a.map(f)})
  function pole(kind){
    const s=c.state(),limit=c.limits(s,kind),isPower=kind==='power'
    const x=Array.from({length:29},(_,i)=>.005*100**(i/28))
    const a=x.map(k=>c.response(s,k,[1,2,3],kind))
    return {x,xlabel:'Wave number',ylabel:'k² × static response',
      series:[series(a,'Phase drive',q=>q.scaledPhase),series(a,'Amplitude drive',q=>q.scaledDensity)],
      stats:[['Phase limit',fmt(limit.phaseResidue)],['Amplitude limit','0'],['Wave speed',fmt(limit.speed)]],
      setup:'Use the nonlinear continuation of the lowest periodic state at power 6 per primitive pair. '+(isPower?
        'Apply a weak power perturbation and compare with a hypothetical source rotated by a quarter turn.':
        'Use the common force induced to second order by opposite Yang Hui entries on B. Compare it with a phase-rotated control.')+' Multiply each susceptibility by the squared wave number.',
      finding:'Only the phase control retains a nonzero limit. The amplitude response stays finite.',
      limit:'The carrier is prepared. A source in the phase direction would need a separate physical mechanism. All values are dimensionless.'}
  }
  function sound(){
    const a=c.tracePower()
    return {x:a.map(q=>q.Q),xlabel:'Power per primitive pair',ylabel:'Long-wave speed',
      series:[series(a,'Soft mode',q=>q.speed)],
      stats:[['Power 1',fmt(a[0].speed)],['Power 6',fmt(a[5].speed)],['Power 12',fmt(a[11].speed)]],
      setup:'Recompute the self-consistent real stationary state on 264 amplitudes at each power. Divide phase curvature by the projected inverse amplitude stiffness and take the square root.',
      finding:'The phase mode is gapless. Its speed depends on the prepared background.',
      limit:'This is a small-wave-number limit in the carrier frame. A propagating wave alone supplies no static force.'}
  }
  function phase(){
    const angles=[0,Math.PI/2,Math.PI,Math.atan2(-4,3)],a=c.channels(angles)
    const d=c.channels([0,Math.PI/2,Math.PI,3*Math.PI/2]),l=c.channels(angles,{g:0})
    return {x:a.data.map(q=>q.t),xlabel:'Time',ylabel:'Scalar magnitude × 10⁶',
      series:[series(a.data,'Distinct',q=>1e6*q.scalar),series(d.data,'Balanced',q=>1e6*q.scalar),series(l.data,'Linear',q=>1e6*q.scalar)],
      stats:[['Power','6'],['Energy at g = 1',fmt(a.energy)],['Leading order','10']],
      setup:'Multiply the alternating B pattern by four unit phases indexed by channel. Compare (1,i,−1,0.6−0.8i) and (1,i,−1,−i) at unit contact, then turn contact off for the first launch.',
      finding:'Only the unbalanced nonlinear case produces a scalar. The two nonlinear launches share every initial power and energy register.',
      limit:'The initial phases are supplied. A complex local amplitude need not act as a static source.'}
  }
  function scan(){
    const x=Array.from({length:73},(_,i)=>i*5),a=x.map(d=>c.alternant([0,Math.PI/2,Math.PI,d*Math.PI/180]).size)
    return {x,xlabel:'Fourth phase · degrees',ylabel:'Magnitude of t¹⁰ coefficient',
      series:[{name:'Alternating determinant',values:a}],
      stats:[['At 90°','0'],['At 270°','0'],['At 315°',fmt(a[63])]],
      setup:'Hold three phases at 0°, 90° and 180°. Evaluate the 24-term determinant of the four phase powers −2, 0, 1, 2 at unit contact.',
      finding:'Coincident phases and a balanced square give zero. The same four exponents label the first scalar orbit in the spatial lattice.',
      limit:'The formula is for the onset of the isolated cell response. A spatial distance and a phase are different physical variables.'}
  }
  function carrier(){
    const a=Array.from({length:20},(_,i)=>c.signed((i+1)/40))
    const base=c.state(1,0).mu
    return {x:a.map(q=>q.a),xlabel:'Signed tile amplitude',ylabel:'Frequency change',
      series:[series(a,'Lab shift',q=>q.lab-base),series(a,'Carrier shift',q=>q.mu-(8-Math.sqrt(37))/3)],
      stats:[['a = ¼ lab',fmt(a[9].lab)],['Carrier',fmt(a[9].mu)],['Residual',Math.max(...a.map(q=>q.res)).toExponential(1)]],
      setup:'Solve the signed stationary branch (a,b,−b,−a) on the four chambers. Diagonalize the lowest invariant probe at zero momentum and compare both frequencies with the dilute limit.',
      finding:'A signed background changes the probe frequency. The independent stability calculation detects growing perturbations.',
      limit:'A uniform frequency change gives no spatial gradient. The signed background is a different preparation from the lowest periodic mode.'}
  }
  const data=typeof module==='undefined'?CollectiveData:require('./collective_data')
  function masks(){
    const a=Array.from({length:64},(_,m)=>c.mask(m))
    return {x:a.map(q=>q.m),xlabel:'Six-bit phase mask',ylabel:'Scalar coefficient or magnitude',
      series:[series(a,'Order 2',q=>q.leading),series(a,'At time 1',q=>q.scalar)],
      stats:[['Active','6 / 64'],['First mask','29 · 123'],['Magnitude',fmt(a[29].scalar)]],
      setup:'For each mask, multiply the original alternating B pattern by a sign from the parity of the marked lines at each address. Measure the scalar at time 1 and its second-order coefficient.',
      finding:'The six active masks are all permutations of 123. These are exactly the six TIME words missing digit 0.',
      limit:'A sign change differs from changing the address. The mask is supplied at launch. The six-line labels use the GFD convention.'}
  }
  function tune(){
    const x=Array.from({length:81},(_,i)=>.9+i*.0225)
    const f=k=>(161*k**4+2244*k**3-126180*k*k+648000*k-548208)/548208
    return {x,xlabel:'Interface coupling',ylabel:'Normalized determinant or eigenvalue',
      series:[series(x,'Even determinant',f),series(x,'Signed eigenvalue',k=>3-k/3-Math.hypot(2,k/3))],
      stats:[['Default','1'],['Even zero',fmt(c.critical())],['Signed zero','2.5']],
      setup:'Evaluate the certified determinant polynomial of the even invariant sector and the lowest alternating eigenvalue at zero momentum. The normalizing factor is the absolute determinant polynomial at zero coupling.',
      finding:'Both diagnostics have a zero at a particular coupling. Neither is zero at the native unit value.',
      limit:'These are different measures. Only their zeros are compared. Adjusting the coupling is an external intervention.'}
  }
  const stability=data.stability,wide=data.wide
  const growth={label:'Stability of signed waves',x:stability.map(q=>q.a),xlabel:'Signed tile amplitude',ylabel:'Growth rate · inverse model time',
    series:[series(stability,'Maximum growth',q=>q.growth)],
    stats:[['At 0.10',fmt(stability[2].growth)],['At 0.25',fmt(stability[5].growth)],['At 0.40',fmt(stability[8].growth)]],
    setup:'Linearize around each signed stationary periodic background. Diagonalize the full paired matrix at zero wave vector. Positive imaginary frequency gives exponential growth.',
    finding:'Growing perturbations exist on the sampled nonzero signed backgrounds. An exact symmetric preparation can persist until a perturbation is present.',
    limit:'This is a local stability diagnostic. It does not predict nonlinear saturation or a preferred final state.'}
  const bands={label:'Long-wave universality',x:wide.rows.map(q=>q.sigma),xlabel:'RMS wave number',ylabel:'Acceleration per unit slope',
    series:wide.bands.map((b,i)=>series(wide.rows,'Band '+b,q=>q.acceleration[i])),
    stats:wide.bands.map((b,i)=>['Band '+b,fmt(wide.rows[0].acceleration[i])]),
    setup:'Use a hypothetical slow gradient of a dilute signed background. Compare Gaussian packets with equal mean velocity in three bands. Smaller wave number width corresponds to larger packets.',
    finding:'The response coefficients remain different as the packets broaden. The band with negative curvature reverses sign.',
    limit:'A ray calculation for an imposed weak gradient. A uniform background exerts no such acceleration.'}
  const frames=['orientation','grade'].map(name=>data.units.rows.filter(q=>q.frame===name))
  const units={label:'Gravity normalization',x:frames[0].map(q=>q.t),xlabel:'Read time',ylabel:'log₁₀ of volume ratio',
    series:frames.map((a,i)=>series(a,i?'Nested grades':'Orientation',q=>Math.log10(q.shape))),
    stats:[['At time 1','ratio'],['Orientation',frames[0][1].shape.toExponential(3)],['Grades',frames[1][1].shape.toExponential(3)]],
    setup:'In two allowed 21-dimensional spaces tune hopping separately so the mean transmitted power equals the electromagnetic reference. Divide squared determinant by the 21st power of that mean.',
    finding:'The ratio would be one for equal singular values. It is much smaller and changes with the read time and contrast space.',
    limit:'The mean is matched by hand in every case. The ratio tests this transmission model and provides no absolute value of G.'}
  return {collective:[{label:'Can power source the pole?',run:()=>pole('power')},{label:'Signed contact drive',run:()=>pole('pascal')},
    {label:'Acoustic wave',run:sound},{label:'Hidden phases',run:phase},{label:'Four phase angles',run:scan},{label:'Signed carrier',run:carrier},{label:'TIME sign masks',run:masks},{label:'Vacuum tuning',run:tune},growth,bands,units]}
})()
if(typeof module!=='undefined')module.exports=CollectiveLab
