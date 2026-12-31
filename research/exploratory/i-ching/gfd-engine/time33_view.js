;(()=>{
  'use strict'
  const $=id=>document.getElementById(id),lab=Time33
  const P=[[306,187],[108,209],[180,23],[54,93],[252,71],[180,257]]
  const titles=['+X','+Y','+Z','−X','−Y','−Z']
  const names=['Earth','Mountain','Water','Wind','Thunder','Fire','Lake','Heaven']
  let scan,timer,config
  function field(r){
    const hot=new Set(),j=lab.bonds.map((_,k)=>r['j'+k])
    for(const f of lab.faces){
      const list=f.map((i,k)=>{
        const h=f[(k+1)%3],m=lab.bonds.findIndex(([a,b])=>a===Math.min(i,h)&&b===Math.max(i,h))
        return [m,i<h?j[m]:-j[m]]
      })
      if([1,-1].some(s=>list.every(([,v])=>s*v>1e-8)))for(const [m] of list)hot.add(m)
    }
    const max=Math.max(1e-12,...j.map(Math.abs))
    let svg=''
    lab.bonds.forEach(([i,h],k)=>{
      const [x,y]=P[i],[a,b]=P[h],len=Math.hypot(a-x,b-y)
      const color=hot.has(k)?'#ffd17c':'#67d6cd',w=Math.abs(j[k])/max
      const angle=Math.atan2(b-y,a-x)*180/Math.PI+(j[k]<0?180:0)
      svg+='<line x1="'+x+'" y1="'+y+'" x2="'+a+'" y2="'+b+'" stroke="'+color+'" opacity="'+(Math.abs(j[k])>1e-10?.8:.2)+'" stroke-width="'+(1+4*Math.sqrt(w))+'"/>'
      if(Math.abs(j[k])>1e-10)svg+='<path fill="'+color+'" transform="translate('+(a+x)/2+' '+(b+y)/2+') rotate('+angle+') translate('+(len*.16)+' 0)" d="M-6 -5L7 0L-6 5Z"/>'
    })
    P.forEach(([x,y],i)=>svg+='<circle fill="#133f48" stroke="#a6e4df" cx="'+x+'" cy="'+y+'" r="16"/><text x="'+x+'" y="'+(y+5)+'" text-anchor="middle" font-size="13" fill="white">'+titles[i]+'</text>')
    $('core').innerHTML=svg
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
    const n=+$('slider').value,r=scan.rows[n]
    $('title').textContent=r.loops+' directed '+(r.loops===1?'triangle':'triangles')
    $('result').textContent=Math.abs(1-r.sensitive)<1e-8?'Equal rates':r.sensitive<0?'Contact phase reversed':'Different rates'
    $('ref').textContent='Reference 1.0000'
    $('contact').textContent='Contact '+r.sensitive.toFixed(4)
    $('now').textContent='t = '+r.t.toFixed(2)
    $('signal').textContent=Math.abs(r.signed)<1e-12?'0':r.signed.toPrecision(4)
    $('transfer').textContent=(100*r.received/config.amp**2).toFixed(2)+'%'
    field(r);plot(n)
  }
  function stop(){clearInterval(timer);timer=null;$('play').textContent='Play'}
  function restart(){
    stop()
    config={model:$('model').value}
    for(const k of ['tile','amp','g','mask'])config[k]=+$(k).value
    scan=lab.scan(config)
    const r=Walk32.atlas.find(a=>a.tile===config.tile)
    $('address').textContent=names[r.a]+' → '+names[r.b]+' · Word '+r.word+' · χ '+r.sign
    $('hits').textContent=scan.hits+' / 400'
    $('lock').textContent=scan.lock===null?'Undefined':scan.lock.toFixed(4)
    $('peak').disabled=!scan.hits
    draw()
  }
  for(let i=0;i<64;i++)$('tile').add(new Option('A'+i.toString(4).padStart(3,'0'),i,false,i===6))
  document.querySelectorAll('select').forEach(s=>s.onchange=restart)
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
    a.href=URL.createObjectURL(new Blob([lab.csv(scan.rows)],{type:'text/csv'}))
    a.download='TIME-'+Object.values(config).join('-')+'.csv';a.click()
    setTimeout(()=>URL.revokeObjectURL(a.href),2000)
  }
  $('panel').innerHTML='<small>Separate five-cell test · fixed A012 source at 0.75 · corner coupling</small><h2>Do two probes fall together?</h2><p>Positive values mean more inward acceleration than in vacuum. The contact clock suggests an inward response throughout. The reference clock predicts zero.</p><table><tr><th>Time</th><th>Log rate ratio</th><th>A001 excess</th><th>A012 excess</th></tr>'+
    Bench33.map(row=>'<tr>'+row.map((v,i)=>'<td>'+(i?(v>=0?'+':'')+v.toFixed(i===1?5:7):v.toFixed(1))+'</td>').join('')+'</tr>').join('')+'</table><footer>Recorded from the five-cell solver. The log rate ratio predicts only a sign without a speed scale. Excess values measure the curvature of a wave centroid in bond lengths per model time squared. They depend on the probe.</footer>'
  window.addEventListener('resize',draw)
  restart()
})()
