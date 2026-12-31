;(()=>{
  'use strict'
  const $=id=>document.getElementById(id),w=Walk32
  const names=['Earth','Mountain','Water','Wind','Thunder','Fire','Lake','Heaven']
  const p=JSON.parse($('data').textContent),routes={pi:p.digits,reverse:[...p.digits].reverse(),shortest:w.shortest()}
  let rows,timer,events
  const tiles=new Map(),boxes=[]
  const fmt=x=>Math.abs(x)<1e-11?'0':x.toPrecision(5)
  function glyph(i){
    const s=i.toString(2).padStart(3,'0')
    return '<svg viewBox="0 0 28 22" aria-label="'+names[i]+'">'+[...s].map((b,j)=>'<path stroke="#d7e8e9" stroke-width="4" d="M0 '+(19-8*j)+(b==='1'?'h28':'h11m6 0h11')+'"/>').join('')+'</svg>'
  }
  for(let a=-1;a<8;a++)for(let b=-1;b<8;b++){
    const box=document.createElement('div')
    if(a<0||b<0)box.innerHTML=a===b?'':glyph(Math.max(a,b))
    else{box.title=names[a]+' → '+names[b];boxes.push(box)}
    $('grid').append(box)
  }
  function plot(n){
    const c=$('plot'),width=c.clientWidth,height=c.clientHeight,scale=devicePixelRatio||1
    c.width=width*scale;c.height=height*scale
    const ctx=c.getContext('2d')
    ctx.scale(scale,scale)
    const moving=$('read').value==='moving',truth=moving?'current':'frozen',read=moving?'latestRead':'frozenRead'
    const bound=Math.max(...rows.flatMap(r=>[Math.abs(r[truth]),Math.abs(r[read])]))
    const x=i=>54+(width-64)*i/(rows.length-1),y=v=>height/2-9-(height-42)*v/(2*bound)
    ctx.fillStyle='#40605d';ctx.strokeStyle='#d5dad7';ctx.font='12px system-ui'
    for(const v of [bound,0,-bound]){
      ctx.fillText(v.toFixed(4),0,y(v)+5)
      ctx.beginPath();ctx.moveTo(x(0),y(v));ctx.lineTo(x(rows.length-1),y(v));ctx.stroke()
    }
    for(const i of [0,Math.floor(rows.length/2)-1,rows.length-1])ctx.fillText(i+1,x(i)-10,height-2)
    for(const [k,color] of [[truth,'#096969'],[read,'#b3561c']]){
      ctx.beginPath();ctx.lineWidth=2;ctx.strokeStyle=color
      if(k===read)ctx.setLineDash([5,3])
      rows.forEach((r,i)=>ctx.lineTo(x(i),y(r[k])))
      ctx.stroke();ctx.setLineDash([])
    }
    ctx.strokeStyle='#203844';ctx.lineWidth=1;ctx.beginPath()
    ctx.moveTo(x(n-1),0);ctx.lineTo(x(n-1),height-20);ctx.stroke()
    $('actual').textContent='Actual '+fmt(rows[n-1][truth])
    $('memory').textContent='Last readings '+fmt(rows[n-1][read])
    $('note').textContent=moving?'At t = '+rows[n-1].time.toFixed(2)+', the orange trace uses the most recent value on each bond. Each value can come from a different time. The green trace reads all twelve together.':'Here every observation refers to one saved field. Once all twelve bonds have been visited, the two curves agree exactly.'
  }
  function draw(){
    const n=+$('slider').value,r=rows[n-1],visited=new Set(rows.slice(0,n).map(v=>v.id))
    boxes.forEach((b,i)=>{
      const s=w.atlas[i].sign,hit=visited.has(i)
      b.className='cell'+(hit?s===1?' pos':s===-1?' neg':' hit':'')+(i===r.id?' current':'')
      b.textContent=hit?s===1?'+':s===-1?'−':'·':''
    })
    $('digit').textContent=r.a+' + '+r.d+' ≡ '+r.b+' (mod 8)'
    $('step').textContent='Step '+n+' / '+rows.length
    $('move').textContent=names[r.a]+' → '+names[r.b]
    const label=[r.tile>>4,(r.tile>>2)&3,r.tile&3].join('')
    $('address').textContent='Word '+r.word+' · tile A'+label+' · '+(r.fresh?'first visit':'repeat')
    $('counts').innerHTML=[['Cycle rank',r.rank,7],['Bonds',r.bonds,12],['Directed bonds',r.directions,24],['Hexagrams',r.addresses,64]].map(([s,v,t])=>'<div>'+s+'<strong>'+v+' / '+t+'</strong></div>').join('')
    $('event').textContent=events.get(n)?.join(' ')||('Trigrams seen: '+r.vertices+' of 8. '+(r.sign?'This is a Pascal shell transition.':'This transition samples no core bond.'))
    if(!tiles.has(r.tile))tiles.set(r.tile,w.experiment(r.tile))
    const launch=tiles.get(r.tile)
    $('launch').textContent='At t = 0.5 the signed current is '+fmt(launch.current)+' in the corner model. Its full cycle norm is '+fmt(launch.cycle)+'.'
    for(const b of $('jumps').children)b.classList.toggle('active',+b.textContent===n)
    plot(n)
  }
  function stop(){clearInterval(timer);timer=null;$('play').textContent='Play'}
  function choose(n){stop();$('slider').value=n;draw()}
  function restart(){
    stop()
    rows=w.sample(routes[$('route').value])
    events=new Map()
    for(const [k,n,t] of [['vertices',8,'All eight trigrams.'],['rank',7,'Seven cycle components distinguishable for a fixed, divergence-free flow.'],['bonds',12,'Every physical bond seen at least once.'],['directions',24,'Both directions seen on every bond.'],['addresses',64,'All 64 hexagrams seen.']]){
      const i=rows.find(r=>r[k]===n).step
      events.set(i,[...(events.get(i)||[]),t])
    }
    $('jumps').replaceChildren()
    for(const n of [...events.keys()].sort((a,b)=>a-b)){
      const b=document.createElement('button');b.textContent=n;b.onclick=()=>choose(n)
      $('jumps').append(b)
    }
    $('slider').max=rows.length
    choose(rows.find(r=>r.bonds===12).step)
  }
  $('route').onchange=restart
  $('read').onchange=draw
  $('slider').oninput=()=>choose($('slider').value)
  $('prev').onclick=()=>choose(+$('slider').value-1)
  $('next').onclick=()=>choose(+$('slider').value+1)
  $('play').onclick=()=>{
    if(timer)return stop()
    if(+$('slider').value===rows.length)choose(1)
    $('play').textContent='Pause'
    timer=setInterval(()=>{if(document.hidden)return;$('slider').stepUp();draw();if(+$('slider').value===rows.length)stop()},100)
  }
  $('csv').onclick=()=>{
    const body=[Object.keys(rows[0]).join(','),...rows.map(r=>Object.values(r).join(','))].join('\n')+'\n'
    const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([body],{type:'text/csv'}))
    a.download=$('route').value+'.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2000)
  }
  window.addEventListener('resize',draw)
  restart()
})()
