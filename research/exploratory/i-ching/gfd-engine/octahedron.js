(()=>{
  'use strict'
  const el=id=>document.getElementById(id),text=(id,s)=>{el(id).textContent=s}
  const names=['Earth','Mountain','Water','Wind','Thunder','Fire','Lake','Heaven']
  const atlas=Circulation.pascal(),paths=CoreLab.routes()
  const lines=bits=>'<svg viewBox="0 0 40 44" aria-hidden="true">'+[...bits].map((v,j)=>
    '<path stroke="#113c41" stroke-width="4" d="M1 '+(41-7*j-(j>=3?2:0))+(v==='1'?'h38':'h16m6 0h16')+'"/>').join('')+'</svg>'
  function show(index){
    const {path,edges,taps,far}=paths[index]
    el('right').setAttribute('aria-pressed',String(index===1))
    el('left').setAttribute('aria-pressed',String(!index))
    el('edges').innerHTML=edges.map((r,i)=>'<div class="edge">'+lines(r.bits)+
      '<div>'+names[path[i]]+' → '+names[path[i+1]]+'<br><code>'+r.bits+' · '+r.word+'</code></div><span>χ '+(r.sign>0?'+1':'−1')+'</span></div>').join('')
    text('dual','Dual one-line route from Heaven to Earth · '+[7,path[2],path[1],0].map(x=>x.toString(2).padStart(3,'0')).join(' → '))
    text('weights',taps.join('   ·   '))
    text('pole',far.every(v=>!v)?'p(−1 + i) = 0. The far pole cancels. This path gives the BBP numerator.':
      'p(−1 + i) = '+far[0]+' + '+far[1]+'i. The mirror path retains the pole and sums to 2.505236836…')
    const pos=[null,[215,55],[351,271],[351,127],[79,271],[79,127],[215,343]]
    let s='<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="3" markerHeight="3" orient="auto"><path fill="#b9582b" d="M0 0L10 5L0 10Z"/></marker></defs>'
    for(let a=1;a<7;a++)for(let b=a+1;b<7;b++)if(atlas[8*a+b].sign)
      s+='<path d="M'+pos[a]+'L'+pos[b]+'" stroke="#b2c9c4" stroke-width="2"/>'
    let labels=''
    path.slice(1).forEach((b,i)=>{
      const [x,y]=pos[path[i]],[u,v]=pos[b],d=Math.hypot(u-x,v-y),c=(u-x)/d,t=(v-y)/d
      s+='<path d="M'+(x+28*c)+' '+(y+28*t)+' L'+(u-31*c)+' '+(v-31*t)+'" stroke="#b9582b" stroke-width="5" marker-end="url(#arrow)"/>'
      const a=x+.45*(u-x),h=y+.45*(v-y)
      labels+='<circle cx="'+a+'" cy="'+h+'" r="14" fill="#fffefa" stroke="#b9582b"/><text y="'+(h+5)+'" x="'+a+'" fill="#9d4220">'+(4>>i)+'</text>'
    })
    for(let a=1;a<=6;a++){
      const [x,y]=pos[a]
      s+='<g transform="translate('+x+' '+y+')"><circle r="27" fill="'+(path.includes(a)?'#155952':'#536b71')+'"/><text fill="white" y="6">'+a+' '+'☷☶☵☴☳☲☱☰'.charAt(a)+'</text><text font-size="14" y="'+(y<200?-35:43)+'">'+names[a]+'</text></g>'
    }
    el('core').innerHTML=s+labels
    el('core').setAttribute('text-anchor','middle')
  }
  el('left').onclick=()=>show(0);el('right').onclick=()=>show(1);show(1)
  const fmt=x=>(Math.abs(x)<1e-8?0:x).toFixed(6)
  function run(){
    const data=CoreClock.events(+el('ratio').value,+el('contact').value,.08,9)
    const q=CoreClock.discount(data),taps=CoreLab.selected().taps
    const error=Math.max(...taps.map((v,i)=>Math.abs(data[i].signal*q**i-v)))
    text('timing',fmt(data[8].time/8)+' average  ·  q = '+fmt(q))
    text('residual','Largest first-turn difference from the exact 1456 weights is '+error.toExponential(2)+'. Return signal is '+fmt(data[8].signal)+'.')
    el('events').innerHTML=data.slice(0,8).map(({time,signal},i)=>'<tr><td>'+(i+1)+'</td><td>'+fmt(time)+'</td><td>'+fmt(signal)+'</td><td>'+fmt(signal*q**i)+'</td></tr>').join('')
  }
  el('measure').onclick=run
  el('ratio').onchange=el('contact').onchange=()=>text('timing','Settings changed. Press Measure to update the table.')
  run()
  function chain(){
    const samples=CoreClock.chain([...el('ports').value].map(Number),el('link').value)
    const peak=Math.max(...samples.map(v=>Math.hypot(v.x,v.y)))
    text('peak','Peak magnitude  '+(peak<1e-12?'below 10⁻¹²':peak.toFixed(8)))
    let s='<g font-size="13" fill="#486068">'
    for(const v of [-2,0,2]){
      const y=110-v*45
      s+='<text x="52" y="'+(y+5)+'" text-anchor="end">'+(v/1000)+'</text><path stroke="#c8d9d5" d="M58 '+y+'H427"/>'
    }
    for(let t=0;t<=8;t+=2)s+='<text x="'+(58+46*t)+'" y="224" text-anchor="middle">'+t+'</text>'
    for(const k of ['x','y']){
      const line=samples.map((v,i)=>(58+i*2.3)+','+(110-45000*v[k])).join(' ')
      s+='<polyline stroke-width="1.8" stroke="'+(k==='x'?'#14645e':'#9d4220')+'" fill="none" points="'+line+'"/>'
    }
    el('trace').innerHTML=s+'</g>'
  }
  el('link').onchange=el('ports').onchange=chain
  chain()
  function extract(){
    try{text('digits',CoreClock.hex(+el('skip').value,16))}
    catch(err){text('digits',err.message)}
  }
  el('extract').onsubmit=e=>{e.preventDefault();extract()};extract()
  const {steps,first}=CoreClock.walk()
  function visit(n){
    el('step').value=n
    const {a,b,digit,size}=steps[n-1],r=atlas[a*8+b]
    let grid='<b></b>',hits=0
    for(let i=0;i<8;i++)grid+='<b>'+i+'</b>'
    first.forEach((v,i)=>{
      if(!(i%8))grid+='<b>'+(i>>3)+'</b>'
      const hit=v>0&&v<=n,sign=hit&&atlas[i].sign
      if(sign)hits++
      grid+='<b class="'+(hit?'hit':'idle')+(sign?' signed':'')+(i===a*8+b?' now':'')+'">'+(hit?v:'·')+'</b>'
    })
    el('matrix').innerHTML=grid
    text('counts','Step '+n+' · '+a+' + '+digit+' → '+b+' (mod 8) · word '+r.word+' · '+size+'/64 pairs · '+hits+'/24 edges')
  }
  el('step').max=steps.length;el('step').oninput=()=>visit(+el('step').value)
  el('early').onclick=()=>visit(42);el('before').onclick=()=>visit(steps.length-1);el('last').onclick=()=>visit(steps.length)
  visit(steps.length)
})()
