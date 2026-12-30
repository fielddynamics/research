(()=>{
  'use strict'
  const d=PersistentData,p=Persistent,$=id=>document.getElementById(id),num=id=>+$(id).value
  const stats=(id,a)=>$(id).innerHTML=a.map(([k,v])=>`<div><small>${k}</small><div class="num">${v}</div></div>`).join('')
  const put=(id,v)=>$(id).textContent=v
  const svg=(id,box,body)=>$(id).innerHTML=`<svg viewBox="${box}" fill="currentColor" font-family="monospace" font-size="16">${body}</svg>`
  const teal='#087569',rust='#b75525'
  function plot(id,rows,h,v1,v2,min,max,ticks,labels,cursor){
    const x=q=>79+410*(h(q)-h(rows[0]))/(h(rows.at(-1))-h(rows[0]))
    const y=v=>18+155*(max-v)/(max-min)
    const marks=ticks.map(([v,t])=>`<path d="M76 ${y(v)}h420" stroke="${v===0?'#8da6a4':'#ccd5cc'}"/><text x="67" y="${y(v)+5}" text-anchor="end">${t}</text>`).join('')
    const line=(f,c,dash)=>`<polyline points="${rows.map(q=>x(q)+','+y(f(q))).join(' ')}" fill="none" stroke="${c}" stroke-width="3" stroke-dasharray="${dash?'7 5':'none'}"/>`+
      rows.map(q=>`<circle cx="${x(q)}" cy="${y(f(q))}" fill="${c}" r="${q===cursor?6:rows.length>10?1.5:3}"/>`).join('')
    svg(id,'0 0 520 215',marks+labels.map(([i,t])=>`<text x="${x(rows[i])}" y="202" text-anchor="middle">${t}</text>`).join('')+
      `<path d="M${x(cursor)} 8v168" stroke="#829494" stroke-dasharray="3 3"/>`+line(v2,rust,true)+line(v1,teal,false))
  }
  let timer,hand=1,rows
  const labels=['010','012','003','021','020','023','001','032','030','031','002','013']
  function draw(){
    const q=rows[num('step')],cw=q.current>0?1:-1,accent=cw>0?'#ffb06c':'#76e2c1'
    let s='<circle r="146" fill="none" stroke="#4b7275" stroke-width="2"/><circle r="101" fill="none" stroke="#43626b" stroke-dasharray="2 5"/>'
    q.phase.forEach((a,i)=>{
      const rotation=30*i,x=146*Math.sin(rotation*Math.PI/180),y=-146*Math.cos(rotation*Math.PI/180)
      s+=`<g transform="rotate(${rotation+15}) translate(0 -146) scale(${cw} 1)"><path d="M-6 -6L5 0L-6 6" stroke="${accent}" stroke-width="3" fill="none"/></g>
        <g transform="translate(${x},${y})"><circle r="21" fill="#17444c" stroke="${accent}" stroke-width="1.5"/>
        <g transform="rotate(${-a*180/Math.PI})"><path d="M-2 0H15M10 -4L15 0L10 4" stroke="#fffef7" stroke-width="2.3" fill="none"/></g>
        <circle r="3" fill="${accent}"/></g><text text-anchor="middle" x="${1.276*x}" y="${1.276*y+5}" font-size="13" fill="#bedbd7">${labels[i]}</text>`
    })
    svg('ring','-207 -201 414 405',s+`<g text-anchor="middle"><text y="-38" font-size="12" letter-spacing="3" fill="${accent}">WINDING</text>
      <text y="22" font-family="Georgia" font-size="62">${q.winding>0?'+5':'−5'}</text><text y="53" font-size="14">B · TIME</text></g>`)
    $('time').value=q.t.toFixed(3)
    stats('turn',[['Current sum',q.current.toFixed(5)],['Aligned',q.currents.filter(x=>x*cw>0).length+' / 12'],['State error',q.error.toExponential(1)]])
  }
  function stop(){clearInterval(timer);timer=null;put('play','Play')}
  function setup(){
    stop()
    rows=p.replay(num('mu'),hand)
    draw()
  }
  $('mu').onchange=setup
  $('reverse').onclick=()=>{hand=-hand;setup()}
  $('play').onclick=()=>{
    if(timer)return stop()
    if(num('step')===40)$('step').value=0
    put('play','Pause')
    timer=setInterval(()=>{$('step').stepUp();draw();if(num('step')===40)stop()},100)
  }
  $('step').oninput=()=>{stop();draw()}
  function trap(){
    const a=d.trap.scan.map(q=>p.floor(q.R)),r=a[num('radius')-960]
    $('radiusVal').value=r.R.toFixed(3)
    plot('trap',a,q=>q.R,q=>q.energy,q=>q.cap,6.8,10.8,[7,8,9,10].map(v=>[v,v]),[[0,'.960'],[10,'.970'],[20,'.980'],[30,'.990']],r)
    stats('trapping',[['Launch',r.energy.toFixed(4)],['Ceiling',r.cap.toFixed(4)],['Guaranteed',r.lower?(Math.floor(r.lower*10000)/100).toFixed(2)+'%':'—']])
    put('result',r.lower?'At least '+(Math.floor(r.lower*10000)/100).toFixed(2)+'% must remain in the original B chamber. The initial radius exceeds the sufficient threshold of 0.979129.':'This bound gives no minimum here. Trapping remains possible below the sufficient threshold of 0.979129.')
  }
  function sample(){
    const a=d.trap.rows[num('sample')]
    $('sampleVal').value='t = '+a.t.toFixed(3)
    put('retention',`${(100*a.share).toFixed(3)}% remains in the original B chamber. ${(100*a.outer).toFixed(5)}% has reached the surrounding cells.`)
  }
  function pole(){
    const key=$('branch').value,a=d.energy[key],q=a[num('wave')]
    $('waveVal').value=q.k
    plot('pole',a,x=>Math.log10(x.k),x=>Math.log10(x.pole/a.at(-1).pole),x=>Math.log10(x.phase/a.at(-1).phase),-4.1,.15,[[0,'1'],[-1,'.1'],[-2,'.01'],[-3,'.001'],[-4,'.0001']],[[0,'.001'],[3,'.01'],[6,'.1']],q)
    stats('values',[['Energy χ',q.energy.toPrecision(5)],['k² χ',q.pole.toExponential(2)],['k² phase',q.phase.toExponential(2)]])
    put('verdict',key==='vortex'?'The rotating solution carries current between sites. The long-range phase response requires an external phase reference.':'This four-layer solution is unstable. The plot follows its axis. Directions where the stiffness vanishes require separate tests.')
  }
  function probes(){
    const a=d.cycles,q=a[num('cycle')-1]
    $('cycles').value=q.cycles
    plot('probes',a,v=>v.cycles,v=>v.a,v=>v.b,-.06,.02,[-.06,-.04,-.02,0,.02].map(v=>[v,v]),a.map((v,i)=>[i,i+1]),q)
    stats('motion',[['Probe A',q.a.toExponential(2)],['Probe B',q.b.toExponential(2)],['Signs',q.a*q.b<0?'Opposite':'Same']])
  }
  $('csv').onclick=()=>{
    const a=document.createElement('a'),s='time,central_B_fraction,other_cells_fraction\n'+d.trap.rows.map(q=>[q.t,q.share,q.outer].join(',')).join('\n')
    a.href=URL.createObjectURL(new Blob([s],{type:'text/csv'}));a.download='Pascal-release.csv';a.click()
    setTimeout(()=>URL.revokeObjectURL(a.href),4000)
  }
  $('radius').oninput=trap;$('sample').oninput=sample;$('branch').onchange=$('wave').oninput=pole;$('cycle').oninput=probes
  put('gapV',d.modes.vortex[0].gap.toFixed(6));put('gapP',d.modes.pattern[0].gapX.toFixed(6))
  $('ratio').innerHTML=[d.scale.rows[0],d.scale.tuned,d.scale.rows[1],d.scale.rows[5]].map(q=>`<tr><td>${q.mu.toFixed(5)}</td><td>${q.anisotropy.toFixed(5)}</td></tr>`).join('')
  trap();sample();pole();probes();setup()
})()
