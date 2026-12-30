;(()=>{
  'use strict'
  const d=HoldData20,el=id=>document.getElementById(id),text=(id,x)=>{el(id).textContent=x}
  const stats=(id,rows)=>{el(id).innerHTML=rows.map(([k,v])=>'<div><small>'+k+'</small><div class="num">'+v+'</div></div>').join('')}
  const avg=x=>x.reduce((s,a)=>s+a,0)/x.length
  const bits=i=>i.toString(2).padStart(2,'0')
  const seq=['held','empty','free'],names=['Receiver','Exterior','Entire field']
  let timer=null,group,key,threshold
  const X=t=>69+74*t
  function chart(){
    const max=Math.max(threshold,...seq.flatMap(k=>group[k][key]))*1.1
    const Y=x=>228-x/max*202
    let h=''
    for(const i of [0,.5,1])h+='<text text-anchor="end" x="62" y="'+(Y(i*max)+5)+'">'+(i*max).toFixed(3)+'</text><path stroke="#32515a" d="M69 '+Y(i*max)+'h592"/>'
    for(let t=0;t<=8;t+=2)h+='<text x="'+X(t)+'" y="253" text-anchor="middle">'+t+'</text>'
    for(const j of [2,1,0]){
      const pts=group[seq[j]][key].map((v,i)=>X(group.held.t[i])+','+Y(v)).join(' ')
      h+='<polyline fill="none" stroke="'+['#76e2c1','#ffb06c','#edf3f5'][j]+'" stroke-dasharray="'+['none','8 5','2 5'][j]+'" stroke-width="3" points="'+pts+'"/>'
    }
    h+='<path stroke="#ff94af" stroke-width="2" d="M69 '+Y(threshold)+'h592"/>'
    el('chart').innerHTML=h+'<path id="cursor" stroke="#ecfcfc" opacity=".8" d="M0 14v214"/>'
  }
  function draw(){
    const i=+el('time').value,t=group.held.t[i],y=group.held[key]
    el('cursor').setAttribute('transform','translate('+X(t)+' 0)')
    text('now',t.toFixed(2))
    stats('read',seq.map((k,j)=>[names[j],group[k][key][i].toFixed(5)]))
    const fail=y.findIndex(v=>v<=threshold)
    text('answer',y[i]>threshold?'All messages readable':'Ambiguous read')
    const phrase=fail<0?'Passes every sampled time.':fail===0?'Starts below threshold.':'First missed sample at '+group.held.t[fail].toFixed(2)+'.'
    text('window',phrase+' With unknown sample time, the worst separation over this window is '+group.held[key+'Unknown'].toFixed(5)+'.')
  }
  function stop(){clearInterval(timer);timer=null;text('play','Play')}
  function update(){
    stop()
    group=d[el('mode').value+el('size').value];key=el('layer').value;threshold=+el('error').value/500
    text('eps',(50*threshold).toFixed(1)+'%')
    text('setup',el('mode').value==='single'?'One source three bonds away sends eight possible messages. The exterior can refill an emptied receiver.':'Two immediate neighbors each send one bit. The launch energies and distances differ from the single-source experiment.')
    chart();draw();longRead()
  }
  function longRead(){
    const q=d['pair'+el('size').value].long,i=+el('span').value
    text('age',q.t[i].toFixed(2))
    stats('long',[['Power left',(100*q.power[i]/q.power[0]).toFixed(1)+'%'],['Child gap',q.child[i].toFixed(4)],['Parent gap',q.parent[i].toFixed(4)]])
    text('memory','Across all sampled times the smallest reflection amplitude for unequal bits is '+Math.min(...q.mirror.map(x=>Math.min(x[1],x[2]))).toFixed(4)+'. Power is averaged over four messages. The gaps measure the weakest pair separation.')
  }
  function budget(){
    const i=+el('round').value,a=d.repeat.native[i],b=d.repeat.linear[i]
    text('cycle',i+' / 8')
    stats('budget',[['Power',avg(a.power).toFixed(4)],['Energy',avg(a.energy).toFixed(4)],['Child gap',a.child.toFixed(4)]])
    text('cost','Linear control power '+avg(b.power).toFixed(4)+'. The native run has lost '+(100*(1-avg(a.power)/avg(d.repeat.native[0].power))).toFixed(1)+'% of the starting power to clearing. Between interventions the field conserves total power.')
  }
  function parity(){
    const q=d.phases[+el('phase').value],match=q.values.filter((v,i)=>(v>.05)===(i===1||i===2)).length
    el('bits').innerHTML=q.values.map((v,i)=>'<div class="'+(v>.05?'on':'')+'"><strong>'+bits(i)+'</strong><b>'+v.toFixed(4)+'</b><small>'+(v>.05?'Different':'Equal')+'</small></div>').join('')
    text('mirror',match+' of 4 correct at capture with a fixed threshold of 0.05. Values are normalized reflection amplitudes. The threshold was chosen for the in-phase experiment.')
    text('survive','With synchronized senders, all four classifications remain correct through elapsed time 32 on both sampled lattices. The 83-cell minimum for unequal bits is '+Math.min(...d.pair4.long.mirror.map(x=>x[1])).toFixed(4)+'. A relative phase change can spoil the test even at capture.')
  }
  function clocks(){
    const rows=d.pulse4.rows.filter(q=>q.t===+el('delay').value)
    el('probes').innerHTML=rows.map(q=>'<tr class="'+([1,2].includes(q.word)?'active':'')+'"><td>'+bits(q.word)+'</td><td>'+d.pair4.capture.storedEnergy[q.word].toFixed(5)+'</td>'+q.ppm.map(v=>'<td>'+v.toFixed(2)+'</td>').join('')+'</tr>').join('')
  }
  d.phases.forEach((q,i)=>el('phase').add(new Option(q.angle+'°',i)))
  for(const id of ['mode','size','layer'])el(id).onchange=update
  el('error').oninput=update;el('phase').onchange=parity;el('span').oninput=longRead
  el('round').oninput=budget;el('delay').onchange=clocks
  el('time').oninput=()=>{stop();draw()}
  el('reset').onclick=()=>{stop();el('time').value=0;draw()}
  el('play').onclick=()=>{
    if(timer!==null)return stop()
    if(+el('time').value===160)el('time').value=0
    text('play','Pause')
    timer=setInterval(()=>{el('time').stepUp();draw();if(+el('time').value===160)stop()},60)
  }
  el('csv').onclick=()=>{
    const rows=[['launch','cells','layer','threshold','elapsed',...seq],...group.held.t.map((t,i)=>[el('mode').value,el('size').value==='4'?83:41,key,threshold,t,...seq.map(k=>group[k][key][i])])]
    const a=document.createElement('a')
    a.href=URL.createObjectURL(new Blob([rows.map(x=>x.join(',')).join('\n')],{type:'text/csv'}))
    a.download='GFD-retention.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)
  }
  update();budget();parity();clocks()
})()
