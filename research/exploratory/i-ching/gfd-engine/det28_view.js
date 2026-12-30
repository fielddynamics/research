;(()=>{
  const $=id=>document.getElementById(id),d=DetData28,a=TeamData28,c=a.charge
  let basis='pins',index=7
  const bars=d.pins.map((_,j)=>{
    const el=document.createElement('button')
    el.innerHTML='<i></i><span>'+j+'</span>'
    el.onclick=()=>{index=j;draw()}
    $('bars').append(el)
    return el
  })
  function draw(){
    const energyRows=basis==="pins"?c.pins:c.cosine
    const k=$('measure').value,r=d[basis][index],p=energyRows[index]
    const rows=k==='fixedQ'?energyRows:d[basis],base=k==='fixedQ'?c.base[k]:d.base[k]
    const vals=rows.map(row=>row[k]),max=Math.max(...vals)
    bars.forEach((b,i)=>{
      b.firstChild.style.height=(186*vals[i]/max)+'px'
      b.classList.toggle('bad',energyRows[i].minBeta<0)
      b.title='Block '+i+' · '+vals[i].toFixed(7)
      b.setAttribute('aria-label',b.title)
      b.setAttribute('aria-pressed',String(i===index))
    })
    $('title').textContent=(basis==='pins'?'Singer':'Cosine')+' · '+index
    $('basis').textContent=basis==='pins'?'Rotate basis':'Reset basis'
    $('caption').textContent='Unblocked '+base.toFixed(6)+'  ·  Selected '+vals[index].toFixed(6)+'  ·  '+(100*vals[index]/base).toFixed(1)+'% retained.'+(basis==='pins'?' Stripes flag a long-wave instability in the oscillator test.':' All rotated pins have positive long-wave curvature.')
    $('metrics').innerHTML=[['Determinant power','0'],['Received power',r.projected.toFixed(6)],['Inward current',r.current.toFixed(6)],['Energy response',p.fixedQ.toFixed(6)]].map(([label,v])=>'<div>'+label+'<b>'+v+'</b></div>').join('')
    $('note').textContent=p.minBeta<0?'This clamp destabilizes the uniform carrier. The energy value describes a stationary saddle. We exclude it from the positive-curvature comparison.':'The equilibrium energy response survives. A separately imposed phase force sees a long-range residue of '+p.phase.toFixed(5)+'. The contact-energy change itself has zero static phase charge.'
  }
  $('measure').onchange=draw
  $('basis').onclick=()=>{basis=basis==='pins'?'rotated':'pins';draw()}
  draw()
  const tr=a.tree.rows[1],v=a.winding.rows.find(r=>r.background==='vortex'&&r.t===1),fall=a.fall.large.rows.mixed.excess[7]
  const cards=[
    ['Scalar read','One Origin can distinguish all 21 inputs','A single time series sees '+a.read.rows[0].rank+' directions in the periodic pair and '+a.read.rows[2].rank+' at a three-unit neighbor. A five-unit ring with four distinct port offsets reaches rank 21. This requires a clock and a complex amplitude record.'],
    ['Ring test','Can the record measure the link?','At time 1 with unit sample spacing, the link has log₁₀ determinant power '+a.history[0].link.toFixed(3)+'. A receiver filter and a reference measurement recover '+a.history[0].filtered.toFixed(3)+'. Without that filter the same ratio gives '+a.history[0].free.toFixed(3)+' because other paths reach the detector.'],
    ['Registration','The missing information is relative phase','At time 1 the three separate grade volumes give log₁₀ power '+tr.logSeparate.toFixed(3)+'. Accounting for overlap between grades gives '+tr.logConditional.toFixed(3)+'. This works with '+a.tree.probes+' controlled power probes. Parent sums and tile powers alone can miss the distinction.'],
    ['Vortex','Reversing the current preserves the bias','At time 1 the forward cycle carries '+(100*v.forward).toFixed(2)+'% of projected power. Even the best single cycle is bounded by '+(100*v.cycleUpper).toFixed(2)+'% on this winding.'],
    ['TIME','Two return clocks give different gains','Perturb the TIME vortex amplitude by minus or plus one percent. The two first current returns give geometric mean powers '+a.time.returns.map(r=>r.geometric.toPrecision(5)).join(' and ')+'. Both are below measured α.'],
    ['Energy','The oscillator can settle with a missing direction','The fixed-power mixed derivative is '+c.base.fixedQ.toFixed(6)+' before blocking. It stays positive under all 20 Singer clamps with positive long-wave curvature. This tests the reaction to contact strength. A mass coupling remains open.'],
    ['AQUAL','The flux changes sign','For the pole launch, the two outer cuts of the three tested give '+a.flux.pole.aqual.final.slice(1).map(v=>v.toPrecision(4)).join(' and ')+' at time 4. All three launches show a sign reversal. The static control gives 1 on both cuts.'],
    ['Acceleration','Matched motion can split','On 83 cells the two matched packets have excess accelerations '+fall[0].toFixed(6)+' and '+fall[1].toFixed(6)+' at time 0.8 for the mixed launch. A quarter turn reverses both signs. This is a transient near the source.']
  ]
  for(const [label,title,body] of cards){
    const button=document.createElement('button')
    button.textContent=label
    button.onclick=()=>{
      for(const b of $('tests').children)b.setAttribute('aria-pressed',String(button===b))
      $('headline').textContent=title
      $('detail').textContent=body
    }
    $('tests').append(button)
  }
  $('tests').firstChild.click()
})()
