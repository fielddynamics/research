;(()=>{
  'use strict'
  const $=id=>document.getElementById(id)
  const set=(id,v)=>$(id).textContent=v
  let result,timer
  function render(){
    const i=+$('slider').value,r=result.rows[i],path=result.paths[i]
    set('time','t = '+r.time.toFixed(2))
    set('state',r.edges?'Circuit found':'No circuit detected')
    set('length',r.edges?r.edges+' directed edges':'')
    set('path',path.length?[...path,path[0]].join(' → '):'No route to display')
    const pts=[[220,135],[220,37],[68,90],[372,90],[220,239]]
    const count=[0,0,r.a,r.b,r.c]
    let map='<defs><marker id="tip" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6Z" fill="#ffcf84"/></marker></defs>'
    pts.slice(1).forEach(([x,y],j)=>{
      const d=Math.hypot(x-220,y-135),a=Math.atan2(y-135,x-220)*180/Math.PI
      map+='<g transform="translate(220 135) rotate('+a+')"><path stroke="#52727a" stroke-width="2" d="M0 0H'+d+'"/>'
      if(j&&r.edges)map+='<path d="M38 -6H'+(d-40)+' M'+(d-40)+' 6H38" marker-end="url(#tip)" stroke="#ffcf84" stroke-width="2"/>'
      map+='</g>'
    })
    pts.forEach(([x,y],j)=>{
      const c=count[j]?'#76efcb':'#68858d'
      map+='<g transform="translate('+x+' '+y+')" text-anchor="middle"><circle r="34" fill="#123c48" stroke="'+c+'" stroke-width="'+(count[j]?3:1)+'"/>'
      map+=j<2?'<text y="4">'+(j?'Axial':'Center')+'</text>':'<text y="-6">Core '+j+'</text><text y="17" style="font-size:21px;fill:'+c+'">'+count[j]+'</text>'
      map+='</g>'
    })
    $('map').innerHTML=map
    $('cursor').setAttribute('x1',12+i*1.17)
    $('cursor').setAttribute('x2',12+i*1.17)
    set('readings','Minimum current '+r.min.toExponential(3)+' · Clocks '+r.sensitive.toFixed(5)+' / 1.00000')
  }
  function stop(){clearInterval(timer);timer=null;set('play','Play')}
  function seek(i){$('slider').value=i;render()}
  function compute(){
    stop()
    result=Triad35.scan({tile:+$('tile').value,g:+$('g').value,active:+$('active').value})
    const {hits,both,rows,peak}=result
    set('hits',hits+' / 400 circuit samples')
    set('both','Both orders · '+both)
    set('strip',rows.filter(r=>r.a&&r.b&&r.c).length+' samples with three active cores')
    const graph=(fn,color)=>'<polyline fill="none" stroke="'+color+'" stroke-width="2" points="'+rows.map((r,i)=>(12+i*1.17)+','+fn(r)).join(' ')+'"/>'
    const scale=52/(rows[peak].min||1)
    $('series').innerHTML='<text x="12" y="17">Circuit current</text><text x="12" y="102">Phase rates</text><path d="M12 78H480M12 114H480" stroke="#91b5ae"/>'+
      graph(r=>78-scale*r.min,'#b96316')+graph(r=>114+290*(1-r.sensitive),'#067c72')+
      '<path d="M12 114H480" stroke="#444" stroke-dasharray="4 4"/><line id="cursor" y1="22" y2="155" stroke="#2c4e56"/>'+
      [0,2,4,6,8].map(n=>'<text x="'+(12+58.5*n)+'" y="174" text-anchor="middle">'+n+'</text>').join('')
    seek(peak||295)
  }
  $('slider').oninput=render
  $('series').onclick=e=>{
    const m=$('series').getBoundingClientRect()
    seek(Math.round(((e.clientX-m.left)*492/m.width-12)/1.17))
  }
  $('peak').onclick=()=>{stop();seek(result.peak||295)}
  $('play').onclick=()=>{
    if(timer)return stop()
    set('play','Pause')
    timer=setInterval(()=>seek((+$('slider').value+1)%401),45)
  }
  $('csv').onclick=()=>{
    const a=document.createElement('a')
    a.href=URL.createObjectURL(new Blob([Time33.csv(result.rows)],{type:'text/csv'}))
    a.download='triad-'+['tile','g','active'].map(id=>$(id).value).join('-')+'.csv'
    a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)
  }
  function table(data,labels,k,d){
    return data.map((row,i)=>'<tr><th>'+labels[i]+'</th>'+row.map(x=>'<td>'+(x*k).toFixed(d)+'</td>').join('')+'</tr>').join('')
  }
  function matched(t,offset){
    let x=0,y=0
    for(const r of Bench35.modes.slice(offset,offset+2)){
      r.poles.forEach((v,i)=>{
        x+=r.swap*r.weights[i]*Math.cos(t*v)/2
        y-=r.swap*r.weights[i]*Math.sin(t*v)/2
      })
    }
    return x*x+y*y
  }
  $('spectrum').innerHTML=['#067c72','#ac5114'].map((color,j)=>
    '<polyline fill="none" stroke-width="2" stroke="'+color+'" points="'+Array.from({length:801},
      (_,i)=>(5+i*.8)+','+(105-100*matched(i/100,j*2))).join(' ')+'"/>').join('')+
      '<line id="at" stroke="#18333b" y1="2" y2="108"/>'
  $('poleTime').oninput=()=>{
    const t=+$('poleTime').value
    for(const k of ['x1','x2'])$('at').setAttribute(k,5+80*t)
    set('modeTime',t.toFixed(2))
    set('signed','Signed · '+matched(t,0).toFixed(6))
    set('partner','Symmetric · '+matched(t,2).toFixed(6))
  }
  $('poleTime').oninput()
  function matrix(){
    const mixed=+$('mix').value,p=Bench35.pair
    const a=Bench35.matrix.map((r,i)=>r.map((v,j)=>i===j?v:mixed*v))
    let cells='<text x="150" y="12" text-anchor="middle">A · input</text><text transform="translate(12 150) rotate(-90)" text-anchor="middle">B · output</text>'
    a.forEach((r,i)=>r.forEach((v,j)=>{
      const pair=p.includes(i)&&p.includes(j)
      cells+='<rect x="'+(26+12*j)+'" y="'+(22+12*i)+'" width="11" height="11" fill="'+(v>0?'#09776c':v<0?'#974425':'#fffdf7')+'" stroke="'+(pair?'#f4b72a':'none')+'" stroke-width="2"><title>A'+(j+1)+' to B'+(i+1)+' · '+v+'</title></rect>'
    }))
    $('matrix').innerHTML=cells
    set('rank',a.flat().filter(Boolean).length+' nonzero entries · rank '+(mixed?8:21))
    const [x,y]=p
    set('interfere','Signed hopping '+(a[x][x]-a[x][y])+' · symmetric hopping '+(a[x][x]+a[x][y])+'. '+
        (mixed?'Cross terms double one amplitude and cancel the other.':'This imposed filter removes 80 terms. It makes the two amplitudes equal.'))
  }
  $('mix').onchange=matrix
  matrix()
  function hybrid(){
    const t=+$('angle').value,g=+$('coupling').value
    const a=Math.cos(t)**2,b=Math.cos(t*g)**2
    set('angleValue',t.toFixed(5))
    set('couplingValue',g.toFixed(2))
    $('gates').innerHTML=table([[a,0],[b,g*Math.sin(2*g*t)]],['19 bulk','2 Pascal'],1,7)
    const zero=Math.min(a,b)<1e-28
    set('volume',zero?'0':(a**19*b**2).toExponential(6))
    const mean=(19*a+2*b)/21
    set('mean',mean.toFixed(7))
    set('isotropy',mean<1e-28?'Undefined':(a**(19/21)*b**(2/21)/mean).toFixed(7))
    set('ratio',zero?'Undefined at zero':'17 / 13')
  }
  $('copies').onchange=()=>{
    const u=Bench35.units
    const g=u.dimensionless*u.scale*u.correction**(+$('copies').value)
    set('prediction',(g*1e11).toFixed(8)+' × 10⁻¹¹ m³ kg⁻¹ s⁻² · '+((g/u.observed-1)*1e6).toFixed(2)+' ppm from CODATA')
  }
  $('copies').onchange()
  $('angle').oninput=$('coupling').oninput=hybrid
  $('match').onclick=()=>{
    $('angle').value=Math.acos(Math.sqrt(Bench35.alpha))
    $('coupling').value=1
    hybrid()
  }
  hybrid()
  $('size').onchange=()=>$('values').innerHTML=table(Bench35[$('size').value],['A001','A012','A013','A012 + A013','All three'],1e6,3)
  $('size').onchange()
  $('native').innerHTML=table(Bench35.native,['Full','Core only','Direct only'],1,6)
  for(const id of ['tile','g','active'])$(id).onchange=compute
  compute()
})()
