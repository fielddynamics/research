;(()=>{
  'use strict'
  const el=id=>document.getElementById(id),d=Clock18Data,p=Closure18
  const put=(id,value)=>{el(id).textContent=value}
  const pct=x=>(100*x).toFixed(2)+'%',exp=x=>x.toExponential(3)
  function stats(id,data){
    el(id).innerHTML=data.map(([key,val])=>'<div><small>'+key+'</small><div class="num">'+val+'</div></div>').join('')
  }
  function list(id,data){
    el(id).innerHTML=data.map(([key,val])=>'<div><dt>'+key+'</dt><dd>'+val+'</dd></div>').join('')
  }
  function toggle(id,second){el(id).setAttribute('aria-pressed',String(second))}
  let rows=[],scale=1,timer=null
  const X=t=>52+t*148,Y=a=>210-185*a
  function plot(){
    let html=''
    for(const a of [0,.5,1])html+='<path d="M52 '+Y(a)+'h592" stroke="#34565b"/><text x="44" y="'+(Y(a)+6)+'" text-anchor="end">'+a*100+'%</text>'
    for(let t=0;t<=4;t++)html+='<text x="'+X(t)+'" y="237" text-anchor="middle">'+t+'</text>'
    for(const key of ['ref','arr']){
      const pts=rows.map(q=>X(q.t)+','+Y(q[key])).join(' ')
      html+='<polyline points="'+pts+'" fill="none" stroke-width="3" '+(key==='ref'?'stroke="#ffb06c" stroke-dasharray="7 5"':'stroke="#76e2c1"')+'/>'
    }
    el('plot').innerHTML=html+'<g id="cursor"><path d="M0 14v199" stroke="#fff" opacity=".65"/><circle id="ref" r="6" fill="#ffb06c" stroke="#102f38"/><circle id="arr" r="6" fill="#76e2c1" stroke="#102f38"/></g>'
  }
  function draw(){
    const q=rows[+el('step').value]
    el('cursor').setAttribute('transform','translate('+X(q.t)+' 0)')
    for(const k of ['ref','arr'])el(k).setAttribute('cy',Y(q[k]))
    put('time',q.t.toFixed(3))
    stats('read',[['In A',pct(q.arr)],['In B',pct(q.stay)],['Reference',pct(q.ref)]])
  }
  function stop(){
    clearInterval(timer);timer=null;put('play','Play')
  }
  function run(s){
    stop();scale=s
    toggle('native',s===1);toggle('half',s===.5)
    const R=+el('radius').value,peak=p.peak(R),full=R<p.critical(),ratio=peak.peak*4/Math.PI
    rows=p.trace(R,s);plot();draw()
    put('event',full?'Complete handoff':'Partial transfer')
    el('event').className=full?'':'partial'
    list('metrics',[['First A peak',(peak.peak/s).toFixed(5)],['Share at peak',pct(peak.share)],['First reference peak',(Math.PI/4/s).toFixed(5)],['Handoff / reference',full?ratio.toFixed(3)+' ×':'No handoff']])
    put('explain',(s===.5?'Imposed control. Both times double. ':'Native equations. ')+(full?'At R = '+p.critical().toFixed(8)+' the isolated pattern approaches equal powers asymptotically.':'The signed pattern turns back before equal power. The reference keeps ticking.')+(peak.peak/s>4?' The peak lies beyond the plot.':''))
    el('ports').innerHTML=d.open.rows.filter(q=>d.dualclock.some(z=>z.R===q.R)).map(q=>'<tr class="'+(R===q.R?'active':'')+'"><td>'+q.R.toFixed(5)+'</td><td>'+q.peak.toFixed(5)+'</td><td>'+pct(q.share)+'</td><td>'+pct(q.escaped)+'</td></tr>').join('')
  }
  for(const q of d.dualclock)el('radius').add(new Option(q.R.toFixed(5),String(q.R)))
  el('radius').value='0.92566'
  el('radius').onchange=()=>run(scale)
  el('half').onclick=()=>run(.5)
  el('native').onclick=()=>run(1)
  el('step').oninput=()=>{stop();draw()}
  el('play').onclick=()=>{
    if(timer!==null)return stop()
    if(+el('step').value===160)el('step').value=0
    put('play','Pause')
    timer=setInterval(()=>{
      el('step').stepUp();draw()
      if(+el('step').value===160)stop()
    },50)
  }
  el('reset').onclick=()=>{stop();el('step').value=0;draw()}
  el('csv').onclick=()=>{
    const a=document.createElement('a')
    const data=['R,speed,t,A,B,reference',...rows.map(q=>[el('radius').value,scale,q.t,q.arr,q.stay,q.ref].join(','))].join('\n')
    a.href=URL.createObjectURL(new Blob([data],{type:'text/csv'}))
    a.download='GFD-clocks.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2000)
  }
  function mark(){
    const j=+el('mark').value,q=d.work.rows[j]
    put('markValue',15*j+'°')
    stats('work',[['Peak time',q.tick.toFixed(5)],['In A',pct(q.share)],['Read power',pct(q.core)]])
    put('dimension',j?'The three read blocks have ranks 2, 3, 3. The density matrices of those ranks have '+q.dimension+' real parameters, compared with '+q.linearDimension+' in the linear test. Other nonzero marks give the same ranks at different peak times.':'The central read stays empty even though the signed pattern transfers completely.')
  }
  const cut=d.throat.rows[0],native=d.throat.rows.at(-1)
  put('origin','Disconnecting the Field Origin leaves the unmarked signed peak at '+cut.signed.toFixed(6)+'. Cutting the direct chamber links prevents this transfer. For an unsigned launch the Origin matters. With it connected, '+pct(native.evenShare)+' arrives at the first peak, compared with '+pct(cut.evenShare)+' without it.')
  function local(){
    const j=+el('phase').value,q=d.lapse.phases[j]
    put('phaseValue',15*j+'°')
    list('local',[['Near deficit',((1-q.near)*1e6).toFixed(3)+' ppm'],['Far deficit',((1-q.far)*1e6).toFixed(3)+' ppm']])
  }
  Orientation18.forEach((q,j)=>el('pair').add(new Option(j?'('+q.pair+')':'Unmarked',j)))
  function pair(){
    const q=Orientation18[+el('pair').value]
    stats('pairData',[['Vacuum peak',q.vac.toFixed(6)],['Near peak',q.time.toFixed(6)],['Power',pct(q.power)]])
    put('pairNote','The peak clock runs '+Math.abs(q.ppm).toFixed(2)+' parts per million '+(q.ppm<0?'faster':'slower')+' than its vacuum baseline. Among 12 single reversals, 3 speed up and 9 slow down. These are partial peaks.')
  }
  el('pair').onchange=pair
  el('pair').value='1'
  pair()
  function motion(rot){
    toggle('real',!rot);toggle('quarter',rot)
    const m=d.motion,r=m.rows[0]
    list('motion',[['Prediction g / c²',exp(rot?m.slope90:m.slope)],['Centroid A excess',exp(rot?r.quarterA:r.accA)],['Centroid B excess',exp(rot?r.quarterB:r.accB)]])
  }
  d.gravity.rows.forEach((q,i)=>el('wave').add(new Option(q.k,i)))
  function wave(){
    const q=d.gravity.rows[+el('wave').value]
    stats('response',[['C₊',q.plus.toFixed(6)],['C₋',q.minus.toFixed(6)],['Ratio slope',(q.plus-q.minus).toFixed(6)]])
    put('pole','At this k the two values of k²C are '+exp(q.polePlus)+' and '+exp(q.poleMinus)+'. They shrink toward zero at smaller k. A separate phase control retains a signal of '+q.phase.toFixed(4)+' after multiplying by k². The ratio slope measures the change in the log of the two rates’ ratio per unit drive.')
  }
  el('mark').oninput=mark;el('phase').oninput=local
  el('real').onclick=()=>motion(false);el('quarter').onclick=()=>motion(true)
  el('wave').onchange=wave
  run(1);mark();local();motion(false);wave()
})()
