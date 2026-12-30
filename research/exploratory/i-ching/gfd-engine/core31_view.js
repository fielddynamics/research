;(()=>{
'use strict'
const $=id=>document.getElementById(id),fmt=v=>Math.abs(v)<1e-10?'≈ 0':v.toPrecision(5)
const sim=Observe31
let e,rows,running=true,yaw=.62,pitch=.50,drag=null
function canvas(id){
  const c=$(id),w=c.clientWidth,h=c.clientHeight,k=devicePixelRatio||1
  c.width=w*k;c.height=h*k
  const ctx=c.getContext('2d')
  ctx.scale(k,k);return {ctx,w,h}
}
function diagram(){
  const {ctx:g,w,h}=canvas('core'),r=rows.at(-1)
  const scale=Math.min(w,h)*.28
  function point([x,y,z]){
    const d=x*Math.sin(yaw)+y*Math.cos(yaw)
    return [w/2+scale*(x*Math.cos(yaw)-y*Math.sin(yaw)),h/2+scale*(d*Math.sin(pitch)-z*Math.cos(pitch)),d*Math.cos(pitch)+z*Math.sin(pitch)]
  }
  function line(a,b,color,width){
    g.beginPath();g.moveTo(...a.slice(0,2));g.lineTo(...b.slice(0,2))
    g.strokeStyle=color;g.lineWidth=width;g.stroke()
  }
  const cube=GFD.tips.map(point)
  for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)if(GFD.dot(GFD.tips[i],GFD.tips[j])===1)
    line(cube[i],cube[j],'#29495a',1.1)
  const pts=GFD.core.map(point)
  const values=sim.bonds.map(([i,j])=>r['J'+i+j]),top=Math.max(1e-8,...values.map(Math.abs))
  const axial=e.stride===134
  const sizes=pts.map((_,i)=>{
    const a=axial?Math.hypot(e.x[128+i],e.y[128+i]):0
    return 5+Math.min(13,24*a)
  })
  for(const [k,[i,j]] of sim.bonds.entries()){
    const v=values[k],a=pts[v<0?j:i],b=pts[v<0?i:j],u=Math.abs(v)/top
    const color=Math.abs(v)<1e-10?'#527485':'rgba(104,232,214,'+(.35+.65*u)+')'
    line(a,b,color,1+3*u)
    if(Math.abs(v)<1e-10)continue
    const angle=Math.atan2(b[1]-a[1],b[0]-a[0])
    g.save();g.translate(.38*a[0]+.62*b[0],.38*a[1]+.62*b[1]);g.rotate(angle)
    g.fillStyle='#ffcf7a';g.beginPath();g.moveTo(6,0);g.lineTo(-5,-4);g.lineTo(-5,4);g.fill();g.restore()
  }
  for(const i of pts.map((_,i)=>i).sort((a,b)=>pts[a][2]-pts[b][2])){
    const [x,y]=pts[i]
    g.beginPath();g.arc(x,y,sizes[i],0,2*Math.PI)
    g.fillStyle=axial?'#75e1ce':'#355363';g.fill()
    g.strokeStyle='#0a2837';g.lineWidth=2;g.stroke()
    g.fillStyle='#f8fcfe';g.textAlign='center';g.font='bold 13px system-ui'
    g.fillText((i<3?'+':'−')+'XYZ'[i%3],x,y+(y<h/2?-sizes[i]-5:sizes[i]+15))
  }
  $('legend').textContent=axial?'Size shows amplitude. Arrows show signed current, scaled to the strongest bond in this frame.':'Wireframe only. The reference system has four Origin amplitudes and no axial bonds.'
}
function draw(){
  const r=rows.at(-1),axial=e.stride===134,links=['oct','corner'].includes(e.model)
  $('time').textContent='t = '+r.t.toFixed(2)
  $('play').textContent=running?'Pause':'Run'
  $('status').textContent=running?'Running':'Paused'
  diagram()
  const {ctx,w,h}=canvas('plot'),a=rows.slice(-401),top=Math.max(.001,...a.map(q=>Math.max(q.cycle,q.dark)))*1.15
  ctx.font='12px system-ui';ctx.fillStyle='#b9d5d4';ctx.strokeStyle='#385565'
  for(const f of [0,.5,1]){
    const y=14+(1-f)*(h-25)
    ctx.fillText((top*f).toFixed(4),0,y+4)
    ctx.beginPath();ctx.moveTo(51,y);ctx.lineTo(w,y);ctx.stroke()
  }
  for(const [color,key] of [['#ffd076','dark'],['#70ebd9','cycle']]){
    ctx.beginPath();ctx.lineWidth=2;ctx.strokeStyle=color
    a.forEach((q,i)=>ctx.lineTo(51+(w-52)*i/400,14+(1-q[key]/top)*(h-25)))
    ctx.stroke()
  }
  const values=[
    ['Core cycle norm',links?fmt(r.cycle):'no bonds'],['Core gradient norm',links?fmt(r.gradient):'no bonds'],
    ['Core power',fmt(r.corePower)],['Extra mode power',axial?fmt(r.dark):'—'],
    ['Origin polarization',fmt(r.originSpin)],['Surface winding + / −',r.positive+' / '+r.negative],
    ['TIME A → core',fmt(r.timeAtoOrigin)],['Core → TIME B',fmt(r.originToTimeB)],
    ['Shape speed',fmt(r.shapeSpeed)],['Cell 2 power',e.config.count===2?fmt(r.outside):'—'],
    ['Cell 2 cycle norm',links&&e.config.count===2?fmt(r.receiverCycle):'—']]
  $('values').innerHTML=values.map(([k,v])=>'<div class="row"><span>'+k+'</span><b>'+v+'</b></div>').join('')
  $('quality').textContent='Power drift '+Math.abs(r.power-e.reference.norm).toExponential(1)+' · Energy drift '+Math.abs(r.energy-e.reference.energy).toExponential(1)
  $('read').textContent='Read strength '+fmt(r.drive)+' · Pascal shell power '+fmt(r.shell)
}
function begin(next,text){
  e=next;rows=[sim.read(e)]
  $('mistake').textContent='';$('description').textContent=text
  draw()
}
function start(){
  const seed=$('seed').value,branch=seed.startsWith('branch')
  if(branch){
    if(!['oct','corner'].includes($('model').value))$('model').value='oct'
    $('count').value='2';$('g').value='1'
  }
  const model=$('model').value
  let field=Core31.launch(branch?'off':seed,+$('count').value,+$('g').value,model)
  if(branch){
    field=Core31.restore({...field.snapshot(),...Stationary31[model][Number(seed.at(-1))]})
  }
  const details={native:'The reference retains the original scalar and three-vector.',lift:'This is an equivalent change of coordinates with zero internal hopping.',oct:'The core uses the twelve bonds of the GFD return model. The two extra modes receive no direct input.',corner:'The added corner coupling is a hypothesis. It sends local tile contrasts into the two extra modes.'}
  begin(field,details[model]+' '+(branch?'This prepared stationary pair fixes contact at one and power at one. Change the launch to unlock the other settings.':seed==='swap'?'B012 and B013 exchange signs. Compare with Signed shell at the same settings.':'The chart and measurements follow the same state at every step. Changes to controls restart the launch.'))
}
function advance(n){
  try{
    for(let i=0;i<n;i++){e.step(.01);rows.push(sim.read(e))}
    if(rows.length>10001)rows.splice(0,rows.length-10001)
  }catch(err){running=false;$('mistake').textContent=err.message}
  draw()
}
function save(name,body){
  const url=URL.createObjectURL(new Blob([body],{type:'application/octet-stream'}))
  const a=document.createElement('a');a.href=url;a.download=name;a.click()
  setTimeout(()=>URL.revokeObjectURL(url),1000)
}
$('play').onclick=()=>{running=!running;draw()}
$('step').onclick=()=>{running=false;advance(1)}
$('reset').onclick=()=>{running=false;start()}
$('one').onclick=()=>{running=false;start();advance(100)}
$('stationary').onclick=()=>{$('seed').value='branch0';running=true;start()}
$('pair').onclick=()=>{
  $('seed').value='swap';$('model').value='corner';$('count').value='2';$('g').value='1'
  running=false;start();advance(100)
}
$('state').onclick=()=>save('core31.json',JSON.stringify({...e.snapshot(),launch:$('seed').value}))
$('save').onclick=()=>save('core31.csv',[Object.keys(rows[0]).join(','),...rows.map(r=>Object.values(r).join(','))].join('\n')+'\n')
$('load').onchange=async event=>{
  running=false
  try{
    const f=event.target.files[0]
    if(!f||f.size>1000000)throw Error('Choose a saved monitor state.')
    const s=JSON.parse(await f.text()),candidate=Core31.restore(s)
    if(![132,134].includes(candidate.stride)||candidate.config.omega||![1,2].includes(candidate.config.count)||![0,1].includes(candidate.config.g))throw Error('Use a state from this monitor.')
    $('model').value=candidate.model||'native'
    $('count').value=candidate.config.count;$('g').value=candidate.config.g
    $('seed').value=s.launch||'off'
    if(!$('seed').value)$('seed').value='off'
    begin(candidate,'Resumed snapshot. Run continues the imported field. Reset starts the selected launch from time zero.')
  }catch(err){$('mistake').textContent=err.message;draw()}
  event.target.value=''
}
for(const key of ['seed','count','model','g'])$(key).onchange=()=>{running=true;start()}
const c=$('core')
c.onpointerdown=ev=>{drag=[ev.clientX,ev.clientY];c.setPointerCapture(ev.pointerId)}
c.onpointermove=ev=>{
  if(!drag)return
  yaw+=(ev.clientX-drag[0])*.009;pitch=Math.max(-1.2,Math.min(1.2,pitch+(ev.clientY-drag[1])*.009))
  drag=[ev.clientX,ev.clientY];diagram()
}
c.onlostpointercapture=()=>{drag=null}
function calc(){
  const h=+$('H').value,F=$('frame').checked?Math.sqrt(4/Math.PI):1
  const D=(1.602176634e-19)**2/(4*Math.PI*8.8541878188e-12*299792458**2)
  const a=299792458*h*1000/(149597870700*648000/Math.PI*1e6)*F/(2*Math.PI)
  const m=D/Math.cbrt(16*6.67430e-11*D/a)
  $('Hval').textContent=h.toFixed(1)+' km/s/Mpc'
  $('mass').textContent=(m*1e31).toFixed(6)+' × 10⁻³¹ kg'
  $('difference').textContent=(100*(m/9.1093837139e-31-1)).toFixed(4)+'% relative to CODATA'
}
$('H').oninput=calc;$('frame').onchange=calc
calc();start()
window.addEventListener('resize',draw)
setInterval(()=>{if(running&&!document.hidden)advance(2)},50)
})()
