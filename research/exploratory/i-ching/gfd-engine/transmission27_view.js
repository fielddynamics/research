;(()=>{
  const $=id=>document.getElementById(id),d=TransmissionData27,f=TeamData27
  const tick=$('tick'),canvas=$('map'),ctx=canvas.getContext('2d'),pct=x=>(100*x).toFixed(2)+'%'
  const sci=x=>x.toExponential(3).replace('e-','e−')
  tick.max=d.rows.length-1
  let x=0,y=1
  function draw(){
    const r=d.rows[tick.value]
    $('time').textContent=r.t.toFixed(4)
    tick.setAttribute('aria-valuetext',r.t.toFixed(4))
    $('metrics').innerHTML=[
      ['Off diagonal',pct(r.mixed)],['Forward route',pct(r.routed)],
      ['Geometric mean power',r.geometric.toPrecision(4)],['Product |det K|²',sci(10**r.logVolume)]
    ].map(([label,v])=>'<div>'+label+'<b>'+v+'</b></div>').join('')
    $('note').textContent='The product is '+sci(10**r.logVolume/d.goal)+' times the Paper 07 target of '+sci(d.goal)+' using measured α. The product measures how much volume the signal retains. Gravity would require an independent link to a force.'
    $('pick').textContent=x+' → '+y+'   '+sci(r.matrix[y][x])
    ctx.clearRect(0,0,960,960)
    ctx.textAlign='center'
    ctx.font='26px system-ui'
    for(let i=0;i<21;i++){
      ctx.fillStyle='#bfd9da'
      if(!(i%2)){ctx.fillText(i,i*42+76,45);ctx.fillText(i,24,i*42+87)}
      for(let j=0;j<21;j++){
        const z=Math.max(0,1+Math.log10(r.matrix[i][j])/8)
        ctx.fillStyle='hsl('+(195-32*z)+' 58% '+(14+68*z**2)+'%)'
        ctx.fillRect(56+j*42,56+i*42,38,38)
        const on=x===j&&y===i
        if(on||($('overlay').checked&&i===(j+1)%21)){
          ctx.strokeStyle=on?'white':'#ffbe48'
          ctx.lineWidth=on?5:3
          ctx.strokeRect(57+j*42,57+i*42,36,36)
        }
      }
    }
  }
  function pick(e){
    const rect=canvas.getBoundingClientRect()
    const index=v=>Math.max(0,Math.min(20,Math.floor((v*960/rect.width-56)/42)))
    x=index(e.clientX-rect.left);y=index(e.clientY-rect.top);draw()
  }
  canvas.onpointerdown=canvas.onpointermove=pick
  canvas.onkeydown=e=>{
    if(!['ArrowUp','ArrowDown','ArrowLeft','ArrowRight'].includes(e.key))return
    e.preventDefault()
    x=(21+x+(e.key==='ArrowRight')-(e.key==='ArrowLeft'))%21
    y=(21+y+(e.key==='ArrowDown')-(e.key==='ArrowUp'))%21
    draw()
  }
  $('reset').onclick=()=>{tick.value=d.rows.findIndex(r=>r.t===1);draw()}
  tick.oninput=$('overlay').onchange=draw
  $('reset').click()
  $('peaks').textContent='The signed launch peaks at '+d.peaks[0].t.toFixed(4)+' and mean power peaks at '+d.peaks[1].t.toFixed(4)+'. The first target crossing we found is '+d.matches[0].t.toFixed(4)+'. Moving 0.01 later raises the product by '+pct(d.matches[0].plus-1)+'.'
  const r=f.serial.rows.find(r=>r.t===1),v=f.rotor.rows.find(r=>r.t===1&&r.background==='vortex')
  const cards=[
    ['Serial return','Block one channel','With an imposed cycle at time 1, the return survives all 21 single-channel blocks. The calibrated response is '+sci(r.routed.calibrated)+'. Removing mixing gives '+sci(r.diagonal.calibrated)+' and every block extinguishes the return.'],
    ['Joint read','A product that survives mixing','Measure the volume of all 21 outputs together. At time 1 the outer-grade slope divided by the transparent reference gives '+sci(d.joint.calibrated)+'. The trace factor survives, but this read requires a collective detector and still misses the target.'],
    ['Prefactor','Count maps or measure power?','The Origin splits into one scalar and three spatial components. Equal weighting with an extra scalar gives 17/13. The measured full to spatial ratio across one resolved link at time 0.5 is '+(f.rank.resolved.at_half.ratio_bounds_times_1e12[0]*1e-12).toFixed(6)+'.'],
    ['Contrasts','Which combinations stay together?','The six binary lines give 64 addresses. The grade frame splits into invariant subspaces of dimensions '+f.channel.grade.sectors.join(' + ')+'. The signed Yang Hui launch stays in the one-dimensional sector in this vacuum.'],
    ['Fine structure','Can the count set α?','The proposed 137 readings span '+f.alpha.localRead.rank+' independent amplitudes. Adding 1/28 to 137 gives an inverse coupling whose reciprocal exceeds measured α by '+f.alpha.paper.alphaErrorPPM.toFixed(3)+' parts per million.'],
    ['Vortex','A circulating background mixes the signed launch','At time 1 mean projected power reaches '+v.mean.toFixed(6)+'. Of the projected power received from the signed launch, '+pct(v.signed_mixed_fraction)+' has left the signed channel.'],
    ['Phase source','One long-range combination','An imposed phase drive on the real oscillator has one long-range response, with residue '+f.source.peak.toFixed(6)+'. The signed launch is orthogonal to it. A physical source strength and a universal probe response remain open.']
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
