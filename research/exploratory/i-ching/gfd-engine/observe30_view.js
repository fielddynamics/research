;(()=>{
  'use strict'
  const $=id=>document.getElementById(id),sim=Observe30
  let e,rows,running=true,focus
  const fmt=v=>Math.abs(v)<1e-10?'≈ 0':v.toPrecision(4)
  function canvas(id){
    const c=$(id),w=c.clientWidth,h=c.clientHeight,k=devicePixelRatio||1
    c.width=w*k;c.height=h*k
    const ctx=c.getContext('2d')
    ctx.scale(k,k)
    return {ctx,w,h}
  }
  function mesh(){
    const {ctx,w,h}=canvas('mesh')
    ctx.font='12px system-ui'
    for(let s=0;s<2;s++){
      ctx.fillStyle='#f5faf9';ctx.fillText('Tet'+('AB'[s]),w*(s/2+.02),18)
    }
    const size=Math.min(w/4-10,(h-26)/1.74)
    for(let i=0;i<128;i++){
      const {side,f,tri}=e.local.nodes[i],verts=GFD.triangle(side,f,[])
      const x=(2*side+f%2+.5)*w/4,y=24+Math.floor(f/2)*(h-24)/2
      if(i%16===0){
        ctx.fillStyle=f===0?'#86e4d3':'#c2dcde'
        ctx.fillText(f,x-size*.45,y+15)
      }
      const a=Math.min(1,Math.hypot(e.x[i],e.y[i])*2.8/Math.sqrt(e.reference.norm))
      ctx.fillStyle='rgb('+(22+a*100)+','+(64+a*177)+','+(80+a*140)+')'
      const hit=focus.includes(i)
      ctx.strokeStyle=hit?'#ffc46b':'#0d2b38';ctx.lineWidth=hit?1.8:1
      ctx.beginPath()
      for(const p of tri){
        const [u,v,b]=verts.map(t=>(GFD.dot(p,t)+1)/4)
        ctx.lineTo(x+size*(b-v)/2,y+size*(1-u)*.866)
      }
      ctx.closePath();ctx.fill();ctx.stroke()
    }
  }
  function draw(){
    const r=rows.at(-1)
    $('time').textContent='t = '+r.t.toFixed(2)
    $('play').textContent=running?'Pause':'Run'
    $('status').textContent=running?'Running':'Paused'
    mesh()
    const {ctx,w,h}=canvas('plot'),a=rows.slice(-401),top=Math.max(.1,...a.map(q=>Math.max(q.polarization,q.scalar+q.vector)))*1.1
    ctx.font='12px system-ui';ctx.fillStyle='#b9d5d4';ctx.strokeStyle='#385565'
    for(const f of [0,.5,1]){
      const y=14+(1-f)*(h-32)
      ctx.fillText((top*f).toFixed(2),0,y+4)
      ctx.beginPath();ctx.moveTo(39,y);ctx.lineTo(w,y);ctx.stroke()
    }
    for(const [color,get] of [['#66e1d2',v=>v.polarization],['#ffc46b',v=>v.scalar+v.vector]]){
      ctx.beginPath();ctx.lineWidth=2;ctx.strokeStyle=color
      a.forEach((q,i)=>ctx.lineTo(39+(w-42)*i/400,14+(1-get(q)/top)*(h-32)))
      ctx.stroke()
    }
    const values=[
      ['Directed winding + / −',r.positive+' / '+r.negative],
      ['Selected winding',r.winding??'undefined'],
      ['Weakest shared flow',fmt(r.minFlow)],
      ['TIME loop A',fmt(r.loopA)],['TIME loop B',fmt(r.loopB)],
      ['TIME A → Origin',fmt(r.timeAtoOrigin)],['Origin → TIME B',fmt(r.originToTimeB)],
      ['Origin polarization',fmt(r.originSpin)],['Shape speed',fmt(r.shapeSpeed)],
      [e.config.count===2?'Cell 2 power':'Total power',fmt(e.config.count===2?r.outside:r.power)]]
    $('values').innerHTML=values.map(([k,v])=>'<div class="row"><span>'+k+'</span><b>'+v+'</b></div>').join('')
    $('error').textContent='Power drift '+Math.abs(r.power-e.reference.norm).toExponential(1)+' · Energy drift '+Math.abs(r.energy-e.reference.energy).toExponential(1)
  }
  function start(){
    $('note').textContent=''
    e=sim.launch($('launch').value,+$('count').value,+$('g').value)
    focus=Surface30.loops(e).find(p=>p.side==='A'&&p.p.join()==='-1,-0.5,0.5').ids
    rows=[sim.read(e)]
    draw()
  }
  function advance(n){
    try{
      for(let i=0;i<n;i++){e.step(.01);rows.push(sim.read(e))}
      if(rows.length>10001)rows.splice(0,rows.length-10001)
    }catch(err){running=false;$('note').textContent=err.message}
    draw()
  }
  function download(name,body){
    const url=URL.createObjectURL(new Blob([body],{type:'application/octet-stream'}))
    const a=document.createElement('a');a.href=url;a.download=name;a.click()
    setTimeout(()=>URL.revokeObjectURL(url),1000)
  }
  $('play').onclick=()=>{running=!running;draw()}
  $('step').onclick=()=>{running=false;advance(1)}
  $('reset').onclick=()=>{running=false;start()}
  $('event').onclick=()=>{
    running=false;$('launch').value='base';$('count').value='1';$('g').value='1'
    start();advance(328)
  }
  $('save').onclick=()=>download('gfd-monitor.csv',[Object.keys(rows[0]).join(','),...rows.map(r=>Object.values(r).join(','))].join('\n')+'\n')
  $('state').onclick=()=>download('gfd-state.json',JSON.stringify(e.snapshot()))
  for(const key of ['launch','count','g'])$(key).onchange=()=>{running=true;start()}
  start()
  window.addEventListener('resize',draw)
  setInterval(()=>{if(running&&!document.hidden)advance(2)},40)
})()
