;(()=>{
  'use strict'
  const $=id=>document.getElementById(id),s=SourceStudy
  const rows=Circulation.pascal(),cells=[],flips=[]
  let active=10,timer
  const scientific=n=>Math.abs(n)<1e-12?'0':n.toExponential(3)
  const fmt=n=>Math.abs(n)<1e-12?'0':n.toFixed(6)
  function table(id,data){
    $(id).innerHTML=data.map(r=>'<tr>'+r.map(x=>'<td>'+x+'</td>').join('')+'</tr>').join('')
  }
  function graph(id,series,lo,hi,labels){
    const text=(x,y,t,c,align='start')=>'<text x="'+x+'" y="'+y+'" fill="'+c+'" text-anchor="'+align+'">'+t+'</text>'
    const dark=id==='chart',ink=dark?'#a2c7cf':'#527073'
    let svg='<svg role="img" aria-label="'+labels.join(' and ')+'" viewBox="0 0 460 167" font-size="13">'
    for(let i=0;i<3;i++){
      const y=128-50*i
      svg+='<path d="M52 '+y+'h393" stroke="'+(dark?'#375963':'#c7d5cf')+'"/>'+text(45,y+4,+(lo+(hi-lo)*i/2).toFixed(4),ink,'end')
    }
    const end=dark?1:.2
    for(let j=0;j<=4;j++)svg+=text(52+393*j/4,148,String(+((end*j/4).toFixed(2))),ink,'middle')
    series.forEach((a,i)=>{
      const c=dark?'#8ce6d4':i?'#ae482c':'#117166'
      const pts=a.map((v,j)=>(52+393*j/(a.length-1))+','+(128-100*(v-lo)/(hi-lo))).join(' ')
      svg+='<polyline fill="none" points="'+pts+'" stroke="'+c+'" stroke-width="2.8"/>'+text(52+190*i,16,labels[i],c)
    })
    $(id).innerHTML=svg+'</svg>'
  }
  function axis(t){
    const a=document.createElement('span');a.textContent=t;$('atlas').append(a)
  }
  axis('');for(let j=0;j<8;j++)axis(j)
  const u=s.ground().u
  const gamma=rows.map((_,m)=>rows.reduce((v,r,i)=>v+r.sign*u[64+rows[i^m].tile],0)*Math.sign(u[128])/Math.sqrt(24))
  rows.forEach((r,m)=>{
    if(m%8===0)axis(m/8)
    const b=document.createElement('button');b.textContent=r.word
    b.className=Math.abs(gamma[m])<1e-10?'':gamma[m]>0?'pos':'neg'
    b.setAttribute('aria-label','Change '+r.word+', bits '+r.bits)
    b.onclick=()=>choose(m);$('atlas').append(b);cells.push(b)
  })
  for(let i=0;i<6;i++){
    const b=document.createElement('button');b.innerHTML=(i+1)+'<i></i>'
    b.setAttribute('aria-label','Change line '+(i+1))
    b.onclick=()=>choose(active^(32>>i));$('switch').append(b);flips.push(b)
  }
  function cluster(){
    clearTimeout(timer)
    $('clusterMask').textContent=rows[active].word
    $('outer').replaceChildren();$('shell').textContent='Computing the 17-cell field…'
    timer=setTimeout(()=>{
      const t=s.cluster(active,+$('strength').value,8).at(-1)
      table('outer',[['Scalar',scientific(t.scalarMean),scientific(t.scalar)],['Radial',scientific(t.radialMean),scientific(t.radial)],
        ['Transverse','—',scientific(t.transverse)]])
      $('shell').textContent='Outer power share '+(100*t.outer).toFixed(5)+'%. '+(t.scalarMean>1e-12?'A coherent scalar signal reaches the outer shell.':t.scalar>1e-12?'Local scalar amplitudes cancel in the shell average.':'The scalar amplitude vanishes at every site.')
    },75)
  }
  function choose(m){
    active=m
    const row=rows[m],lit=Math.abs(gamma[m])>1e-12
    cells.forEach((b,i)=>b.setAttribute('aria-pressed',i===m))
    flips.forEach((b,i)=>b.setAttribute('aria-pressed',row.bits[i]==='1'))
    $('word').textContent='Word '+row.word+'  /  '+row.bits
    $('result').textContent=lit?'The scalar channel opens':'The scalar channel stays silent'
    $('weight').textContent=row.weight;$('gamma').textContent=fmt(gamma[m])
    const e=s.masked(m)
    $('energy').textContent=e.reference.energy.toFixed(3)
    const path=Array.from({length:81},(_,i)=>{
      if(i)e.step(1/80)
      return Math.hypot(e.x[128],e.y[128])
    })
    graph('chart',[path],0,.08,['Model time 0 to 1'])
    $('local').textContent='At time 1 the magnitude is '+fmt(path.at(-1))+'. '+(lit?'The same 24 masks have multiplicity 105 and one reflected Yang Hui hit.':'All 40 masks with repeated digits cancel in this measurement.')
    cluster()
  }
  $('reset').onclick=()=>choose(0)
  $('strength').onchange=cluster
  let probing
  $('g').oninput=()=>{
    const g=+$('g').value
    $('gv').textContent=g.toFixed(2)
    clearTimeout(probing)
    probing=setTimeout(()=>{
      const r=s.differential({g,steps:12}),last=r.at(-1)
      table('probe',[['Peak direct amplitude',scientific(Math.max(...r.map(q=>q.emitted)))],
        ['Probe phase lag',fmt(last.lag)+' rad'],['Power in original mode',(100*last.fraction).toFixed(3)+'%'],
        ['Instantaneous shift floor',fmt(last.floor)]])
    },60)
  }
  let reading
  $('rho').oninput=()=>{
    const rho=+$('rho').value/100
    $('rv').textContent=rho.toFixed(2)
    clearTimeout(reading)
    reading=setTimeout(()=>{
      const r=s.readVortex(rho)
      $('ports').innerHTML=r.ports.slice(1).map((p,i)=>'<div class="line"><small>Port '+(i+1)+'</small><span style="flex:1"><i style="display:block;height:10px;background:#197166;width:'+p*8000+'%"></i></span>'+fmt(p)+'</div>').join('')
      table('vortex',[['Energy',fmt(r.energy)],['Loop current',fmt(r.current)],['Mean side share',fmt(r.sideMean)],['Intensity pole coefficient',fmt(r.intensity)]])
    },40)
  }
  $('seed').onchange=()=>{
    const e=new GFD.Engine({seed:$('seed').value})
    table('grades',[64,16,4,1].map(n=>{
      const r=s.project(e,n);return [n,fmt(r.visible),fmt(r.projected)]
    }))
  }
  const names={identity:'Unchanged',complement:'Complement',swap:'Trigram swap',reversal:'Reversal',nuclear:'Nuclear trigrams',binary:'Binary successor',king:'King Wen successor'}
  table('ops',Object.keys(names).map(k=>{
    const r=s.gate(k);return [names[k],r.step,fmt(r.parent),scientific(r.overlap)]
  }))
  const traces=s.hidden(1)
  graph('phase',traces.map(r=>r.map(q=>q.power)),.15,.26,['Positive phase','Negative phase'])
  choose(10);$('seed').onchange();$('rho').oninput();$('g').oninput()
})()
