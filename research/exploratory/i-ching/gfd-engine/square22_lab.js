const SquareLab22=(()=>{
  'use strict'
  const node=typeof module!=='undefined',d=node?require('./square22_data'):SquareData22,p=node?require('./square22'):Square22
  const t=d.native.t,r=d.receiver.native,a=d.ablation,c=d.clock.rows
  function panel(label,values,ylabel,setup,finding,limit,x=t,xlabel='Model time'){
    return {label,x,series:Object.entries(values).map(([name,values])=>({name,values})),ylabel,xlabel,setup,finding,limit,
      stats:[['Inputs','4'],['Words','16 possible'],['Launch power','6']]}
  }
  const sum=(mode,w)=>mode.flow.map(row=>row[w].reduce((u,v)=>u+v))
  const unit='Current / launch power'
  return {square:[
    {label:'Follow four edges · 0001',run(){
      const e=p.launch(1),x=t.slice(0,166)
      const rows=x.map(k=>{if(k)e.step(.05);return p.read(e)})
      return panel(this.label,Object.fromEntries(['A001','B223','A110','B332'].map((s,i)=>[s,rows.map(q=>q.flow[i])])),unit,
        'Run four leaves on the 17-cell lattice. Each curve starts at the named tile and points to the next tile in the cycle.',
        'The four currents agree in direction at 8.25. The phase winds once in the negative direction.',
        'The time was selected from the synchronized scan. The field has no prescribed readout time.',x)
    }},
    panel('Parity and direction',{'0001':sum(d.native,1),'0010':sum(d.native,2),'0111':sum(d.native,7),'0110':sum(d.native,6)},unit,
      'Sum four oriented currents. Compare two reflected odd inputs, another odd word of weight three and an even word.',
      'Reflection reverses the sum. The even sum stays zero for aligned launches.',
      'A zero sum can include opposite currents.'),
    panel('Larger lattices',{'17 cells':d.native.low,'41 cells':d.large.low,'83 cells':d.larger.low},unit,
      'At each time plot the weakest absolute sum among odd words on each lattice.',
      'The early response is similar across boundaries. All three support directed loops for every odd input at 8.25.',
      'A large sum alone does not imply that every edge agrees.'),
    panel('Phase sensitivity',{'Aligned':d.native.high,'Offset':d.offset.high},unit,
      'Plot the largest absolute sum among even inputs. Start one branch a quarter cycle ahead in the offset run.',
      'A relative phase spoils the exact zeros even though individual directed-loop tests can still succeed.',
      'The initial phase is a preparation choice.'),
    panel('Remove the four bonds',{'Intact':a.native.free,'Cut':a.nativeOpen.free,'Margin':t.map(()=>.01)},'Receiver distance',
      'Measure the weakest odd distance between the two mirror-aligned receiver projections after allowing a relative phase. Remove the square couplings in both directions.',
      'The receiving cells still distinguish parity after deleting this square.',
      'Other paths and the chamber mirror remain available.'),
    panel('Receiver comparison',{'Three sectors':r.median.low,'Free phase':r.free.low,'Two sectors':r.pair.low},'Receiver score',
      'Follow the two previously empty cells 1 and 2. Each curve shows the weakest odd signal. Even inputs give zero.',
      'The three-sector read passes 0.010 first. Independent phases still allow a comparison later.',
      'These are observer comparisons, with no threshold in the equations.'),
    panel('Can one port reset?',{'Within':d.ports.single.within,'Between':d.ports.single.between,'Upper bound':d.ports.single.bound},'Normalized drive',
      'Compare the largest within-parity distance with the smallest cross-parity distance on the first outward link.',
      'The output carries distinctions within each answer. A passive filter followed by one norm has a small upper bound on its separation.',
      'This bound applies to instantaneous linear contractions.'),
    panel('Average the clocks',{'Signed':c.map(q=>q.ppm[0]),'Mean of 12':c.map(q=>q.mean)},'Rate deficit (ppm)',
      'Probe site 13 at time 10 with one signed clock and twelve marked variants, each calibrated in vacuum.',
      'Averaging the marked clocks leaves a systematic difference from the signed clock.',
      'This experiment compares specific internal clocks. No gravitational force is imposed.',c.map(q=>q.word),'Input word index')
  ]}
})()
if(typeof module!=='undefined')module.exports=SquareLab22
