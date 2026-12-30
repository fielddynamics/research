const Geometry16Lab=(()=>{
  'use strict'
  const g=typeof module==='undefined'?Geometry16:require('./geometry16')
  const d=typeof module==='undefined'?Geometry16Data:require('./geometry16_data')
  const fmt=x=>x.toPrecision(5)
  const line=(a,name,f)=>({name,values:a.map(f)})
  const col=(a,name,k)=>line(a,name,q=>q[k])
  function medium(){
    const a=Array.from({length:12},(_,i)=>g.medium(i+1))
    return {x:a.map(q=>q.Q),xlabel:'Power per primitive pair',ylabel:'Speed in model units',
      series:[col(a,'Relaxed','speed'),col(a,'Frozen','frozenSpeed')],
      stats:[['Power 6',fmt(a[5].speed)],['Frozen',fmt(a[5].frozenSpeed)],['Ratio',fmt(a[5].speed/a[5].frozenSpeed)]],
      setup:'Solve the nonlinear lowest stationary mode on the periodic pair. Compare twist stiffness with and without the response of internal coordinates. Use the same compressibility in each case.',
      finding:'Internal adjustment lowers the speed of the acoustic branch. The propagation metric depends on the state.',
      limit:'A uniform medium has no spatial gradient. This effective geometry applies to one long-wave branch.'}
  }
  function wave(){
    const a=Array.from({length:13},(_,i)=>g.branch(6,.4/2**((12-i)*5/12)))
    return {x:a.map(q=>q.k),xlabel:'Wave number',ylabel:'Speed',
      series:[col(a,'Phase velocity','phase'),col(a,'Acoustic limit','speed')],
      stats:[['At 0.4',fmt(a.at(-1).phase)],['At 0.0125',fmt(a[0].phase)],['Mode weight',fmt(a[0].weight)]],
      setup:'Use inverse iteration on both 264-dimensional operators of the linearized periodic pair. Compute the fraction of the static power perturbation carried by the slowest mode.',
      finding:'The full phase velocity tends to the speed derived from twist stiffness and compressibility.',
      limit:'The recovery of an acoustic cone does not establish a universal spacetime metric.'}
  }
  function clock(){
    const a=g.timeTrace()
    return {x:a.map(q=>q.t),xlabel:'Model time',ylabel:'Power fraction',
      series:[col(a,'B chamber','B'),line(a,'Each TIME target',q=>q.target[0])],
      stats:[['Masks','6'],['Each overlap','1 / 9'],['Energy gap','16']],
      setup:'Place χ/2 in B, with no phase mask. Compare the chamber clock to the six signed Walsh targets in both chambers at unit contact strength.',
      finding:'The native chamber power oscillates while the projection onto each target stays fixed.',
      limit:'The targets are not mutually orthogonal. Their matched fractions cannot be added as probabilities.'}
  }
  function orbit(){
    const a=Array.from({length:14},(_,i)=>2**i),v=a.map(h=>g.orbit(h,20))
    return {x:a.map((h,i)=>i+3),xlabel:'Pascal depth',ylabel:'Magnitude of signed sum',
      series:[line(a,'Raw',(_,i)=>v[i]),line(a,'Times h',(h,i)=>h*v[i])],
      stats:[['Orbit','24 sites'],['First bonds','5, 9, 17'],['First orders','16, 30, 58']],
      setup:'At each depth scale distance by 1/(8h) and sum the 24 signed Fourier phases at wave number 20 in direction (1,2,3). Compare with the magnified result.',
      finding:'The two merging columns of the determinant suppress the unscaled signed sum. A tangential derivative survives after multiplying by h.',
      limit:'The location formula holds for every depth. The physical propagation orders have been checked only for the first three shells.'}
  }
  function radius(){
    const a=g.equalRadii()
    return {x:a.map(q=>q.t),xlabel:'Model time',ylabel:'B contact radius',
      series:[col(a,'Maximum','max'),col(a,'Minimum','min')],
      stats:[['Initial','0.5'],['Pair 1 at 0.1',fmt(a[20].r[0])],['Pair 2',fmt(a[20].r[1])]],
      setup:'Encode the same axis drive on all twelve B contacts using complex quadratures. Start each at radius 0.5 and evolve freely at unit contact strength.',
      finding:'The initial shared radius splits. Equal vacancy is not dynamically maintained in this family.',
      limit:'This is a particular symmetry-respecting encoding. No extra settlement constraint was enforced.'}
  }
  function clocks(){
    const a=Array.from({length:12},(_,i)=>g.beats(i+1))
    return {x:a.map(q=>q.Q),xlabel:'Power per primitive pair',ylabel:'Signed beat frequency',
      series:[col(a,'Even','plus'),col(a,'Odd','minus')],
      stats:[['At power 6','Frequency'],['Even',fmt(a[5].plus)],['Odd',fmt(a[5].minus)]],
      setup:'Place two signed perturbations of opposite inversion parity on the same nonlinear lowest branch. Their beat frequencies use the contact shifts of the two chambers.',
      finding:'One frequency rises as power increases. The other falls. A common clock multiplier cannot describe both changes.',
      limit:'Additional state-dependent interactions can alter clock ratios. This tests the simplest universal metric hypothesis.'}
  }
  const r=d.release.rows,v=d.spatial.rows,a=d.current.rows,e=d.equal.rows
  return {geometry:[
    {label:'Acoustic geometry',run:medium},{label:'Finite wavelength',run:wave},
    {label:'TIME and the six masks',run:clock},{label:'Recursive Pascal orbit',run:orbit},
    {label:'Shared vacancy',run:radius},{label:'Two signed clocks',run:clocks},
    {label:'Release the field',x:r.map(q=>q.t),xlabel:'Time',ylabel:'Relative power modulation',
      series:[col(r,'Nonlinear','full'),col(r,'Linearized','linear')],
      stats:[['Layers','16'],['Acoustic share',fmt(d.release.weight)],['Final',fmt(r.at(-1).full)]],
      setup:'Prepare a sinusoidal power pattern with amplitude 0.06 around power 6. Release it on 16 periodic planes and compare its first Fourier component with the full linearized solution.',
      finding:'The crest becomes a trough. The removed support leaves a propagating mode.',
      limit:'This is a plane-symmetric periodic preparation. Its time curve is a saved nonlinear solve.'},
    {label:'Static currents',x:a.map(q=>q.k),xlabel:'Wave number',ylabel:'Current susceptibility',
      series:[col(a,'Longitudinal','longitudinal'),col(a,'Transverse','transverse'),col(a,'Divergence','divergence')],
      stats:[['Long limit',fmt(24*d.current.frozen)],['Transverse',fmt(24*(d.current.frozen-d.current.b))],['Difference',fmt(24*d.current.b)]],
      setup:'Use the gradients of bond currents at their midpoints. Contract the inverse phase Hessian along and across the wave vector at power 6.',
      finding:'A finite directional difference survives at long wavelengths. The divergence response falls to zero.',
      limit:'This tensor structure supports a dipole response. It has no scalar inverse-square wave-number pole.'},
    {label:'Spatial response kernels',x:v.map(q=>q.r),xlabel:'Axial separation',ylabel:'log₁₀ magnitude',
      series:[line(v,'Contact',q=>Math.log10(q.contact)),line(v,'Long current',q=>Math.log10(-q.longitudinal)),line(v,'Transverse',q=>Math.log10(q.transverse))],
      stats:[['Grid','40³'],['Contact at 4',fmt(v[0].contact)],['At 16',fmt(v[3].contact)]],
      setup:'Fourier invert the static response of the common signed-contact drive and site-centered currents in three dimensions. All values shown are magnitudes.',
      finding:'Contact coupling falls rapidly. The current response changes sign with orientation and falls more slowly.',
      limit:'The contractions have different units and normalizations. A static diagnostic holds the drive fixed.'},
    {label:'Repeated settlement',x:e.map(q=>q.n),xlabel:'Number of passes',ylabel:'log₁₀ volume ratio',
      series:[col(e,'Recorded','repeated'),col(e,'Free','free'),col(e,'Exchange cap','exchangeBound')],
      stats:[['At pass 8','log₁₀ ratio'],['Recorded',fmt(e.at(-1).repeated)],['Free',fmt(e.at(-1).free)]],
      setup:'Compare projected 21-channel transfer after each unit interval with coherent propagation to the same time. The cap bounds interleaved unitaries that preserve exchange parity.',
      finding:'The geometric gains of the even and odd spaces differ. Repeating the measurement cannot equalize them under parity-preserving mixing.',
      limit:'Recording and reinserting amplitudes is a protocol. Free evolution requires no such step.'}
  ]}
})()
if(typeof module!=='undefined')module.exports=Geometry16Lab
