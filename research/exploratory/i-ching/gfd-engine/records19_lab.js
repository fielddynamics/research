const RecordLab19=(()=>{
  'use strict'
  const node=typeof module!=='undefined'
  const r=node?require('./records19'):Records19,d=node?require('./records19_data'):RecordData19
  function graph(label,x,names,values,stats,setup,finding,limit,clock=false){
    return {label,x,xlabel:clock?'Message index':'Model time',ylabel:clock?'Rate deficit (ppm)':'Minimum separation',
      series:names.map((name,i)=>({name,values:values[i]})),stats,setup,finding,limit}
  }
  const y=k=>r.curve(k)
  const stats=[['Messages','8'],['Error','1%'],['Threshold','0.020']]
  const criterion='All pairs must differ by more than twice the receiver error. Each read allows an unknown overall phase.'
  const rows=d.clocks.rows
  function clock(label,names,idx,finding){
    return graph(label,rows.map(q=>q.word),names,idx.map(j=>rows.map(q=>q.ppm[j])),
      [['Cells','17'],['Phases','Averaged'],['Clock','First peak']],
      'Time the first peak of the weak projected probe after averaging its power over launch phase. Calibrate each probe in vacuum.',finding,
      'These are partial peaks on an evolving field. A positive deficit means a slower peak rate.',true)
  }
  return {records:[
    {label:'Send one bit',run:()=>graph('Send one bit',d.t.slice(0,13),['Source parents','Face sums','Port 0','Port 1'],r.live(),
      [['Power','6'],['Radius','0.5'],['Words','000 / 001']],
      'Run two nonlinear 17-cell preparations. Reverse the six signs with first digit zero in the second launch.',
      'Parent tiles separate the messages before the neighboring receivers. The two ports differ.',criterion)},
    graph('Eight hidden messages',d.t,['Parent tiles','Face sums','Center reads'],['parents','faces','centers'].map(y),stats,
      'Encode three bits as sign changes on the alternating Yang Hui shell. Compare all 28 message pairs.',
      'Averaging a second time erases the signal. Symmetry keeps the face and central sums zero.',criterion),
    graph('Combine two ports',d.t,['Port 0','Port 1','Both ports','Required'],[y('near'),y('second'),y('joint'),d.t.map(()=>.02)],stats,
      'For each competing pair take the stronger separation across the two receivers, then take the weakest pair.',
      'Together the ports resolve eight messages at 0.275. Neither alone reaches the threshold through time 3.',
      'Pooling assumes the readings are available together. No physical return path or synchronization is added.'),
    graph('Child and parent reads',d.t,['One hop · child','One hop · parent','Two hops · child','Two hops · parent'],['nearChild','near','farChild','far'].map(y),stats,
      'Track the minimum separation at two distances and two levels of resolution.',
      'The near child read reaches the threshold at 1.575. The parent can miss distinctions visible to the children.',criterion),
    graph('One to three bits',d.t,['1 bit','2 bits','3 bits'],[1,2,3].map(b=>r.curve('second',b)),stats,
      'Use nested alphabets with higher bits fixed to zero and read the parents on port 1.',
      'A change in the allowed messages changes the hardest pair to distinguish.',
      'The observer changes the candidate list. The equations have no input telling them how many messages are allowed.'),
    graph('Linear control',d.t,['Native','Linear','Required'],[y('near'),d.linear.near,d.t.map(()=>.02)],stats,
      'Switch off contact forces and repeat all eight launches at equal initial power.',
      'A single neighboring parent read passes late in the linear control. Nonlinearity changes the timing.',
      'Changing the interaction changes the Hamiltonian. The same energy budget applies within each experiment.'),
    clock('Same site, three clocks',['Signed','Flip (0,1)','Flip (1,0)'],[0,1,2],'Opposite signs persist after phase averaging at the same site.'),
    clock('Three locations',['Port 0','Port 1','Two hops'],[0,3,4],'The two equal-distance clocks exchange roles when the marked digit moves.')
  ]}
})()
if(typeof module!=='undefined')module.exports=RecordLab19
