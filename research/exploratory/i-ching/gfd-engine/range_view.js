;(()=>{
'use strict'
const $=id=>document.getElementById(id),fmt=x=>x===0?'0':Math.abs(x)<.001?x.toExponential(2):String(+x.toPrecision(4))
const metrics=rows=>rows.map(([k,v])=>'<div><small>'+k+'</small><div class="num">'+v+'</div></div>').join('')
const solver=[...document.querySelectorAll('script[data-solver]')].map(s=>s.textContent).join('\n;\n')
function job(fn,params){
  if(!solver||!window.Worker)return Promise.resolve().then(()=>fn(params))
  return new Promise((resolve,reject)=>{
    const code=solver+'\n;onmessage=e=>postMessage(('+fn+')(e.data))'
    const url=URL.createObjectURL(new Blob([code],{type:'text/javascript'}))
    let w
    function end(){if(w)w.terminate();URL.revokeObjectURL(url)}
    try{
      w=new Worker(url)
      w.onmessage=e=>{end();resolve(e.data)}
      w.onerror=e=>{end();reject(new Error(e.message))}
      w.postMessage(params)
    }catch(e){end();reject(e)}
  })
}
function plot(id,x,a,b,label,log=false){
  const list=a.concat(b)
  let lo=Math.min(...list,0),hi=Math.max(...list,0)
  if(log){lo=Math.max(-40,Math.floor(lo));hi=Math.ceil(Math.max(...list))}
  if(lo===hi)hi++
  const X=v=>65+397*(v-x[0])/(x.at(-1)-x[0]),Y=v=>186-160*(Math.max(lo,v)-lo)/(hi-lo)
  let svg='<svg viewBox="0 0 486 240" role="img" aria-label="'+label+'" font-family="monospace" font-size="13" fill="#476567">'
  for(let k=0;k<5;k++){
    const y=hi-(hi-lo)*k/4,v=x[0]+(x.at(-1)-x[0])*k/4
    svg+='<path stroke="#d4ded7" d="M65 '+Y(y)+'h397"/><text text-anchor="end" x="58" y="'+(Y(y)+4)+'">'+(log?'10^'+(+y.toFixed(2)):+y.toPrecision(2))+'</text><text text-anchor="middle" x="'+X(v)+'" y="206">'+(+v.toFixed(2))+'</text>'
  }
  if(lo<0&&hi>0)svg+='<path stroke="#77948a" d="M65 '+Y(0)+'h397"/>'
  for(const data of [a,b]){
    const color=data===a?'#108272':'#cb5a34'
    svg+='<polyline fill="none" stroke="'+color+'" stroke-width="2.8" '+(data===b?'stroke-dasharray="7 5"':'')+' points="'+x.map((v,i)=>X(v)+','+Y(data[i])).join(' ')+'"/>'
    if(log)svg+=x.map((v,i)=>'<circle fill="'+color+'" cx="'+X(v)+'" cy="'+Y(data[i])+'" r="3.5"/>').join('')
  }
  $(id).innerHTML=svg+'<text text-anchor="middle" x="260" y="235">'+label+'</text></svg>'
}
let graph,series,frame,angle=.37,spin=false,scalar=false,timer
const map=$('map'),ctx=map.getContext('2d')
function draw(){
  if(!frame)return
  const w=map.clientWidth,h=map.clientHeight,dpr=Math.min(2,devicePixelRatio)
  map.width=w*dpr;map.height=h*dpr;ctx.scale(dpr,dpr)
  const scale=Math.min(w,h)*.455/graph.radius
  const pts=graph.sites.map(([x,y,z],i)=>{
    const a=x*Math.cos(angle)-y*Math.sin(angle),b=x*Math.sin(angle)+y*Math.cos(angle)
    return {x:w/2+a*scale,y:h/2+(.48*b-.877*z)*scale,z:.877*b+.48*z,i}
  })
  ctx.strokeStyle='#69949682';ctx.lineWidth=1
  ctx.beginPath()
  for(const [a,b] of graph.bonds){ctx.moveTo(pts[a].x,pts[a].y);ctx.lineTo(pts[b].x,pts[b].y)}
  ctx.stroke()
  const peak=Math.max(...frame.sites.map(q=>Math.hypot(q[1],q[2])))
  for(const {x,y,i} of pts.sort((a,b)=>a.z-b.z)){
    const [rate,r,j]=frame.sites[i]
    const f=Math.max(0,1+Math.log10(Math.max(1e-100,rate))/12)
    const k=graph.rad2[i]===35,lit=scalar?k&&peak>1e-16:true
    const size=scalar?(lit?6:2.7):3+f*4
    const c=scalar?(lit?(Math.abs(r)>Math.abs(j)?r:j)>0?'#ffb078':'#7cf5ca':'#52737c'):
      f>.7?'#ffc06c':f>.42?'#76e5ca':f>.2?'#5ea7b4':'#436374'
    ctx.fillStyle=c;ctx.strokeStyle='#133942'
    ctx.beginPath();ctx.arc(x,y,size,0,Math.PI*2);ctx.fill();ctx.stroke()
    if(!i){ctx.strokeStyle='#fff';ctx.beginPath();ctx.arc(x,y,size+3,0,Math.PI*2);ctx.stroke()}
  }
}
let start
map.onpointerdown=e=>{start=e.clientX;map.setPointerCapture(e.pointerId)}
map.onpointermove=e=>{if(start!==undefined){angle+=(e.clientX-start)*.012;start=e.clientX;draw()}}
map.onpointerup=map.onpointercancel=()=>{start=undefined}
window.addEventListener('resize',draw)
function rotate(){if(spin){angle+=.008;draw();requestAnimationFrame(rotate)}}
$('spin').onclick=()=>{spin=!spin;$('spin').textContent=spin?'Pause':'Rotate';if(spin)rotate()}
$('mode').onclick=()=>{scalar=!scalar;$('mode').textContent=scalar?'Show rates':'Show scalar';$('legend').hidden=scalar;paint()}
function paint(){
  if(!series)return
  frame=series[+$('time').value]
  $('now').textContent=frame.t.toFixed(2)
  const a=frame.shells.slice(1),base=a[0].mean*a[0].r
  const log=v=>Math.log10(Math.max(v,1e-40))
  plot('profile',a.map(q=>q.r),a.map(q=>log(q.mean)),a.map(q=>log(base/q.r)),'Distance from source',true)
  $('shell').innerHTML=metrics(frame.shells.slice(0,3).map((q,i)=>[['Centre','First shell','Second'][i],fmt(q.mean)]))
  $('values').innerHTML=a.map(q=>'<tr>'+[fmt(q.r),q.n,fmt(q.mean),fmt(base/q.r)].map(v=>'<td>'+v+'</td>').join('')+'</tr>').join('')
  const o=frame.sites.filter((q,i)=>graph.rad2[i]===35)
  const peak=Math.max(0,...o.map(q=>Math.hypot(q[1],q[2])))
  $('scalar').innerHTML=o.length?'<b>Five bonds away</b> · '+(peak>1e-16?'At radius √35 the 24 scalar signals peak at '+fmt(peak)+' and cancel in the mean.':'The scalar signal is below the display threshold.')+(scalar?' Opposite phases on these sites appear in mint and orange.':''):'Only the inner four layers or fewer are present. Select at least 147 cells to see the scalar orbit.'
  draw()
}
$('time').oninput=paint
function halt(){clearInterval(timer);timer=null;$('play').textContent='Play'}
$('play').onclick=()=>{
  if(timer)return halt()
  $('play').textContent='Pause'
  timer=setInterval(()=>{$('time').value=+$('time').value%40+1;paint()},125)
}
const cache=new Map()
async function run(){
  halt()
  const depth=+$('depth').value
  const controls=['time','depth','save','play','mode']
  controls.forEach(id=>$(id).disabled=true)
  $('state').textContent='Integrating the field…'
  try{
    if(!cache.has(depth))cache.set(depth,await job(d=>RangeStudy.scan({depth:d,steps:40}),depth))
    series=cache.get(depth);graph=RangeStudy.ball(depth)
    graph.rad2=graph.sites.map(a=>GFD.dot(a,a))
    graph.radius=Math.sqrt(Math.max(...graph.rad2))
    $('count').textContent=graph.sites.length+' cells · '+(graph.sites.length*132).toLocaleString('en-US')+' amplitudes'
    paint();$('state').textContent='Run complete'
  }catch(e){$('state').textContent=e.message;throw e}
  finally{controls.forEach(id=>$(id).disabled=false)}
}
$('depth').onchange=run
$('save').onclick=()=>{
  const a=['time,x,y,z,graph_depth,phase_mean,scalar_real,scalar_imag']
  for(const q of series)q.sites.forEach((v,i)=>a.push([q.t,...graph.sites[i],graph.layer[i],...v].join(',')))
  const link=document.createElement('a')
  link.href=URL.createObjectURL(new Blob([a.join('\n')],{type:'text/csv'}))
  link.download='GFD-'+graph.sites.length+'-cells.csv';link.click()
  setTimeout(()=>URL.revokeObjectURL(link.href),1000)
}
async function motion(){
  const tiles=$('compare').value==='tiles',direction=+$('direction').value
  $('compare').disabled=$('direction').disabled=true
  $('motionText').textContent='Calculating differential motion…'
  const [a,b]=await job(({tiles,direction})=>[0,1].map(i=>Packet.run({
    link:tiles?(i?[103,54]:[100,6]):null,phase:tiles?0:i*Math.PI/2,eps:tiles?1e-6:1e-5,direction,steps:40
  })),{tiles,direction})
  $('motionKey').innerHTML=tiles?'<span>Tiles 100 ↔ 6</span><span>Tiles 103 ↔ 54</span>':'<span>Phase 0°</span><span>Phase 90°</span>'
  $('explain').textContent=(tiles?'The links have the same initial speed, energy, position and phase. Only their internal tiles differ.':'The two probes start with the same density and velocity. Only their phase differs.')+' Each curve subtracts its own vacuum acceleration. Positive points outward.'
  plot('motion',a.map(q=>q.t),a.map(q=>q.acceleration),b.map(q=>q.acceleration),'Model time · excess acceleration')
  const x=a[20].acceleration,y=b[20].acceleration
  $('motionStats').innerHTML=metrics([['Time','0.50'],[tiles?'100 ↔ 6':'Phase 0°',fmt(x)],[tiles?'103 ↔ 54':'Phase 90°',fmt(y)]])
  $('motionText').textContent='At half a time unit the responses point '+(x*y<0?'in opposite directions.':'in the same direction with different magnitudes.')+' A derivative of the centroid measures both motion and reshaping.'
  $('compare').disabled=$('direction').disabled=false
}
$('compare').onchange=$('direction').onchange=motion
const c=RangeStudy.cost()
plot('budget',c.map(q=>q.depth),c.map(q=>q.cost*.04),c.map(()=>RangeStudy.bound()),'Graph depth · sum of squared rates')
motion();run()
})()
