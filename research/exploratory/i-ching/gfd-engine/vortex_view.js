;(()=>{
  'use strict'
  const $=id=>document.getElementById(id),ctx=$('face').getContext('2d')
  const model=Selection,buttons=[...document.querySelectorAll('nav button')]
  const play=$('play'),clock=$('time'),format=n=>n.toFixed(6)
  const cases={
    whirl:['Prepared mode','One persistent turn','A three-phase seed isolates one eigenmode. Power stays fixed while each phase rotates. The dark central tile has zero amplitude.',0],
    reverseWhirl:['Conjugate mode','The same field powers, reversed','Conjugation reverses every bond current. The central node and the power on every tile stay the same.',0],
    tile102:['Real pulse · B310','A transient with three turns','A single real amplitude on word 102 develops twelve forward currents from about 7.4763 to 7.6427. This example was found by scanning launch tiles and times.',7.6],
    tile230:['Real pulse · B123','A large sum can hide reversals','At 2.9 the current sum exceeds the persistent vortex value. Four of the twelve bonds still flow backwards.',2.9],
    transfer:['Signed Pascal pattern','Exchange without a vortex','The 24 signed tiles move power from one chamber to the other. Each chamber shares one phase up to signs. Missing amplitudes on the loop prevent a winding measurement.',.4]
  }
  let seed='whirl',e,running=false,last=0,travel=0
  const bars=GFD.loop.map((k,j)=>{
    const slot=document.createElement('span')
    slot.innerHTML='<i></i><em>'+(j+1)+'</em>'
    $('bonds').append(slot);return slot.firstChild
  })
  const cyan='#78f1d8',orange='#ff996b'
  // B1 is the top corner, B2 the lower right, B3 the lower left.
  const project=([x,y,z])=>[300+(z-y)*128,20+(1+x)*221.7025]
  const line=(a,b,c,w)=>{
    ctx.beginPath();ctx.moveTo(...a);ctx.lineTo(...b)
    ctx.lineWidth=w;ctx.strokeStyle=c;ctx.stroke()
  }
  function circle([x,y],r,c){
    ctx.beginPath();ctx.arc(x,y,r,0,2*Math.PI);ctx.fillStyle=c;ctx.fill()
  }
  function draw(){
    const m=model.readLoop(e),powers=[],points=[]
    const peak=Math.max(1e-11,Math.abs(m.min),Math.abs(m.max))
    ctx.setTransform(2,0,0,2,0,0);ctx.clearRect(0,0,600,490)
    ctx.lineCap='round';ctx.lineJoin='round'
    ctx.textAlign='center';ctx.textBaseline='middle'
    for(let i=64;i<80;i++){
      powers[i]=Math.hypot(e.x[i],e.y[i])
      points[i]=project(e.local.nodes[i].pos)
    }
    const amp=Math.max(1e-8,...powers.slice(64))
    for(let i=64;i<80;i++){
      const tri=e.local.nodes[i].tri.map(project),p=powers[i]/amp
      ctx.beginPath();ctx.moveTo(...tri[0]);ctx.lineTo(...tri[1]);ctx.lineTo(...tri[2]);ctx.closePath()
      ctx.fillStyle='rgb('+(12+23*p)+' '+(31+97*p)+' '+(44+110*p)+')'
      ctx.fill();ctx.lineWidth=1.5;ctx.strokeStyle='#6394a590';ctx.stroke()
    }
    m.edges.forEach(({i,j,current},index)=>{
      const a=points[i],b=points[j],c=current>=0?cyan:orange,w=Math.abs(current)/peak
      const bar=bars[index]
      bar.style.height=49*w+'%';bar.style.top=(50-(current>0?49*w:0))+'%';bar.style.background=c
      bar.parentNode.title=i+' → '+j+'  '+format(current)
      if(Math.abs(current)<1e-12){line(a,b,'#7492a0',2);return}
      line(a,b,'#081723',9);line(a,b,c,2+4*w)
      const start=current>0?a:b,end=current>0?b:a
      const dx=end[0]-start[0],dy=end[1]-start[1],d=Math.hypot(dx,dy)
      const pos=t=>[start[0]+dx*t,start[1]+dy*t],mid=pos(.55)
      for(const s of [-1,1])line(mid,[mid[0]-(dx*9+dy*s*7)/d,mid[1]-(dy*9-dx*s*7)/d],c,3.4)
      const mark=pos(.22+.56*((travel*(.5+w)+index/3)%1))
      circle(mark,3.5,'white')
    })
    for(let i=64;i<80;i++){
      const [x,y]=points[i],r=powers[i]
      circle([x,y],16,'#071927');circle([x,y],14,'#97bbcc');circle([x,y],12.5,'#0c2639')
      if(r>1e-8){
        const end=[x+10*e.x[i]/r,y-10*e.y[i]/r]
        line([x,y],end,'#f8f7e3',2.7);circle(end,2.6,'#f8f7e3')
      }else circle([x,y],2.4,'#8499a8')
    }
    ctx.font='bold 14px monospace';ctx.fillStyle='#e9ffff'
    ctx.fillText('01',points[68][0]+31,points[68][1]-10)
    ctx.fillText('05',points[72][0]+24,points[72][1]+25)
    ctx.fillText('09',points[76][0]-24,points[76][1]+25)
    $('wind').textContent=m.winding===null?'—':(m.winding>0?'+':'')+m.winding
    $('forward').textContent=m.positive+' / 12'
    $('current').textContent=m.current.toFixed(5)
    $('state').textContent=m.positive===12?'All forward':m.negative===12?'All reversed':m.positive+m.negative?'Mixed flow':'No loop flow'
    $('tv').textContent=e.time.toFixed(3)
    clock.value=e.time
    $('detail').textContent=m.negative+' reverse bonds. Central power fraction '+format(m.node)+'. '+(m.winding===null?'Winding undefined.':'Smallest signed current '+format(m.min)+'.')
  }
  function run(on){running=on;play.textContent=on?'Pause':'Play'}
  function seek(t){
    run(false);e=new GFD.Engine({seed});e.step(t);draw()
  }
  function select(k){
    seed=k
    buttons.forEach(b=>b.setAttribute('aria-pressed',b.dataset.seed===k))
    const [label,title,note,t]=cases[k]
    $('case').textContent=label;$('heading').textContent=title;$('summary').textContent=note
    $('event').hidden=!k.startsWith('tile')
    $('speed').value=k.startsWith('tile')?'0.04':'0.35'
    seek(t)
    run(k.toLowerCase().includes('whirl')&&!matchMedia('(prefers-reduced-motion: reduce)').matches)
  }
  function animate(t){
    const dt=Math.min(.06,(t-last)/1000);last=t
    if(running&&!document.hidden){
      const h=Math.min(10-e.time,dt*+$('speed').value)
      if(h>0)e.step(h)
      if(e.time>=10)run(false)
      travel+=dt
      draw()
    }
    requestAnimationFrame(animate)
  }
  for(const b of buttons)b.onclick=()=>select(b.dataset.seed)
  play.onclick=()=>{if(e.time>=10)seek(0);run(!running)}
  $('event').onclick=()=>seek(cases[seed][3])
  clock.oninput=()=>seek(+clock.value)
  $('start').onclick=()=>seek(0)
  function table(id,rows){
    $(id).innerHTML=rows.map(r=>'<tr>'+r.map(v=>'<td>'+v+'</td>').join('')+'</tr>').join('')
  }
  const sweep=model.sweep(101)
  $('p').oninput=()=>{
    const {p,ac,length,three,swing}=sweep[+$('p').value]
    $('pv').textContent=Math.round(100*p)+'%'
    table('meter',[['8 × variance · 48 samples',format(8*ac)],['8 × variance · 3 samples',format(8*three)],
      ['Measured swing squared',format(swing*swing)],['Length / swing²',swing>1e-8?format(length/swing**2):'Undefined'],
      ['Mean received · long time',((1-9*p/13)*50).toFixed(3)+'%']])
    $('meterNote').textContent='The isolated meter favours 50% odd. The exact long-time mean on the connected pair favours 0% odd. Neither experiment changes the initial mixture by optimization.'
  }
  $('amp').oninput=()=>{
    const m=+$('amp').value/100,r=model.response(m)
    $('av').textContent=m.toFixed(2)
    table('response',[['Phase shift',format(r.x0),format(r.drained)],['Stiffness',format(r.x1),format(r.bound)]])
    $('curv').textContent='Squared frequency '+format(r.omega2)+' at g = 1. '+(r.omega2<0?'Small imbalances grow initially.':'Small imbalances oscillate in the linearized model.')
  }
  $('law').onchange=()=>{
    const r=GravityPole.measure($('law').value),labels=['Scalar origin','Word 102','Signed exchange','Vortex +','Vortex −']
    table('pole',r.rows.map((q,j)=>[labels[j],format(q.amplitude),format(q.density)]))
    $('edge').textContent='Lowest energy '+format(r.energy)+' with curvature '+format(r.curvature)+'.'
  }
  $('probe').onclick=()=>{
    run(false);$('probe').disabled=true;$('wait').textContent='Measuring two probe phases…'
    setTimeout(()=>{
      try{
        const {x,series}=model.trial()
        table('trial',[4,8,12,16].map(i=>[x[i].toFixed(2),...series.map(r=>format(r[i]))]))
        $('gt').hidden=false
        $('wait').textContent=series[0].at(-1)*series[1].at(-1)<0?'The sign changes with phase at time 1. A universal positive G fails this test.':'Check the measured signs below.'
      }catch(err){$('wait').textContent=err.message}finally{$('probe').disabled=false}
    },60)
  }
  select('whirl');$('p').oninput();$('amp').oninput();$('law').onchange()
  requestAnimationFrame(animate)
})()
