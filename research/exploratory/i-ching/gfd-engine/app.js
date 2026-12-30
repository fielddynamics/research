'use strict'
const $=id=>document.getElementById(id)
const icons={
  flask:'M9 3H15 M10 3V10L4 20Q4 21 6 21H18Q20 21 20 20L14 10V3 M8 14H16',
  check:'M3 5H20V20H3Z M7 12L10 15L17 8',
  book:'M12 6Q7 3 2 5V20Q7 18 12 21Q17 18 22 20V5Q17 3 12 6V21',
  save:'M4 3H16L21 8V21H3V3Z M7 3V10H16V3 M7 21V14H17V21',
  fit:'M3 9V3H9 M15 3H21V9 M21 15V21H15 M9 21H3V15',
  plus:'M5 12H19 M12 5V19',minus:'M5 12H19',
  rotate:'M7 6A10 6 0 1 0 17 6 M12 3L8 6L12 9 M8 6H14',
  play:'M6 3L21 12L6 21Z',pause:'M6 4H10V20H6Z M14 4H18V20H14Z',
  step:'M4 4L15 12L4 20Z M18 4V20',reset:'M3 11A9 9 0 1 1 5 18 M3 4V11H10',
  sliders:'M3 6H8 M12 6H21 M3 18H13 M17 18H21 M10 4A2 2 0 1 0 10 8A2 2 0 1 0 10 4 M15 16A2 2 0 1 0 15 20A2 2 0 1 0 15 16',
  target:'M12 4A8 8 0 1 0 12 20A8 8 0 1 0 12 4 M12 1V7 M12 17V23 M1 12H7 M17 12H23',
  x:'M5 5L19 19 M5 19L19 5'
}
function icon(key){return '<svg viewBox="0 0 24 24" fill="'+(['play','pause'].includes(key)?'currentColor':'none')+'" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.7"><path d="'+icons[key]+'"/></svg>'}
document.querySelectorAll('[data-icon]').forEach(i=>{
  i.innerHTML=icon(i.dataset.icon)
  const el=i.closest('button')
  if(el.title)el.setAttribute('aria-label',el.title)
})
const seeds={
  axis:['Folded cube · axis','A marked pair of opposite trigram vertices. The four hidden coordinates reach equal power at π/4 in the isolated linear cell.'],
  helix:['Folded cube · circulation','Two hidden contrasts in quadrature. The TIME loop reads √3/8 in an isolated linear cell. Try a resolved neighbor.'],
  bbp:['BBP · three modes','Prepared energy gaps 1 and 4. See Experiments → Octahedral core for the sampled current and chamber powers.'],
  whirl:['TIME vortex +','A stationary one-turn mode on the 12-edge TetB TIME loop of the isolated linear cell.'],
  reverseWhirl:['TIME vortex −','The conjugate mode reverses all currents with unchanged tile powers.'],
  tile102:['Real tile · 102','A unit real pulse on TetB 310, I Ching word 102. Inspect the TIME loop at time 7.6.'],
  tile230:['Real tile · 230','A unit real pulse on TetB 123, I Ching word 230. Compare transient winding with a stationary vortex.'],
  hidden:['Hidden current','Two energy-5 modes in quadrature. In one linear cell the TetB TIME current stays at +0.1. Attach a second cell to test transmission.'],
  bridge:['Port contrast','Equal and opposite pulses in two children of cell 0’s outgoing base. Compare the two interface laws to see which transfers this detail.'],
  pulse:['TetB contrast','Opposite lateral loads on TetB. Track how power moves through the shared edges.'],
  vortex:['Vortex wave','Three lateral tiles per tip start 120° apart in phase on TetB.'],
  transfer:['Signed transfer','Alternating TetB amplitudes. In an isolated linear cell, TetA receives all power at π/4.'],
  opposite:['Opposite chambers','Half-capacity signed orbit in opposite phase. Add a small TIME phase to perturb it.'],
  origin:['Origin pulse','Unit amplitude at the scalar Field Origin of cell 0.'],
  beam:['Directional origin','Hadamard row 0 at the source origin excites a directional combination of bases.'],
  tile:['Single tile','A localized pulse in the first lateral channel of the TetB TIME face.'],
  corner:['Corner return','Unit pulse on corner A0. At π, each A corner holds one quarter of the power.'],
  core:['Core inversion','Start at +X. Watch the pulse arrive at the opposite core site at π.']
}
const options={fine:['pulse','bbp','axis','helix','bridge','hidden','whirl','reverseWhirl','tile102','tile230','vortex','transfer','opposite','origin','beam','tile'],coarse:['pulse','vortex','origin','beam','tile'],return:['corner','core','origin','vortex']}
let bondIndex=0,quantity='weight'
let config={mode:'fine',count:2,interface:'resolved',port:0,omega:0,g:0,kappa:1,bias:0,phase:0,seed:'bridge'}
let cursor=0,carried=0,traceKey="pair",targetTime=null,engine,m,running=true,speed=.5,points=[],inspect=false,noticeTimer,dirty=true
const view=new Scene.Viewer($('view'))
view.layers.section=true
view.reset(2)
$('bond').onchange=()=>{
  bondIndex=+$('bond').value;view.bondIndex=bondIndex
  view.interfaceHover=view.interfaceSelection=null;dirty=true
}
function showMatrix(name){
  quantity=name
  $('weights').classList.toggle('active',name==='weight')
  $('flows').classList.toggle('active',name==='current')
  dirty=true
}
$('weights').onclick=()=>showMatrix('weight')
$('flows').onclick=()=>showMatrix('current')
const selectList=(el,items)=>el.replaceChildren(...items.map(([k,v])=>new Option(v,k)))
function notice(s){$('notice').hidden=false;$('notice').textContent=s;clearTimeout(noticeTimer);noticeTimer=setTimeout(()=>$('notice').hidden=true,4200)}
function setRun(v){
  targetTime=null;carried=0
  running=v;$('status').textContent=v?'Running':'Paused';$('status').classList.toggle('paused',!v)
  $('play').firstChild.innerHTML=icon(v?'pause':'play')
  $('play').title=(v?'Pause':'Play')+' (Space)';$('play').setAttribute('aria-label',$('play').title)
}
const settings=[['kappa','Intercell coupling',0,3,.025],['bias','TIME central bias',-.5,.5,.025],['phase','TIME phase',-180,180,1],['omega','Depth coupling ω',0,3,.05],['g','Vacancy strength g',0,2,.05]]
for(const [id,title,min,max,step] of settings){
  const el=document.createElement('label')
  el.id='label'+id;el.innerHTML='<span class="row">'+title+'<output></output></span><input type="range" aria-label="'+title+'" min="'+min+'" max="'+max+'" step="'+step+'">'
  $(id==='g'||id==='omega'?'extraSliders':'sliders').append(el)
  const input=el.lastChild,refresh=()=>{
    el.querySelector('output').textContent=id==='phase'?input.value+'°':Number(input.value).toFixed(id==='bias'||id==='kappa'?3:2)
    input.style.setProperty('--range',(100*(Number(input.value)-min)/(max-min))+'%')
  }
  input.oninput=refresh
  input.onchange=()=>create({...config,[id]:Number(input.value)})
}
const layers={separate:'Separate cells visually',cube:'Hadamard cube',mesh:'Subdivision mesh',phase:'Phase hands',current:'Bond currents',time:'Highlight TIME faces',labels:'Corner labels',section:'Overlap section'}
for(const [k,v] of Object.entries(layers)){
  const label=document.createElement('label')
  label.dataset.control=k;label.className='toggle';label.textContent=v
  const input=document.createElement('input')
  input.type='checkbox';input.checked=view.layers[k];input.onchange=()=>{view.layers[k]=input.checked;dirty=true}
  label.append(input);$('layers').append(label)
}
for(const b of document.querySelectorAll('[data-layer]'))b.onclick=()=>{
  const k=b.dataset.layer;view.layers[k]=!view.layers[k];b.classList.toggle('off',!view.layers[k]);dirty=true
}
function updateControls(){
  const c=config,ret=c.mode==='return'
  $('portLabel').hidden=c.count!==2
  $('port').value=c.port
  $('kernelLabel').hidden=c.count===1||c.mode!=='fine'
  $('kernel').value=c.interface
  document.querySelector('[data-control=section]').hidden=c.count===1
  selectList($('bond'),engine.cells.bonds.map(([a,b,i],k)=>[k,a+' → '+b+'  ·  '+i]))
  $('bond').value=bondIndex
  $('mode').value=c.mode;$('cells').value=c.count;$('cells').disabled=ret
  selectList($('seed'),options[c.mode].filter(k=>k!=='bridge'||c.count===2).map(k=>[k,seeds[k][0]]));$('seed').value=c.seed
  $('seedNote').textContent=ret&&c.seed==='vortex'?'The four TetA tips start in the complex x + iy Walsh pattern.':seeds[c.seed][1]
  $('tuning').hidden=ret;$('extra').hidden=c.mode!=='fine'
  $('labelkappa').hidden=c.count===1
  $('labelbias').hidden=$('labelphase').hidden=['origin','beam','bridge','hidden','bbp','whirl','reverseWhirl','tile102','tile230'].includes(c.seed)
  $('tuning').hidden=ret||c.mode==='coarse'&&c.count===1&&$('labelphase').hidden
  $('rotation').hidden=c.mode!=='fine'
  for(const op of $('traceType').options){
    op.disabled=(op.value==='pair'&&c.count!==2)||(op.value.startsWith('receiver')&&(c.mode!=='fine'||c.count<2))||(op.value==='flux'&&c.count===1)||(['sign','loops'].includes(op.value)&&c.mode!=='fine')
    if(op.disabled&&traceKey===op.value)traceKey='power'
  }
  $('traceType').value=traceKey
  if(c.omega||c.g)$('extra').open=true
  $('layers').children[0].hidden=c.count===1;$('layers').children[2].hidden=ret
  for(const [id] of settings){
    const input=$('label'+id).lastChild
    input.value=c[id];input.oninput()
    // File imports may have finer precision than the slider increment.
    if(+input.value!==c[id])input.previousElementSibling.querySelector('output').textContent=Number(c[id].toPrecision(7))+(id==='phase'?'°':'')
  }
  $('count').textContent=c.count+(c.count===1?' cell':' cells')+' · '+engine.length+' amplitudes'
  $('cellLabel').hidden=c.count===1
  selectList($('selectedCell'),engine.cells.sites.map((v,i)=>[i,'Cell '+i+'  ('+v.join(', ')+')']))
  selectList($('probe'),engine.local.nodes.map((q,i)=>[i,q.kind+'   '+q.label]))
  $('selectedCell').value=view.cell
  $('probe').value=view.probe<0?0:view.probe%engine.stride
  setView(ret||view.view==='interface'&&c.count===1?'orbit':view.view)
}
function setView(name){
  view.view=name
  $('linkTools').hidden=name!=='interface'
  view.interfaceHover=null
  $('stage').classList.toggle('matrix',name==='interface')
  for(const b of $('views').children){b.disabled=config.mode==='return'&&b.dataset.view!=='orbit'||b.dataset.view==='interface'&&config.count===1;b.classList.toggle('active',b.dataset.view===name)}
  $('camera').hidden=name!=='orbit'
  $('passes').hidden=name!=='walsh'
  for(const btn of $('passes').children){
    btn.hidden=config.mode!=='fine'&&+btn.dataset.k===3
    btn.classList.toggle('active',view.sweeps>=+btn.dataset.k)
    btn.onclick=()=>{view.sweeps=+btn.dataset.k;setView('walsh')}
  }
  $('stageFoot').querySelector('.legend').style.visibility=name==='orbit'?'visible':'hidden'
  $('scene').textContent=name==='interface'?(engine.stride===36?'Primary overlap':config.interface==='resolved'?'Resolved interface':'Uniform interface'):name==='face'?'Face register':name==='walsh'?'Walsh spectrum':config.count===1?'Stellated octahedron':config.count===2?'Coupled cells':'Diamond lattice'
  $('hint').textContent=name==='orbit'?'Drag to orbit · Scroll to zoom':name==='face'?'Select a tile to inspect':''
  view.hover=-1;$('tooltip').hidden=true;dirty=true
}
function create(c,data=null){
  try{
    if(!data&&!options[c.mode]?.includes(c.seed))throw Error('Unknown initial state')
    const next=data?GFD.Engine.from(data):new GFD.Engine(c)
    if(config.count!==next.config.count)view.reset(next.config.count)
    bondIndex=view.bondIndex=0
    view.interfaceHover=view.interfaceSelection=null
    targetTime=null;engine=next;config={...next.config}
    view.sweeps=config.mode==='fine'?3:2
    view.cell=0;view.probe=inspect?0:-1
    $('notice').hidden=true
    m=engine.measure();restartHistory();updateControls();setRun(running);dirty=true
  }catch(e){notice(e.message);if(engine)updateControls()}
}
$('mode').onchange=()=>{
  const mode=$('mode').value
  create({...config,mode,interface:mode==='fine'?'resolved':'uniform',seed:options[mode][0],phase:0,bias:0,g:0,omega:0})
}
$('port').onchange=()=>create({...config,port:+$('port').value})
$('kernel').onchange=()=>create({...config,interface:$('kernel').value})
$('cells').onchange=()=>{
  const count=+$('cells').value
  const seed=config.seed==='bridge'&&count!==2?'pulse':config.seed
  if(count===2)traceKey='pair'
  create({...config,count,seed})
}
$('seed').onchange=()=>create({...config,seed:$('seed').value,phase:0,bias:0})
$('play').onclick=()=>setRun(targetTime===null&&!running)
$('step').onclick=()=>{setRun(false);advance(1/120)}
$('reset').onclick=()=>{setRun(false);create(config,engine.initial)}
for(const b of $('speeds').children)b.onclick=()=>{
  speed=parseFloat(b.textContent)
  for(const k of $('speeds').children)k.classList.toggle('active',k===b)
}
for(const b of $('views').children)b.onclick=()=>setView(b.dataset.view)
function tab(on){
  inspect=on
  $('tab1').classList.toggle('active',!on);$('tab2').classList.toggle('active',on)
  $('controls').hidden=on;$('inspector').hidden=!on
  $('panel').scrollTop=0
  view.probe=on?view.cell*engine.stride+Number($('probe').value):-1;dirty=true
}
$('tab1').onclick=()=>tab(false);$('tab2').onclick=()=>tab(true)
$('selectedCell').onchange=()=>{view.cell=Number($('selectedCell').value);tab(true)}
$('probe').onchange=()=>{view.probe=view.cell*engine.stride+Number($('probe').value);dirty=true}
function act(kind){
  let i=view.probe
  if(i<0)return
  setRun(false)
  const x=engine.x,y=engine.y
  if(kind==='kick'){const a=x[i];x[i]=-y[i];y[i]=a}
  else{x.fill(0);y.fill(0);x[i]=1}
  engine.time=0;m=engine.measure();engine.reference=m;engine.initial=engine.snapshot();restartHistory();dirty=true
  notice(kind==='kick'?'Quarter-turn applied. Reference reset.':'Localized pulse ready.')
}
$('kick').onclick=()=>act('kick');$('localize').onclick=()=>act('local')
function zoom(d){view.zoom=Math.max(.35,Math.min(4,view.zoom*d));dirty=true}
$('fit').onclick=()=>{view.reset(config.count);dirty=true}
$('in').onclick=()=>zoom(1.2);$('out').onclick=()=>zoom(1/1.2)
$('turn').onclick=()=>{view.spin=!view.spin;$('turn').classList.toggle('active',view.spin)}
const canvas=$('view')
let drag=null
canvas.addEventListener('wheel',e=>{if(view.view!=='orbit')return;e.preventDefault();zoom(Math.exp(-e.deltaY*.001))},{passive:false})
canvas.onpointerdown=e=>{
  drag=[e.offsetX,e.offsetY,view.yaw,view.pitch]
  canvas.setPointerCapture(e.pointerId)
}
canvas.onpointermove=e=>{
  const x=e.offsetX,y=e.offsetY
  if(view.view==='interface'){view.interfaceHover=InterfaceView.pick(x,y);dirty=true;return}
  if(drag){
    if(view.view==='orbit'){
      view.yaw=drag[2]+(x-drag[0])*.008
      view.pitch=Math.max(-1.53,Math.min(1.53,drag[3]+(y-drag[1])*.008))
    }
    view.hover=-1;$('tooltip').hidden=true;dirty=true;return
  }
  const i=view.pick(x,y);view.hover=i;dirty=true
  if(i>=0){
    const t=$('tooltip');t.hidden=false
    t.style.left=Math.max(0,Math.min(x+14,canvas.clientWidth-226))+'px';t.style.top=Math.max(4,y-75)+'px'
  }else $('tooltip').hidden=true
}
canvas.onpointerleave=()=>{view.interfaceHover=null;view.hover=-1;$('tooltip').hidden=true;dirty=true}
canvas.onpointercancel=()=>drag=null
canvas.onpointerup=e=>{
  const click=drag&&Math.hypot(e.offsetX-drag[0],e.offsetY-drag[1])<5
  drag=null
  if(!click)return
  if(view.view==='interface'){
    const hit=InterfaceView.pick(e.offsetX,e.offsetY)
    if(!hit)return
    view.interfaceSelection=hit
    const ix=e.shiftKey?hit.j:hit.i
    view.cell=Math.floor(ix/engine.stride)
    $('selectedCell').value=view.cell;$('probe').value=ix%engine.stride
    tab(true);return
  }
  const i=view.pick(e.offsetX,e.offsetY)
  if(i<0)return
  if(view.view==='walsh'){if(!view.spectrum[i])return;view.hover=i;dirty=true;notice('Walsh '+engine.local.nodes[i%engine.stride].label+' · '+percent(GFD.dot(view.spectrum[i],view.spectrum[i])));return}
  view.cell=Math.floor(i/engine.stride)
  $('selectedCell').value=view.cell;$('probe').value=i%engine.stride
  tab(true)
}
const percent=v=>(100*v/m.norm).toFixed(2)+'%'
function stats(id,items){
  const box=$(id)
  if(box.childElementCount!==items.length)box.innerHTML=items.map(()=>'<div><span></span><output></output></div>').join('')
  items.forEach(([label,val],i)=>{
    const r=box.children[i]
    if(r.firstChild.textContent!==label)r.firstChild.textContent=label
    r.lastChild.textContent=val
  })
}
function drawInspector(){
  const r=engine.reference
  stats('conservation',[['Squared norm',m.norm.toFixed(7)],['Relative drift',((m.norm-r.norm)/r.norm).toExponential(2)],['Energy',m.energy.toFixed(7)],['Energy change',(m.energy-r.energy).toExponential(2)]])
  let i=view.probe,off=view.cell*engine.stride,amp=GFD.val(engine.x,engine.y,i)
  const deg=(Math.atan2(engine.y[i],engine.x[i])*180/Math.PI).toFixed(2)
  stats('readout',[['Cell power',percent(m.cells[view.cell])],['Real',engine.x[i].toFixed(6)],['Imaginary',engine.y[i].toFixed(6)],['Phase',amp<1e-20?'—':deg+'°'],['Power',percent(amp)]])
  $('kick').disabled=amp<1e-20
  const obs=[]
  const node=engine.local.nodes[i%engine.stride]
  if(engine.stride===132&&node.kind==='Tile'){
    const w=[node.c,node.u,node.f^node.c^node.u]
    obs.push(['Pascal word',w.join('')],['Trigrams',w.map(a=>a>>1).join('')+' / '+w.map(a=>a&1).join('')],['Aperture sign',node.chi===0?'—':node.chi>0?'+1':'−1'])
  }
  if(engine.stride===132){
    const side=engine.local.nodes[i%132].side===0?0:1,tag='AB'[side]
    obs.push(['Signed power · all',percent(m.signed)],['Peak pair radius',m.maxR.toFixed(5)])
    const grades=GFD.read64(engine.x,engine.y,off+64*side)
    const invariant=Diagnostics.invariant(engine.x,engine.y,off+64*side)
    stats('grades',invariant.map((p,k)=>[tag+' · '+['Common','Face (1)','Channel (4)','Fine (16)'][k],percent(p)]))
    $('gradeNote').textContent='Power retained after averaging the three spatial rotations. The signed trace 1 + 4s + 16 gives 13, 17 or 21. Those counts are independent of the measured power.'
    grades.forEach((p,k)=>obs.push([tag+' · '+['Mean','Face detail','Channel detail','Fine detail'][k],percent(p)]))
    GFD.D.forEach(f=>obs.push([tag+' · loop '+(f?f:'TIME'),engine.ring(view.cell,side,f).toFixed(6)]))
  }
  if(config.count>1){
    engine.cells.bonds.forEach(([a,b],j)=>{if(a===view.cell||b===view.cell)obs.push(['Flux '+a+' → '+b,m.flux[j].toFixed(6)])})
  }
  if(!obs.length)obs.push(['Power at source O',percent(GFD.val(engine.x,engine.y,engine.stride===15?0:32))])
  stats('observables',obs)
  $('obsNote').textContent='Power is relative to the entire system. '+(engine.stride===132?'Loops sum signed bond currents around the 12-edge face cycles. Origin selection shows TetB details.':'')
}
function draw(){
  if(view.view==='interface')InterfaceView.draw(canvas,engine,view,bondIndex,quantity)
  else view.draw(engine,m)
  if(view.hover>=0){
    const i=view.hover,q=engine.local.nodes[i%engine.stride],s=view.spectrum[i]
    const combined=q.kind==='Origin'&&engine.stride!==15&&!(view.probe>=i&&view.probe<i+4)
    const j=q.kind==='Origin'&&!combined&&engine.stride!==15?view.probe:i
    const [real,imag]=s||[engine.x[j],engine.y[j]]
    const power=combined?GFD.D.reduce((a,k)=>a+GFD.val(engine.x,engine.y,i+k),0):real*real+imag*imag
    const phase=combined||power<1e-20?'':'   '+(Math.atan2(imag,real)*180/Math.PI).toFixed(1)+'°'
    $('tooltip').textContent='Cell '+Math.floor(i/engine.stride)+' · '+(combined?'Origin (all)':(s?'Mode ':'')+engine.local.nodes[j%engine.stride].label)+'\nPower  '+percent(power)+phase
  }
  $('time').value=engine.time.toFixed(3)
  plot()
  if(inspect)drawInspector()
}
// The chart retains complete states so a run can branch from a real sample.
function restartHistory(){
  cursor=0;points=[Diagnostics.record(engine,m)]
}
function plot(){
  const labels=Timeline.names(traceKey,engine.stride===15)
  const box=$('values')
  if(box.childElementCount!==labels.length)
    box.innerHTML=labels.map(()=>'<div><span><b></b><span></span></span><output></output></div>').join('')
  const numbers=Timeline.values(points[cursor],traceKey,engine.reference)
  labels.forEach((name,i)=>{
    box.children[i].querySelector('span span').textContent=name
    box.children[i].lastChild.value=Timeline.format(numbers[i],traceKey)
  })
  const el=$('chart')
  el.setAttribute('aria-valuemin',points[0].time)
  el.setAttribute('aria-valuemax',points.at(-1).time)
  el.setAttribute('aria-valuenow',m.time)
  $('latest').hidden=cursor===points.length-1
  $('historyLabel').hidden=!$('latest').hidden
  Timeline.draw(el,points,traceKey,cursor,engine.reference)
}
function seek(i){
  setRun(false)
  cursor=Math.max(0,Math.min(points.length-1,i))
  const sample=points[cursor]
  engine.x.set(sample.x);engine.y.set(sample.y);engine.time=sample.time
  m=engine.measure();dirty=true
}
$('traceType').onchange=()=>{traceKey=$('traceType').value;dirty=true}
$('latest').onclick=()=>seek(points.length-1)
function scrub(e){seek(Timeline.pick(points,e.offsetX,$('chart').clientWidth))}
$('chart').onpointerdown=e=>{$('chart').setPointerCapture(e.pointerId);scrub(e)}
$('chart').onpointermove=e=>{if($('chart').hasPointerCapture(e.pointerId))scrub(e)}
$('chart').onkeydown=e=>{
  const j={Home:0,End:points.length-1,ArrowLeft:cursor-1,ArrowRight:cursor+1}[e.key]
  if(j!==undefined){e.preventDefault();seek(j)}
}
function advance(dt){
  try{
    engine.step(dt);m=engine.measure()
    if(!Diagnostics.withinLimits(m,engine.reference)){
      seek(cursor);notice('The drift limit was exceeded. Reverted to the last recorded state.');return
    }
    points.length=cursor+1
    if(points.length>1&&m.time-points.at(-2).time<.033)points.pop()
    points.push(Diagnostics.record(engine,m))
    while(points.length>2&&points[0].time<m.time-12)points.shift()
    cursor=points.length-1
    dirty=true
  }catch(e){seek(cursor);notice(e.message)}
}
let last=performance.now()
function frame(now){
  const dt=Math.min(.05,Math.max(0,(now-last)/1000));last=now
  if(!document.hidden&&!$('dialog').open&&!$('researchDialog').open){
    if(targetTime!==null){
      const left=targetTime-engine.time
      if(left>1e-10)advance(Math.min(left,config.count>5?.04:.09))
      else {targetTime=null;setRun(false)}
    }else if(running&&dt>0){
      // Integrate on a fixed 1/120 time grid independent of display refresh.
      carried+=dt*speed
      const steps=Math.min(12,Math.floor(carried*120))
      if(steps){carried-=steps/120;advance(steps/120)}
    }
    if(view.spin&&!drag&&view.view==='orbit'){view.yaw+=dt*.18;dirty=true}
    if(dirty){draw();dirty=false}
  }
  requestAnimationFrame(frame)
}
function modal(html){
  $('content').innerHTML=html
  $('dialog').showModal();$('dialog').scrollTop=0
}
function benchmarks(){
  modal(`<h2>Benchmarks</h2><p>These checks run on separate copies of the solver. Your current field stays frozen until you close this panel. Replay replaces it with the selected experiment.</p>
    <h3 id="benchSummary">Checking the model…</h3><div id="benchResults"></div>
    <p>Errors compare with analytic targets, identities or the GFD64 reference trace in model units. Passing these checks does not establish a gravitational calibration.</p>`)
  const rows=$('benchResults'),title=$('benchSummary')
  let passed=0
  for(const bench of Diagnostics.experiments){
    const row=document.createElement('div')
    row.className='bench'
    const result=Diagnostics.verify(bench)
    if(result.passed)passed++
    row.innerHTML='<div><strong></strong><p></p><output></output></div><button class="outline">Replay</button>'
    row.querySelector('strong').textContent=bench.name
    row.querySelector('p').textContent=bench.note
    const out=row.querySelector('output')
    out.textContent=(result.passed?'PASS':'FAIL')+' · '+(result.reason||('error '+result.error.toExponential(1)+' / '+result.tolerance.toExponential(0)))
    out.classList.toggle('fail',!result.passed)
    row.querySelector('button').onclick=()=>{
      $('dialog').close();setRun(false)
      create(bench.cfg);tab(false);setView('orbit')
      if(bench.name==='Recursive read')setView('walsh')
      if(bench.trace)traceKey=bench.trace
      else if(bench.name==='TIME current')traceKey='loops'
      else if(bench.name==='Signed excitation')traceKey='sign'
      else if(bench.cfg.count>1)traceKey='flux'
      else traceKey='power'
      $('traceType').value=traceKey
      if(bench.duration)landmark(bench.duration)
    }
    rows.append(row)
  }
  title.textContent=passed+' of '+Diagnostics.experiments.length+' checks passed'
}
$('benchmarks').onclick=benchmarks
function landmark(duration){
  setRun(false)
  targetTime=engine.time+duration
  $('status').textContent='Advancing'
  $('play').firstChild.innerHTML=icon('pause')
  $('play').title='Pause advance';$('play').setAttribute('aria-label','Pause advance')
}
$('help').onclick=()=>modal(`
 <h2>Reading the field</h2><p>Each cube contains two tetrahedra. Their shared volume is the octahedral core. The dashed edges help locate the back of the cube. Bright dots mark power in the complex coordinates. The four components of the Field Origin share one marker. Click it to inspect the scalar component. Select the others in the Inspector.</p>
 <h3>Two complete fields</h3><p>Start with Coupled pair. Their origins are opposite corners of the overlapping region. The small white midplane mesh shows the two facing sections. Separate cells visually hides this physical section. Open Interface to compare the 16 outgoing rows and 16 incoming columns. The selector lists source → destination and the direction index. Toggle Weight or Current. Click to inspect the source, or Shift-click for the destination.</p>
 <p>Each port gathers three lateral patches from one chamber and the physical base from the other. In Resolved mode the triangles unfold around their shared edges before overlap is measured. Uniform mode keeps only parent averages. These are explicit transmission assumptions. The direction 0 axis passes through tip 0. The TIME face is opposite that tip.</p>
 <h3>What the overlap predicts</h3><p>At port 0, A10, A20, A30 and B00 send to B10, B20, B30 and A00. Each patch contains four children. The 16 × 16 matrix has 49 positive intersections. Three apex children miss the opposite section. Holding the base edges fixed sends child u of lateral face j at port i to section child u XOR i XOR j. The base retains its labels.</p>
 <p>With the default Port contrast, choose Session → Advance to 1. Cell 1 receives 10.63% of initial power. Switch to Uniform, then advance to 1 again to get 1.62%. For the early-time comparison the resolved power grows as 17t²/81 and uniform as 7t⁴/162. The coefficients use unit coupling and no optional terms.</p>
 <p>Replay Received circulation in Benchmarks. The TetB contrast marks directions even at zero TIME bias. The receiver develops opposing currents on faces 1 and 3. An origin pulse preserves the reflection symmetries and gives zero loop sums. Replay TIME phase reversal to see how a phase on face 0 affects a different bond.</p>
 <h3>Try a return</h3><p>Select Hadamard return, prepare a corner, then use Session → Advance to π. Inspect A0 through A3. Each has 25% power, with one negative real amplitude. The return graph uses the tuned couplings of Proof 31.</p>
 <h3>Follow a pulse</h3><p>Choose Stage IX for the primary tiles or Recursive for each face’s 16 subchannels. Select a diamond cluster and an origin pulse to see the four-port neighbour transfer. Finite clusters have open boundaries. The interface between refined cells can resolve each child intersection or use a uniform lift of the Flower overlap. Separate cells visually spreads the origins for inspection and leaves the Hamiltonian unchanged.</p>
 <h3>Read the register</h3><p>The Faces view labels the physical tiles. In a refined chamber the digits mean face, channel and subchannel. Face 0 is TIME. Walsh applies the normalized 4-point Hadamard matrix to successive address digits. The buttons below the grid choose the last transformed digit. These are cumulative basis changes on the current snapshot. Brightness in the grid follows the fourth root of the power fraction. Select a tile in 3D or Faces to inspect its power, phase and local readings.</p>
 <h3>Current and sign</h3><p>Arrows show instantaneous current direction on the selected cell and net flow between cells. Zoom in for full detail. Phase hands point right for positive real amplitudes and up for positive imaginary amplitudes. Loop sums include all active couplings. A signed amplitude can coexist with zero loop current. Try the TetB contrast with vacancy strength 1 and a small TIME bias.</p>
 <h3>Return to a recorded state</h3><p>Drag the chart or use its arrow keys to inspect saved states from the last 12 time units. Choose Jump to latest to return. Playing or stepping from an earlier sample replaces later history. The trace menu also shows drift, loop sums for both chambers of cell 1, TetB loops on cell 0 and outward flux from cell 0.</p>
 <p>Time is dimensionless. Depth coupling and the vacancy interaction on subchannels are hypotheses. This finite model has no calibrated gravitational units.</p>
 <p>Space plays or pauses. R resets. Period steps by 1/120. Drag to orbit and use the zoom controls. Opening a dialog suspends integration.</p>
 <p><a target="_blank" rel="noopener" href="https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7">GFD research · e686fec ↗</a></p>`)
$('close').onclick=()=>$('dialog').close()
function download(name,data,type){
  const u=URL.createObjectURL(new Blob([data],{type})),a=document.createElement('a')
  a.href=u;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(u),3000)
}
$('files').onclick=()=>{
  modal('<h2>Session</h2><p>Save every complex amplitude, the model settings and current time. The CSV contains the full recorded chart window in raw units, including later samples when rewound. Export interfaces saves each tile pair, its weight, phase difference and current at the selected time. Loading a snapshot sets a new reference for drift and reset.</p><button class="outline" id="save">Save state</button><button class="outline" id="load">Load state</button><button class="outline" id="csv">Export trace</button><button class="outline" id="matrixCSV">Export interfaces</button><h3>Advance to a landmark</h3><p>Restart the current preparation and pause after a fixed model interval.</p><button class="outline" id="one">Advance to 1</button><button class="outline" id="quarter">Advance to π/4</button><button class="outline" id="pi">Advance to π</button>')
  $('save').onclick=()=>download('gfd-state.json',JSON.stringify(engine.snapshot()),'application/json')
  $('load').onclick=()=>$('import').click()
  $('one').onclick=()=>{$('dialog').close();$('reset').click();landmark(1)}
  $('matrixCSV').hidden=config.count===1
  $('matrixCSV').onclick=()=>download('gfd-interfaces.csv',Diagnostics.links(engine).map(row=>row.join(',')).join('\n')+'\n','text/csv')
  $('csv').onclick=()=>download('gfd-trace.csv',[Diagnostics.header(engine),...points.map(Diagnostics.row)].map(r=>r.join(',')).join('\n')+'\n','text/csv')
  for(const id of ['quarter','pi'])$(id).onclick=()=>{
    $('dialog').close();$('reset').click()
    landmark(Math.PI/(id==='quarter'?4:1))
  }
}
$('import').onchange=async()=>{
  try{
    const f=$('import').files[0];if(!f)return
    if(f.size>1000000)throw Error('File too large')
    const data=JSON.parse(await f.text())
    $('dialog').close();setRun(false);create(data.config,data)
  }catch(e){$('dialog').close();notice('Unable to load this snapshot.')}
  $('import').value=''
}
document.addEventListener('keydown',e=>{
  if($('dialog').open||$('researchDialog').open||['INPUT','SELECT','BUTTON','SUMMARY'].includes(e.target.tagName))return
  const target={Space:'play',KeyR:'reset',Period:'step'}[e.code]
  if(target){e.preventDefault();$(target).click()}
})
new ResizeObserver(()=>dirty=true).observe(canvas)
create(config)
requestAnimationFrame(frame)
