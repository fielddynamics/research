const TreeLab21=(()=>{
  'use strict'
  const node=typeof module!=='undefined',d=node?require('./tree21_data'):TreeData21,p=node?require('./tree21'):Tree21
  const q=d.native,x=q.t,line=x.map(()=>.01)
  function panel(label,values,finding,setup='Launch four signed inputs together. The score is the smaller of two center amplitudes.',cells='17',t=x){
    return {label,x:t,series:Object.entries(values).map(([name,values])=>({name,values})),ylabel:'Fraction of field norm',xlabel:'Model time',setup,finding,
      limit:'A positive read requires both center amplitudes above 0.010. The comparison and threshold are external.',
      stats:[['Cells',cells],['Power','6'],['Threshold','0.010']]}
  }
  const arm=odd=>q.left.map(row=>Math[odd?'min':'max'](...row.filter((_,i)=>[1,2].includes(i&3)===odd)))
  return {relay:[
    {label:'Four leaves · 0001',run(){
      const e=p.launch(1),t=x.slice(0,81),a=[],b=[]
      for(const k of t){if(k)e.step(.05);const [u,v]=p.read(e);a.push(u);b.push(v)}
      return panel(this.label,{'Symmetric':a,'Antisymmetric':b,'Threshold':line.slice(0,t.length)},
        'Both components cross the threshold by time 4 for this odd word.',
        'Evolve four inputs through two intermediate cells without clearing. Read the two arm-exchange sectors at the center.','17',t)
    }},
    panel('All sixteen words',{'Odd floor':q.tiles.low,'Even ceiling':q.tiles.high,'Threshold':line},'The rule first classifies every input correctly at sampled time 3.60.'),
    panel('Larger surroundings',{'17 cells':q.tiles.low,'41 cells':d.large.tiles.low,'83 cells':d.larger.tiles.low},'The first crossing shifts by one sample. Later amplitudes depend on the boundary.',
      'Embed the same four sources in three open lattices. Plot the lowest odd score across symmetry classes.','17 / 41 / 83'),
    panel('Offset the second pair',{'Odd floor':d.phase.tiles.low,'Even ceiling':d.phase.tiles.high},'The two classes overlap throughout the sampled interval.','Start the second pair a quarter cycle ahead of the first. Test all sixteen words.'),
    panel('Filter the final links',{'Unfiltered':q.tiles.low,'Even only':d.even.tiles.low,'Odd only':d.odd.tiles.low},'Passing only the even channel preserves the classification. Blocking it eliminates the read.',
      'Compare the lowest odd score after projecting both final couplings and their reverse onto one incoming reflection sector.'),
    panel('Remove the barrier',{'Native':q.tiles.low,'Linear':d.linear.tiles.low,'Threshold':line},'The linear control also passes. Interference is sufficient for this external decoder.','Compare the lowest odd score with and without the nonlinear contact force.'),
    panel('Origin and tiles',{'Tiles':q.tiles.low,'Origin':q.origin.low,'Threshold':line},'The Origin has the same symmetry zeros and a much smaller odd signal.','Project center tiles and four Origin components separately. Plot the lowest odd score.'),
    panel('Feedback into one arm',{'Different':arm(true),'Equal':arm(false),'Threshold':line},'Even equal bits can light up this receiver once the other arm contributes.',
      'At site 3, take the minimum reflection-even norm for unequal local bits and the maximum for equal bits. Vary the distant pair.')
  ]}
})()
if(typeof module!=='undefined')module.exports=TreeLab21
