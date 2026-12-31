;(()=>{
  'use strict'
  const $=id=>document.getElementById(id),lab=Sectors34
  const names=['Earth','Mountain','Water','Wind','Thunder','Fire','Lake','Heaven']
  const colors=['#395570','#086659','#a64020']
  const code=i=>'A'+i.toString(4).padStart(3,'0')
  const percent=x=>(x*100).toFixed(2)+'%'
  let config,timer,scan
  function field(r){
    const coords=[[195,59],[310,220],[80,220]],currents=[r.flow0,r.flow1,r.flow2]
    const max=Math.max(...currents.map(Math.abs),1e-12)
    const w=currents.every(v=>v>1e-8)?1:currents.every(v=>v< -1e-8)?-1:0
    $('title').textContent=w===1?'Winding +1':w===-1?'Winding −1':'No directed triangle here'
    let svg='<g text-anchor="middle" font-family="system-ui">'
    coords.forEach(([x,y],i)=>{
      const [a,b]=coords[(i+1)%3],j=currents[i],width=1+4*Math.sqrt(Math.abs(j)/max)
      const color=Math.abs(j)>1e-8?'#ffd487':'#527481'
      const angle=Math.atan2(b-y,a-x)*180/Math.PI+(j<0?180:0)
      svg+='<line x1="'+x+'" x2="'+a+'" y1="'+y+'" y2="'+b+'" stroke-width="'+width+'" stroke="'+color+'"/>'
      if(Math.abs(j)>1e-8)svg+='<path transform="translate('+(a+x)/2+' '+(b+y)/2+') rotate('+angle+')" d="M-7 -8L10 0L-7 8Z" fill="'+color+'"/>'
    })
    coords.forEach(([x,y],i)=>{
      const a=r['x'+i],b=r['y'+i],p=Math.hypot(a,b)
      svg+='<g transform="translate('+x+' '+y+')"><circle r="36" stroke="#80d3c3" stroke-width="2" fill="#143844"/>'
      if(p>1e-11)svg+='<g transform="rotate('+(-Math.atan2(b,a)*180/Math.PI)+')"><path stroke="#fffdf0" stroke-width="3" d="M0 0H28"/><circle cx="28" r="4" fill="white"/></g>'
      svg+='<circle r="4" fill="#80d3c3"/><text y="'+(i?54:-44)+'" fill="white" font-size="15">+'+'XYZ'[i]+'</text></g>'
    })
    svg+='<text x="195" y="150" fill="#98e0d4" font-size="12">+X → +Y</text><text x="195" y="173" fill="#fff9ec" font-size="17">'+(Math.abs(r.J)<1e-11?'0':r.J.toPrecision(3))+'</text></g>'
    $('phases').innerHTML=svg
  }
  function plot(n){
    const c=$('plot'),W=c.clientWidth,H=c.clientHeight,d=devicePixelRatio||1
    c.width=W*d;c.height=H*d
    const ctx=c.getContext('2d');ctx.scale(d,d)
    const low=Math.min(.8,...scan.rows.map(r=>r.sensitive))
    const y=v=>14+(1-v)/(1-low)*(H-43),x=i=>38+i*(W-48)/400
    ctx.font='12px system-ui';ctx.fillStyle='#365356'
    for(const v of [low,(1+low)/2,1]){
      ctx.fillText(v.toFixed(2),0,y(v)+4);ctx.fillStyle='#bed5cc';ctx.fillRect(x(0),y(v),x(400)-38,1);ctx.fillStyle='#365356'
    }
    for(let t=0;t<=8;t+=2)ctx.fillText(t,x(t*50)-3,H-7)
    ctx.fillStyle='#087765';ctx.fillRect(x(0),13,x(400)-38,2)
    ctx.beginPath()
    scan.rows.forEach((r,i)=>ctx.lineTo(x(i),y(r.sensitive)))
    ctx.strokeStyle='#ac491f';ctx.lineWidth=2;ctx.stroke()
    ctx.fillStyle='#133f48';ctx.fillRect(x(n),4,1,H-26)
    ctx.beginPath();ctx.arc(x(n),y(scan.rows[n].sensitive),4,0,Math.PI*2);ctx.fill()
  }
  function draw(){
    const n=+$('slider').value,r=scan.rows[n],shares=[r.fixed,r.plus,r.minus]
    $('labels').innerHTML=shares.map((x,i)=>'<div style="color:'+colors[i]+'">'+['Invariant','+120°','−120°'][i]+'<b>'+percent(x)+'</b></div>').join('')
    $('bars').innerHTML=shares.map((x,i)=>'<span style="background:'+colors[i]+';width:'+x*100+'%"></span>').join('')
    $('ref').textContent='1.0000'
    $('rate').textContent=r.sensitive.toFixed(4)
    $('now').textContent='t = '+r.t.toFixed(2)
    $('b').textContent=percent(r.received/scan.norm)
    $('note').textContent='Initial power '+scan.norm.toFixed(4)+' · Energy '+scan.energy.toFixed(6)+(config.count>1?' · Outside center '+percent(Math.max(0,r.outside)):'')
    field(r);plot(n)
  }
  function stop(){clearInterval(timer);timer=null;$('play').textContent='Play'}
  function restart(){
    stop()
    config={mode:$('mode').value,model:$('model').value}
    for(const key of ['tile','mask','g','count'])config[key]=+$(key).value
    scan=lab.scan(config)
    const a=Walk32.atlas.find(o=>o.tile===config.tile)
    $('orbit').textContent=[a.a,a.b,a.a^a.b].map(i=>names[i]).join(' → ')+' · χ '+a.sign
    $('hits').textContent=scan.hits+' / 400'
    $('near').hidden=config.count===1
    $('neighbors').innerHTML=scan.counts.map((v,i)=>'<div>'+(i?'Port '+(i-1):'Center')+'<strong>'+v+'</strong></div>').join('')
    $('peak').disabled=!scan.hits
    draw()
  }
  for(const t of lab.triples.slice(1))$('tile').add(new Option(t.map(code).join(' → '),t[0],false,t[0]===6))
  document.querySelectorAll('body > nav select').forEach(s=>s.onchange=restart)
  $('slider').oninput=()=>{stop();draw()}
  $('peak').onclick=()=>{stop();$('slider').value=scan.peakIndex;draw()}
  $('plot').onclick=e=>{stop();$('slider').value=Math.round(400*(e.offsetX-38)/($('plot').clientWidth-48));draw()}
  $('play').onclick=()=>{
    if(timer)return stop()
    if(+$('slider').value===400)$('slider').value=0
    $('play').textContent='Pause'
    timer=setInterval(()=>{const n=+$('slider').value+1;$('slider').value=n;draw();if(n>=400)stop()},45)
  }
  $('csv').onclick=()=>{
    const a=document.createElement('a')
    a.href=URL.createObjectURL(new Blob([Time33.csv(scan.rows)],{type:'text/csv'}))
    a.download='sector-'+Object.values(config).join('-')+'.csv';a.click()
    setTimeout(()=>URL.revokeObjectURL(a.href),2000)
  }
  function table(){
    const r=Bench34.runs.find(s=>s.count===+$('size').value&&s.probes===$('family').value)
    const n=Bench34.times.indexOf(+$('sample').value)
    const names=r.probes==='tile'?['A001','A012','A013']:['Equal phase','+120°','−120°']
    $('rows').innerHTML=names.map((name,i)=>'<tr><td>'+name+'</td>'+[...r.acc,r.even].map(col=>{
      const v=col[i][n]
      return '<td class="'+(v>0?'in':'out')+'">'+(v>=0?'+':'')+v.toFixed(7)+'</td>'
    }).join('')+'</tr>').join('')
    const a=r.even.map(row=>row[n])
    $('verdict').textContent=Math.max(...a)*Math.min(...a)<0?'The rotation effect changes sign between probes.':'The three probes agree in sign here. Compare the other sample times.'
  }
  document.querySelectorAll('#panel select').forEach(s=>s.onchange=table)
  window.addEventListener('resize',draw)
  table();restart()
})()
