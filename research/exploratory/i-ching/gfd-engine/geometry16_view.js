(()=>{
  'use strict'
  const g=Geometry16,d=Geometry16Data,$=id=>document.getElementById(id)
  const stats=(id,rows)=>$(id).innerHTML=rows.map(([k,v])=>`<div><small>${k}</small><div class="num">${v}</div></div>`).join('')
  const chart=(id,h,s)=>$(id).innerHTML=`<svg viewBox="0 0 520 ${h}" font-size="17" font-family="monospace" fill="currentColor">${s}</svg>`
  const curve=(a,x,y,c,dash=false)=>`<polyline points="${a.map((v,i)=>x(i)+','+y(v)).join(' ')}" fill="none" stroke="${c}" stroke-width="3" ${dash?'stroke-dasharray="7 6"':''}/>`+
    (dash?'':a.map((v,i)=>`<circle fill="${c}" cx="${x(i)}" cy="${y(v)}" r="4.7"/>`).join(''))
  const rows=d.release.rows
  function wave(){
    const q=rows[+$('step').value],x=i=>44+i*30,y=v=>106-87*v
    const grid=[1,0,-1].map(v=>`<path d="M39 ${y(v)}h467" stroke="#496872"/><text x="28" text-anchor="end" y="${y(v)+5}">${v}</text>`).join('')
    chart('wave',231,grid+curve(rows[0].profile,x,y,'#ffb06c',true)+curve(q.profile,x,y,'#76e2c1')+
      '<text x="40" y="222">Layer 0</text><text x="500" y="222" text-anchor="end">15</text>')
    $('t').value=q.t.toFixed(2)
    stats('readout',[['First mode',q.full.toFixed(4)],['Linear',q.linear.toFixed(4)],['Abs. error',Math.abs(q.full-q.linear).toExponential(1)]])
  }
  let timer
  function stop(){clearInterval(timer);timer=null;$('play').textContent='Play'}
  $('play').onclick=()=>{
    if(timer)return stop()
    if(+$('step').value===32)$('step').value=0
    $('play').textContent='Pause'
    timer=setInterval(()=>{$('step').stepUp();wave();if(+$('step').value===32)stop()},150)
  }
  $('reset').onclick=()=>{stop();$('step').value=0;wave()}
  $('step').oninput=()=>{stop();wave()}
  $('export').onclick=()=>{
    const csv=[['time','nonlinear','linear',...rows[0].profile.map((_,i)=>'layer_'+i)],...rows.map(q=>[q.t,q.full,q.linear,...q.profile])].join('\n')
    const a=document.createElement('a')
    a.href=URL.createObjectURL(new Blob([csv],{type:'text/csv'}))
    a.download='GFD-release.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)
  }
  function speed(){
    const Q=+$('power').value,k=+$('k').value,m=g.medium(Q),b=g.branch(Q,k)
    $('Q').value=Q
    const list=[['Frozen',m.frozenSpeed],['Wave at k',b.phase],['Relaxed',m.speed]]
    chart('speeds',143,list.map(([name,v],i)=>`<g transform="translate(0,${17+45*i})"><text y="8">${name}</text>
      <rect x="108" y="-8" width="${299*v/Math.max(...list.map(l=>l[1]))}" height="20" rx="4" fill="${['#b75c32','#1c5966','#138069'][i]}"/>
      <text y="8" x="518" text-anchor="end">${v.toFixed(6)}</text></g>`).join(''))
    $('summary').textContent=`Stiffness ${m.stiffness.toFixed(4)} divided by compressibility ${m.compress.toFixed(3)} gives the squared long-wave speed. This mode carries ${(100*b.weight).toFixed(4)}% of the linear release at this wave number.`
  }
  $('power').oninput=$('k').onchange=speed
  const words=[]
  function add(p,left,sign){
    if(!left.length)words.push({p,sign})
    left.forEach((v,j)=>add([...p,v],left.filter(x=>x!==v),j%2?-sign:sign))
  }
  add([],[0,1,2,3],1)
  const canvas=$('cloud'),ctx=canvas.getContext('2d')
  let angle=.62,spin,drag
  function cloud(){
    const n=+$('depth').value,h=2**(n-3),m=g.location(h)
    const w=canvas.clientWidth,H=canvas.clientHeight,scale=Math.min(w,H)*.45/m.r
    canvas.width=2*w;canvas.height=2*H
    ctx.setTransform(2,0,0,2,w,H)
    const pts=new Map()
    for(const {p,sign} of words){
      const [x,y,z]=[0,1,2].map(j=>p.reduce((s,a,i)=>s+GFD.S[a][j]*m.y[i],0)*scale)
      const t=z*Math.cos(angle)-x*Math.sin(angle)
      pts.set(p.join(''),{x:x*Math.cos(angle)+z*Math.sin(angle),y:y*.8-t*.6,z:.6*y+.8*t,sign})
    }
    for(const {p,sign} of words)if(sign===1){
      const a=pts.get(p.join(''))
      for(let i=0;i<3;i++){
        const q=[...p];[q[i],q[i+1]]=[q[i+1],q[i]]
        const b=pts.get(q.join(''))
        ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y)
        ctx.lineWidth=1.6;ctx.strokeStyle='#96b2ac';ctx.stroke()
      }
    }
    for(const a of Array.from(pts.values()).sort((a,b)=>a.z-b.z)){
      ctx.beginPath();ctx.arc(a.x,a.y,6+a.z/H*4,0,2*Math.PI)
      ctx.fillStyle=a.sign===1?'#0b7769':'#bd572d';ctx.fill();ctx.strokeStyle='#fffef7';ctx.stroke()
    }
    $('depthVal').value=n
    stats('coords',[['Bonds',m.depth],['Scaled radius',(m.r/(8*h)).toFixed(4)],['First order',[16,30,58][n-3]??'Untested']])
    $('orbitText').textContent='The 24 words approach 12 contacts in opposite-sign pairs. The first nonzero order of the linear scalar response was checked at depths 3, 4 and 5.'
  }
  function halt(){clearInterval(spin);spin=null;$('rotate').textContent='Rotate'}
  $('rotate').onclick=()=>{
    if(spin)return halt()
    $('rotate').textContent='Stop'
    spin=setInterval(()=>{angle+=.015;cloud()},40)
  }
  canvas.onpointerdown=e=>{halt();drag=e.clientX;canvas.setPointerCapture(e.pointerId)}
  canvas.onpointermove=e=>{if(drag!=null){angle+=(e.clientX-drag)/90;drag=e.clientX;cloud()}}
  canvas.onpointerup=canvas.onpointercancel=()=>{drag=null}
  $('depth').oninput=cloud;window.addEventListener('resize',cloud)
  let radii
  function contacts(){
    const a=radii[+$('elapsed').value]
    $('elapsedVal').value=a.t.toFixed(3)
    $('dots').innerHTML=a.r.map(v=>`<div><i style="transform:scale(${v*2})"></i>${v.toFixed(3)}</div>`).join('')
    stats('radii',[['Smallest',a.min.toFixed(4)],['Largest',a.max.toFixed(4)],['Spread',(a.max-a.min).toFixed(4)]])
  }
  function drive(){
    const axis=$('dir').value.split(',').map(Number),v=g.flux(.5,axis)
    radii=g.equalRadii({axis});contacts()
    $('flux').textContent=`Parallel flux coefficient ${v.parallel.toFixed(5)} for separate contacts and ${v.shared.toFixed(5)} for a shared radius. The separate model has transverse flux ${v.transverse.toFixed(5)}.`
  }
  $('elapsed').oninput=contacts;$('dir').onchange=drive
  function kernel(){
    const a=d.spatial.rows,j=+$('distance').value,q=a[j],x=i=>78+i*84,y=v=>16-18*Math.log10(Math.abs(v))
    const grid=[0,-3,-6,-9,-12].map(v=>`<path d="M64 ${16-18*v}h441" stroke="#c3d3c9"/><text x="3" y="${22-18*v}">1e${v}</text>`).join('')
    chart('kernel',274,grid+`<path d="M${x(j)} 12v224" stroke="#657c71" stroke-dasharray="4 4"/>`+
      curve(a.map(r=>r.contact),x,y,'#0b7769')+curve(a.map(r=>r.longitudinal),x,y,'#bd572d')+
      a.map((r,i)=>`<text x="${x(i)}" y="260" text-anchor="middle">${r.r}</text>`).join(''))
    $('distVal').value=q.r
    stats('kernels',[['Contact',q.contact.toExponential(1)],['Parallel',q.longitudinal.toExponential(1)],['Transverse',q.transverse.toExponential(1)]])
    $('dipole').textContent=`The measured dipole coefficient r³ × (transverse − parallel) / 3 is ${(q.r**3*(q.transverse-q.longitudinal)/3).toFixed(4)}. The long-wave prediction is ${d.spatial.limit.toFixed(4)}.`
  }
  $('distance').oninput=kernel
  const table=(id,items)=>$(id).innerHTML=items.map(a=>'<tr>'+a.map(v=>'<td>'+v+'</td>').join('')+'</tr>').join('')
  table('beats',[1,6,12].map(Q=>{const a=g.beats(Q);return [Q,...[a.plus,a.minus,a.ratio].map(v=>v.toFixed(6))]}))
  table('gains',[0,3,7].map(j=>{const a=d.equal.rows[j];return [a.n,...[a.repeated,a.free,a.exchangeBound].map(v=>v.toFixed(2))]}))
  wave();speed();cloud();drive();kernel()
})()
