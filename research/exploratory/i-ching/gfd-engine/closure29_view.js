;(()=>{
  'use strict'
  const $=id=>document.getElementById(id),c=Closure29,data=TeamData29
  const canvas=$('plot'),tick=$('tick'),fmt=x=>Math.abs(x)<1e-10?'≈ 0':x.toPrecision(5)
  let samples=[],timer
  const runs=[
    ['Two rates','A hidden relative phase',()=>c.mixed(),3*Math.PI,'Every coordinate keeps the same power. The two sectors turn at 4/3 and 2. At half a beat the field has zero overlap with its starting state. At 3π the field returns.'],
    ['One rate','A phase-locked pair',()=>c.mixed(.5,1,Math.PI/2),3*Math.PI,'Raising the signed amplitude from ¼ to ½ makes both rates equal to 2. The field now preserves every relative phase and sustains internal currents. The total power changes between preparations.'],
    ['Vortex','Steady circulation',()=>new GFD.Engine({seed:'whirl'}),8,'The linear TIME loop carries current while the full shape stays fixed. The current is the directed sum over twelve edges.'],
    ['Empty chamber','Zero initial flow',()=>c.signed(0,.25,0),Math.PI/2,'At launch every edge current vanishes, yet the second chamber immediately receives an amplitude. The first derivative of its power is zero. Its amplitude derivative is nonzero.'],
    ['Join two cells','Unadjusted link',()=>c.linked(1),4,'Two isolated stationary cells with equal amplitudes lose their common rate when all four periodic links are restored. The initial shape speed is 1/3.'],
    ['Fit the link','A shared rotation',()=>c.linked(),4,'At the same total power the inner-to-outer amplitude ratio 9/8 cancels the mismatch. This exact stationary solution has a growing perturbation.']
  ]
  function stop(){
    clearInterval(timer);timer=null;$('play').textContent='Play'
  }
  function setRun(i){
    stop()
    const [,title,make,T,note]=runs[i],e=make(),s=e.snapshot()
    $('title').textContent=title;$('note').textContent=note
    samples=Array.from({length:97},(_,j)=>{
      if(j)e.step(T/96)
      const r=c.inspect(e)
      let power=0
      for(let l=0;l<e.length;l++)power+=Math.abs(e.x[l]**2+e.y[l]**2-s.x[l]**2-s.y[l]**2)
      return {t:j*T/96,shape:c.distance(e,s),power:power/(2*r.q),mu:r.mu,speed:r.speed,ring:e.ring(0,1,0)}
    })
    tick.value=i===3?0:48
    draw()
  }
  function draw(){
    if(!samples.length)return
    const n=+tick.value,r=samples[n],w=canvas.clientWidth,h=canvas.clientHeight
    $('kind').textContent=r.speed<1e-9?'Numerically stationary':'Changing shape'
    $('t').textContent='t = '+r.t.toFixed(4)
    $('metrics').innerHTML=[['Shape speed',r.speed],['Best common rate',r.mu],['Shape distance',r.shape],['TIME current',r.ring]].map(([l,v])=>'<div>'+l+'<b>'+fmt(v)+'</b></div>').join('')
    const scale=window.devicePixelRatio||1
    canvas.width=w*scale;canvas.height=h*scale
    const ctx=canvas.getContext('2d')
    ctx.scale(scale,scale);ctx.font='12px system-ui'
    const x=j=>34+(w-55)*j/96,y=q=>h-29-(h-51)*q
    for(const d of [0,.25,.5,.75,1]){
      ctx.strokeStyle='#35515a';ctx.beginPath();ctx.moveTo(x(0),y(d));ctx.lineTo(x(96),y(d));ctx.stroke()
      ctx.fillStyle='#bad1dc';ctx.textAlign='right';ctx.fillText(d.toString(),26,y(d)+4)
      ctx.textAlign='center';ctx.fillText((samples[96].t*d).toFixed(2),x(96*d),h-6)
    }
    ctx.strokeStyle='#bcd3d9';ctx.beginPath();ctx.moveTo(x(n),y(1));ctx.lineTo(x(n),y(0));ctx.stroke()
    for(const [name,color] of [['shape','#6ce1ce'],['power','#ffc766']]){
      ctx.lineWidth=name==='shape'?3:2
      ctx.setLineDash(name==='shape'?[]:[5,4]);ctx.strokeStyle=ctx.fillStyle=color
      ctx.beginPath();samples.forEach((p,j)=>ctx.lineTo(x(j),y(p[name])));ctx.stroke()
      ctx.beginPath();ctx.arc(x(n),y(r[name]),4,0,Math.PI*2);ctx.fill()
    }
  }
  tick.oninput=()=>{stop();draw()}
  canvas.onclick=e=>{
    stop();tick.value=Math.round(96*(e.offsetX-34)/(canvas.clientWidth-55));draw()
  }
  window.onresize=draw
  $('play').onclick=()=>{
    if(timer){stop();return}
    if(+tick.value===96)tick.value=0
    $('play').textContent='Pause'
    timer=setInterval(()=>{tick.value=+tick.value+1;draw();if(+tick.value===96)stop()},85)
  }
  const cards=[
    ['Dual tetrahedron','Two orientations and one rate','Of the 16 choices of wall signs, two enclose a regular tetrahedron. On one cell inversion splits the field into '+data.dual.sectors.dimensions.join(' and ')+' coordinates. Both parts must share one rate to keep a fixed shape.'],
    ['Hadamard read','The read can hide a change','The two chambers each carry 64 amplitudes. Reading 21 contrasts from each and all four Origin components retains 46. Two equal-power examples give the same partial record and projected force. Only one has a stationary shape.'],
    ['Linked closure','Stability is a separate question','The fitted pair rotates at '+data.settle.settled.mu.toFixed(6)+'. Its linearized equation has a growing direction at rate '+data.settle.growth.toFixed(5)+'. A small perturbation can move the pair away from this solution.'],
    ['Registration','A duplicate can hide from the parents','One frame of stationary launches has rank '+data.register.full.rank+'. A duplicate gives rank '+data.register.duplicate.rank+' with the same Origin and parent histories. Directed currents distinguish the changed launch.'],
    ['TIME','A return seen by one observer','One three-mode state gives a projected period of '+data.clock.trials.quasiperiodic.readPeriod.toFixed(6)+'. The full field has no exact positive return because its two relative rates are incommensurate.'],
    ['Gravity','Two branches respond in opposite directions','A change in link strength gives opposite energy slopes on two closed rays of equal power. The proposed force divided by curvature mass gives '+data.work.rows.map(r=>r.forceOverMass.toFixed(5)).join(' and ')+'. This test supplies no universal gravitational response.']
  ]
  function menu(id,items,fn){
    items.forEach((a,i)=>{
      const b=document.createElement('button')
      b.textContent=a[0]
      b.onclick=()=>{
        for(const button of $(id).children)button.setAttribute('aria-pressed',String(b===button))
        fn(i)
      }
      $(id).append(b)
    })
    $(id).firstChild.click()
  }
  menu('tests',cards,i=>{$('headline').textContent=cards[i][1];$('detail').textContent=cards[i][2]})
  menu('runs',runs,setRun)
})()
