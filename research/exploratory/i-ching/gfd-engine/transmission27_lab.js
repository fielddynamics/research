const TransmissionLab27=(()=>{
  'use strict'
  const node=typeof module!=='undefined',d=node?require('./transmission27_data'):TransmissionData27
  const engine=node?require('./transmission27'):Transmission27
  const rows=d.rows,t=rows.map(r=>r.t),field=k=>rows.map(r=>r[k])
  const ids=d.q.map((_,i)=>i),one=rows.find(r=>r.t===1),w=d.weak.slice().reverse()
  function panel(label,values,ylabel,setup,finding,limit,x=t,xlabel='Model time'){
    return {label,x,xlabel,ylabel,setup,finding,limit,
      series:Object.entries(values).map(([name,values])=>({name,values})),
      stats:[['Chamber','64'],['Contrasts','21'],['Samples',String(x.length)]]}
  }
  return {transmission:[
    {label:'Launch 21 contrasts',run(){
      const m=engine.read(1).matrix
      return panel(this.label,{
        Received:ids.map(i=>m.reduce((s,row)=>s+row[i],0)),
        Same:ids.map(i=>m[i][i]),Next:ids.map(i=>m[(i+1)%21][i])},
        'Projected power','At time 1, read each unit launch from B₀ at A₁ through all four periodic ports.',
        'The next contrast in the proposed cycle receives only a small part of the output.',
        'The numbering follows Proof 35. The solver has no imposed cycle.',ids,'Input index')
    }},
    panel('Test the route',{Mixed:field('mixed'),Forward:field('routed')},'Power fraction',
      'Measure off-diagonal power and the part on the forward cycle in the same basis.',
      'Reciprocity gives equal forward and reverse power at every time.',
      'This symmetry uses the vacuum and identical real frames at both ends.'),
    panel('Compare power gains',{Mean:field('mean'),Geometric:field('geometric'),'α':t.map(()=>d.alpha)},'Power gain',
      'Compare the arithmetic and geometric means of the 21 squared singular values.',
      'The two means differ. A selected observation time can match a benchmark.',
      'The fine-structure constant is an external comparison.'),
    panel('Find the weak modes',{Gain:one.sv.map(Math.log10),'α':ids.map(()=>Math.log10(d.alpha))},'log₁₀ power',
      'Order the squared singular values at time 1 from largest to smallest.',
      'The weakest directions strongly suppress the product.',
      'Singular vectors can combine several address contrasts.',ids.map(i=>i+1),'Rank'),
    panel('Change the receiver',{Grade:field('logVolume'),All:field('logResolved'),Orientation:field('logOrientation')},'log₁₀ product',
      'Compare the grade projection, all 64 outputs for grade inputs and the orientation frame at both ends.',
      'The receiver and input subspace affect the measured volume.',
      'Rotations within a fixed subspace leave its singular values unchanged.'),
    panel('Fit the read time',{Volume:field('logVolume'),Target:t.map(()=>Math.log10(d.goal))},'log₁₀ power product',
      'Compare the squared determinant against the dimensionless Paper 07 formula using measured α.',
      'Several crossings occur. The first located match lies near 1.899.',
      'Fitting the time uses the answer. The time grid can miss narrow crossings.'),
    panel('Replace the read',{Volume:field('logVolume'),Columns:field('logColumns'),Diagonal:field('logDiagonal')},'log₁₀ product',
      'Multiply singular powers, individual received powers or only same-index powers.',
      'These three products depend on different information about the same signal.',
      'Removing off-diagonal terms changes the channel.'),
    panel('Weaken the links',{Volume:w.map(r=>r.volume),Mean:w.map(r=>r.mean),Signed:w.map(r=>r.signed)},'log₁₀ response',
      'At time 1 halve all port amplitudes together. Compare slopes against log squared coupling.',
      'At weak coupling the product has slope 21. Mean power and signed-launch power approach slope 1.',
      'The swept coupling is an engine parameter. No value of α is assigned to it.',w.map(r=>2*Math.log10(r.kappa)),'log₁₀ link power')
  ]}
})()
if(typeof module!=='undefined')module.exports=TransmissionLab27
