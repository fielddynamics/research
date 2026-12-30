;(()=>{
  'use strict'
  const c=Collective,data=CollectiveData,$=id=>document.getElementById(id)
  const fmt=v=>Math.abs(v)<1e-13?'0':Math.abs(v)<.001? v.toExponential(2):String(+v.toPrecision(5))
  const stats=rows=>rows.map(([k,v])=>'<div><small>'+k+'</small><div class="num">'+v+'</div></div>').join('')
  const table=rows=>rows.map(a=>'<tr>'+a.map(v=>'<td>'+(typeof v==='number'?fmt(v):v)+'</td>').join('')+'</tr>').join('')
  function plot(id,x,ys,label){
    const dark=id==='plot',W=520,H=dark?246:148
    const hi=1.09*Math.max(...ys.flat(),dark?.01:.002)
    const color=dark?'#c4ddda':'#466067'
    const X=i=>53+i*440/(x.length-1),Y=v=>H+10-H*v/hi
    let svg='<svg viewBox="0 0 '+W+' '+(H+68)+'" role="img" aria-label="'+label+'" font-size="13" font-family="monospace" fill="'+color+'">'
    for(let k=0;k<=4;k++){
      const i=Math.round((x.length-1)*k/4),v=k*hi/4
      svg+='<path stroke="'+color+'" opacity=".28" d="M53 '+Y(v)+'H493"/><text text-anchor="end" x="45" y="'+(Y(v)+4)+'">'+(+v.toPrecision(2))+'</text><text text-anchor="middle" x="'+X(i)+'" y="'+(H+32)+'">'+(+x[i].toPrecision(2))+'</text>'
    }
    ys.forEach((a,j)=>{
      const ink=dark?(j?'#ffb06c':'#76e2c1'):'#0b766c'
      svg+='<polyline stroke-width="3" stroke="'+ink+'" fill="none" '+(j?'stroke-dasharray="8 5"':'')+' points="'+a.map((y,i)=>X(i)+','+Y(y)).join(' ')+'"/>'
      a.forEach((v,i)=>{if(i%4===0)svg+='<circle cx="'+X(i)+'" cy="'+Y(v)+'" r="3.6" fill="'+ink+'"><title>'+fmt(x[i])+' → '+fmt(v)+'</title></circle>'})
    })
    $(id).innerHTML=svg+'<text x="270" y="'+(H+59)+'" text-anchor="middle">'+label+'</text></svg>'
  }
  let kind='pascal',rows,exportRows
  const cache=new Map()
  function update(){
    const Q=+$('Q').value,axis=$('axis').value.split(',').map(Number)
    $('q').textContent=Q
    for(const k of ['power','pascal'])$(k).setAttribute('aria-pressed',kind===k)
    const key=[Q,axis,kind].join()
    if(!cache.has(key)){
      const s=c.state(Q)
      const a=Array.from({length:25},(_,j)=>c.response(s,.005*100**(j/24),axis,kind))
      cache.set(key,{a,lim:c.limits(s,kind)})
    }
    const {a,lim}=cache.get(key)
    rows=a
    $('curve').textContent=kind==='pascal'?'Signed contact':'Power perturbation'
    $('sourceText').textContent=kind==='pascal'?
      'Insert opposite signed amplitudes on the 24 Yang Hui tiles in chamber B. Measure their common second-order force on the background.':
      'Perturb the energy in proportion to local power. The amplitude probe follows the normalized background on all 264 coordinates.'
    plot('plot',a.map(q=>q.k),[a.map(q=>q.scaledDensity),a.map(q=>q.scaledPhase)],'Wave number (log scale) · k² × response')
    $('readout').innerHTML=stats([['Source limit','0'],['Phase limit',fmt(lim.phaseResidue)],['Wave speed',fmt(lim.speed)]])
    $('interpret').textContent='The wave speed is '+fmt(lim.speed)+'. The unscaled static response of this source approaches '+fmt(lim.static)+'. It stays finite as the wavelength grows.'
    exportRows=['source,Q,axis,k,amplitude,phase,k2_amplitude,k2_phase,residual',...rows.map(q=>[kind,Q,axis.join('_'),q.k,q.density,q.phase,q.scaledDensity,q.scaledPhase,q.err].join(','))]
  }
  for(const k of ['power','pascal'])$(k).onclick=()=>{kind=k;update()}
  $('Q').oninput=()=>{$('q').textContent=$('Q').value}
  $('Q').onchange=$('axis').onchange=update
  $('csv').onclick=()=>{
    const a=document.createElement('a')
    a.href=URL.createObjectURL(new Blob([exportRows.join('\n')],{type:'text/csv'}))
    a.download='GFD-collective-'+kind+'.csv';a.click()
    setTimeout(()=>URL.revokeObjectURL(a.href),1000)
  }
  let mask=29
  const buttons=(id,num,fn)=>Array.from({length:num},(_,i)=>{
    const b=document.createElement('button');$(id).appendChild(b);fn(b,i);return b
  })
  const lines=buttons('lines',6,(b,j)=>{
    b.textContent=j+1;b.onclick=()=>select(mask^(32>>j))
  })
  const atlas=buttons('atlas',64,(b,i)=>{
    const word=[2,1,0].map(j=>2*((i>>(3+j))&1)+((i>>j)&1))
    b.textContent=word.join('')
    if(word.slice().sort().join('')==='123'){
      const q=c.mask(i,0)
      b.className='hit'+(q.leading<0?' negative':'')
    }
    b.title='Mask '+i+' · '+i.toString(2).padStart(6,'0')
    b.onclick=()=>select(i)
  })
  function select(i){
    mask=i
    const q=c.mask(i)
    atlas.forEach((b,j)=>b.setAttribute('aria-pressed',i===j))
    lines.forEach((b,j)=>b.setAttribute('aria-pressed',!!(i&(32>>j))))
    $('maskStats').innerHTML=stats([['Mask',i],['Order 2',q.leading],['At time 1',fmt(q.scalar)]])
  }
  function phase(){
    const x=+$('one').value*Math.PI/180,y=+$('four').value*Math.PI/180
    $('a').textContent=(x*180/Math.PI).toFixed(2)+'°'
    $('b').textContent=(y*180/Math.PI).toFixed(2)+'°'
    const r=c.channels([0,y,x,x+y],{steps:32})
    plot('local',r.data.map(q=>q.t),[r.data.map(q=>q.scalar<1e-13?0:q.scalar*1e6)],'Model time · scalar magnitude × 10⁶')
    $('phaseStats').innerHTML=stats([['Energy',fmt(r.energy)],['Order 10',fmt(r.leading.size)],['At time 1',fmt(r.data.at(-1).scalar)]])
    for(const id of ['equal','optimal','balanced'])$(id).setAttribute('aria-pressed',false)
  }
  const [p,,q]=c.optimum()
  for(const [id,x,y] of [['optimal',(q-p)*180/Math.PI,-180*(p+q)/Math.PI],['balanced',180,90],['equal',0,0]]){
    $(id).onclick=()=>{$('one').value=x;$('four').value=y;phase();$(id).setAttribute('aria-pressed',true)}
  }
  $('one').oninput=$('four').oninput=phase
  const w=data.wide
  w.rows.forEach((a,i)=>$('width').add(new Option(a.sigma||'0 · broad limit',i)))
  function bands(){
    const a=w.rows[+$('width').value]
    $('bands').innerHTML=table(w.bands.map((v,i)=>[v,w.curvature[i],w.shift[i],a.acceleration[i]]))
  }
  $('width').onchange=bands
  $('stable').innerHTML=table(data.stability.map(r=>[r.a,r.lab,r.curvature,r.growth]))
  $('units').innerHTML=table(data.units.rows.map(r=>[r.frame,r.t,r.k,r.shape.toExponential(3)]))
  update();select(mask);$('optimal').click();bands()
})()
