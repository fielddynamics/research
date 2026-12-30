const RangeLab=(()=>{
  'use strict'
  const s=typeof module==='undefined'?RangeStudy:require('./range_study')
  const packet=typeof module==='undefined'?Packet:require('./packet')
  const line=(r,name,f)=>({name,values:r.map(f)}),fmt=v=>v.toPrecision(5)
  function spatial(){
    const a=s.scan({depth:2,steps:40})
    return {x:a.map(r=>r.t),xlabel:'Time',ylabel:'Phase rate · model units',
      series:['Centre','First shell','Outer shell'].map((name,i)=>line(a,name,r=>r.shells[i].mean)),
      stats:a.at(-1).shells.map((q,i)=>[['Centre','First','Outer'][i],fmt(q.mean)]),
      setup:'Launch the signed Yang Hui B field at power 6, vacancy g = 1. Evaluate the local differential frequency shift at each time on a unit restriction of the lowest periodic mode. Average over probe phase and Euclidean shells.',
      finding:'The shift spreads from the central site. The outer signal is delayed and weak.',
      limit:'These are fresh local measurements at each instant. A propagating packet can mix with other modes.'}
  }
  function angular(){
    const q=s.scan({depth:2,steps:1,duration:1})[1].shells[2]
    const x=Array.from({length:91},(_,i)=>i*2)
    return {x,xlabel:'Probe phase · degrees',ylabel:'Local phase rate',
      series:[line(x,'Outer shell',d=>q.mean+q.cos*Math.cos(d*Math.PI/90)+q.sin*Math.sin(d*Math.PI/90)),line(x,'Phase average',()=>q.mean)],
      stats:[['Minimum',fmt(q.mean-q.span)],['Maximum',fmt(q.mean+q.span)],['Modulation',fmt(100*q.span/q.mean)+'%']],
      setup:'Use the 17-cell source at time 1. Rotate the phase of the normalized lowest-band template on the twelve outer sites. Evaluate the derivative of the pair contact force.',
      finding:'Changing the phase alone changes the local signal. The second harmonic follows from the real derivative of a complex field.',
      limit:'This tests a particular probe and time. The response is a frequency shift in model units.'}
  }
  function profile(){
    const r=s.scan({depth:5,steps:2}).at(-1),a=r.shells.slice(1),base=a[0].r*a[0].mean
    return {x:a.map(q=>q.r),xlabel:'Distance',ylabel:'log₁₀ phase rate',
      series:[line(a,'Computed',q=>Math.log10(q.mean)),line(a,'1/r reference',q=>Math.log10(base/q.r))],
      stats:[['Cells',String(r.n)],['Amplitudes',String(r.n*132)],['Shells',String(a.length)]],
      setup:'Extend the open diamond graph to five bonds. At time 2 take Euclidean shell averages and anchor a comparison curve at the first shell. No potential enters the solver.',
      finding:'The instantaneous signal falls rapidly with distance, with small differences between routes through the lattice.',
      limit:'This pulse has finite travel time and the last shells touch the boundary. The separate square-sum bound applies at all times.'}
  }
  function motion(acc){
    const a=packet.run(),b=packet.run({phase:Math.PI/2}),k=acc?'acceleration':'delta'
    return {x:a.map(q=>q.t),xlabel:'Time',ylabel:acc?'Excess axial acceleration':'Excess axial position',
      series:[line(a,'Phase 0°',q=>q[k]),line(b,'Phase 90°',q=>q[k])],
      stats:[['Initial speed',fmt(-a[0].sourceVelocity)],['0° at 1',fmt(a.at(-1)[k])],['90° at 1',fmt(b.at(-1)[k])]],
      setup:'Launch an inward packet on sites 1 and 5. Subtract opposite weak probes to isolate the response, then subtract a matching vacuum run. Positive points outward. The acceleration uses analytic time derivatives.',
      finding:acc?'The excess acceleration changes sign during the run. Changing the phase changes its magnitude.':'At time 1 both packets lie farther out than the corresponding vacuum packets.',
      limit:'The centroid of a differential signal can shift through reshaping. These values alone do not measure a test mass falling in a static field.'}
  }
  function cost(){
    const a=s.cost(24),bound=s.bound()
    return {x:a.map(q=>q.depth),xlabel:'Graph depth',ylabel:'Sum of squared rates',
      series:[line(a,'0.2/r',q=>.04*q.cost),line(a,'Signed upper bound',()=>bound)],
      stats:[['Last depth','24'],['Sites',String(a.at(-1).count+1)],['Required',fmt(.04*a.at(-1).cost)]],
      setup:'Count sites of nested diamond balls and sum (0.2/r)² outside the central site. The horizontal line is the rigorous upper bound on the squared lowest-mode local rate summed over sites for signed power 6, g = 1.',
      finding:'The cost of any fixed nonzero 1/r tail grows without bound. The local read has a finite budget, even after time averaging.',
      limit:'The 1/r comparison uses an illustrative coefficient of 0.2. This is a geometric count. No field trajectory is simulated in this panel.'}
  }
  function tiles(){
    const a=packet.run({link:[100,6],eps:1e-6}),b=packet.run({link:[103,54],eps:1e-6})
    return {x:a.map(q=>q.t),xlabel:'Time',ylabel:'Excess axial acceleration',
      series:[line(a,'100 ↔ 6',q=>q.acceleration),line(b,'103 ↔ 54',q=>q.acceleration)],
      stats:[['Initial speed',fmt(-a[0].sourceVelocity)],['100 at ½',fmt(a[10].acceleration)],['103 at ½',fmt(b[10].acceleration)]],
      setup:'Use matched links on the same two cells with the same initial position, velocity, energy and probe phase. Each acceleration is relative to its own vacuum evolution.',
      finding:'At half a time unit the two responses have opposite signs. The first points outward and the second inward.',
      limit:'Both are differential packet centroids in a freely evolving background. Their vacuum dispersions can differ.'}
  }
  function fifth(){
    const a=s.scan({depth:5,steps:20}),p=s.ball(5).sites,ids=p.map((v,i)=>v.reduce((n,x)=>n+x*x,0)===35?i:-1).filter(i=>i>=0)
    const means=a.map(q=>Math.hypot(...[1,2].map(k=>ids.reduce((n,i)=>n+q.sites[i][k],0)/ids.length)))
    const peaks=a.map(q=>Math.max(...ids.map(i=>Math.hypot(...q.sites[i].slice(1)))))
    return {x:a.map(q=>q.t),xlabel:'Time',ylabel:'Scalar amplitude × 10⁹',
      series:[{name:'Local maximum',values:peaks.map(x=>x*1e9)},{name:'Magnitude of mean',values:means.map(x=>x*1e9)}],
      stats:[['Orbit',String(ids.length)],['Local at 2',fmt(peaks.at(-1))],['Mean at 2',fmt(means.at(-1))]],
      setup:'Run the signed B source without line changes in 147 cells. At squared radius 35 take the largest scalar magnitude and the magnitude of the coherent mean over 24 sites.',
      finding:'A local scalar amplitude first becomes possible five bonds away. Summing the 24 complex signals cancels it.',
      limit:'The 24 sites are a spatial orbit. A local projection does not establish a global line-change operation.'}
  }
  return {range:[{label:'Spatial response',run:spatial},{label:'Rotate the probe',run:angular},{label:'147 cells',run:profile},
    {label:'Packet position',run:()=>motion(false)},{label:'Packet acceleration',run:()=>motion(true)},{label:'Can 1/r persist?',run:cost},{label:'Matched probes',run:tiles},{label:'Five bonds away',run:fifth}]}
})()
if(typeof module!=='undefined')module.exports=RangeLab
