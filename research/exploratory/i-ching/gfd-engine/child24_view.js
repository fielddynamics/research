(()=>{
  'use strict'
  const $=id=>document.getElementById(id),d=ChildData24,a=TeamData24
  const pct=x=>(100*x).toFixed(x<.01?3:2)+'%',fmt=x=>x.toFixed(5)
  const modes=[d.tree,d.star,d.resolved,d.uniform,d.mirror,...d.words]
  const names=['17 cells · resolved','5 cells · resolved','1 cell · resolved','1 cell · uniform','1 cell · reversed',...d.words.map((_,i)=>'Four leaves · '+i.toString(2).padStart(4,'0'))]
  names.forEach((v,i)=>$('mode').add(new Option(v,i)))
  let timer
  function stop(){clearInterval(timer);timer=null;$('play').textContent='Play'}
  function show(){
    const mode=+$('mode').value,q=modes[mode],i=+$('time').value
    const pair=q.same[i]+q.reverse[i],total=q.root[i]
    $('root').textContent=pct(total);$('both').textContent=pct(pair)
    $('rootbar').style.width=100*total+'%';$('pairbar').style.width=100*pair+'%'
    $('net').textContent=Math.abs(q.current[i])<1e-13?'0.000000':q.current[i].toFixed(6)
    $('readout').textContent='t '+d.t[i].toFixed(2)
    const extra=mode>=5?' At 8.25, fitting the local power and all three axes gives '+pct(a.capture[mode-5].allAxes)+' of central power.':''
    const note=mode<2?'An initially isolated vortex spreads into empty neighbors.':mode===3?'The uniform launch has a different conserved energy.':mode<5?'The rotating state keeps a fixed current.':'Four synchronized leaves drive an initially empty center.'
    $('caption').textContent=note+' '+(total<1e-12?'The center has negligible power.':'The two modes account for '+pct(pair/total)+' of the power now at the center.')+extra
    const w=Math.max(263,$('plot').clientWidth),h=w<420?177:220
    const right=w-15,left=w<420?55:66
    const scale=Math.max(...q.current.map(Math.abs),mode>=5?.00001:.32)*1.06
    const x=j=>left+(right-left)*j/240,y=v=>12+(h-44)*(1-v/scale)/2
    let html=''
    for(const v of [-scale,0,scale]){
      const lab=v===0?'0':v.toFixed(scale<.01?5:3)
      html+='<path d="M'+left+' '+y(v)+'H'+right+'" stroke="#466570"/><text x="'+(left-8)+'" y="'+(y(v)+4)+'" text-anchor="end">'+lab+'</text>'
    }
    for(let j=0;j<=240;j+=60)html+='<text x="'+x(j)+'" y="'+(h-9)+'" text-anchor="middle">'+d.t[j]+'</text>'
    const pts=q.current.map((v,j)=>x(j)+','+y(v)).join(' ')
    $('plot').setAttribute('viewBox','0 0 '+w+' '+h)
    $('plot').innerHTML='<g font-size="12" fill="#bcd5d5">'+html+'</g><polyline fill="none" stroke="#80e4cc" stroke-width="2.5" points="'+pts+'"/><path d="M'+x(i)+' 5V'+(h-31)+'" stroke="#ffcd88" stroke-dasharray="3 3"/><circle r="5" fill="#ffcd88" cx="'+x(i)+'" cy="'+y(q.current[i])+'"/>'
  }
  $('play').onclick=()=>{
    if(timer)return stop()
    if(+$('time').value===240)$('time').value=0
    $('play').textContent='Pause'
    timer=setInterval(()=>{$('time').value++;show();if(+$('time').value===240)stop()},50)
  }
  $('time').oninput=$('mode').onchange=()=>{stop();show()}
  $('reset').onclick=()=>{stop();$('time').value=165;show()}
  window.addEventListener('resize',show)
  const table=(cols,rows)=>'<table><thead><tr>'+cols.map(v=>'<th>'+v+'</th>').join('')+'</tr></thead><tbody>'+rows.map(row=>'<tr>'+row.map(v=>'<td>'+v+'</td>').join('')+'</tr>').join('')+'</tbody></table>'
  const panels=[
    ['Rotor','A stationary current is possible','The lowest state in a chosen rotation sector has 35.10% of its power in unequal children. Reversing its winding costs no extra energy.','The full linearization shows growing perturbations at power 0.7. The finite sweep cannot establish nonlinear stability.',
      ()=>table(['Power','Frequency','Max growth'],a.state.rows.map(r=>[r.power.toFixed(4),fmt(r.frequency),fmt(r.growth)]))],
    ['Energy','Relaxation depends on direction','Fixing parent averages alone permits unlimited energy descent. A fixed power budget gives a bounded problem.','The table shows cubic coefficients relative to the body diagonal. Even tuning the budget to cancel the quadratic leaves a 19.16% axial excess.',
      ()=>table(['Direction','Fixed budget','Tuned'],a.cost.directions.map((v,i)=>['['+v+']',...[a.cost.constrained,a.cost.tuned].map(b=>(b.cubic[i]/b.cubic[2]).toFixed(4))]))],
    ['AQUAL','The local law survives','Each contact obeys μ(x) = x / (1 + x) in its conjugate drive. Different contact strengths leave part of the excess force unexplained by any common multiplier.','The stationary signed shell gives a control with equal radii. The recursive readings use model time 8.25.',
      ()=>table(['Preparation','Best μ','Unexplained'],[a.shared.shell,a.shared.axes[0].law,...a.law.tree].map((r,i)=>[['Signed shell','Rotor','0000','0001'][i],fmt(r.mu),pct(r.transverse/Math.hypot(r.mu,r.transverse))]))],
    ['Interfaces','A loop fails to close','The four Hadamard views reconstruct the chamber contrast. If it were a potential gradient under linear interpolation, every hexagon would have zero integral.','By time 1 all twelve loops through the root fail. This tests a specific read of the two chambers on 41 cells.',
      ()=>table(['Time','First integral','Nonzero loops'],a.lattice.rows.filter(r=>r.t===0||r.t>.01).map(r=>[r.t,fmt(r.integral),r.nonzero+' / 12']))],
    ['Clocks','The marks reveal the axis','Rotate the prepared vortex. The four gold marks have larger contact radius and a smaller clock deficit. Reading a mark means flipping the two signs at that contact.','The signed probe reads −115.97 ppm. A single rate misses at least one clock by 327.80 ppm. Reversing the vortex leaves the rates unchanged.'],
    ['Gravity','The source cancels','The periodic field carries a long-range phase response. The phase-averaged rotor has zero net overlap with it. A supplied unit phase drive gives a positive control.','For a static 1/r field, multiplying the response by k² should leave a nonzero limit. A transient source remains possible. No value of G follows.',
      ()=>table(['Wave number k','k² × rotor norm','k² × control'],a.gravity.rows.map(r=>[r.k,r.scaled.toExponential(3),fmt(r.control)]))]
  ]
  function clock(axis){
    const row=a.shared.axes[axis]
    $('detail').innerHTML='<div class="between"><small>Clock deficit · ppm</small><div id="axis"></div></div><div class="cells">'+a.shared.marks.map((v,i)=>'<div class="'+(row.radius[i]>.09?'hit':'')+'"><b>'+v+'</b><span>+'+row.ppm[i+1].toFixed(2)+'</span></div>').join('')+'</div>'
    for(const [i,k] of ['X','Y','Z'].entries()){
      const b=document.createElement('button');b.textContent=k;b.onclick=()=>clock(i)
      b.setAttribute('aria-pressed',axis===i);$('axis').append(b)
    }
  }
  function select(i){
    const [,title,text,limit,draw]=panels[i]
    Array.from($('tabs').children).forEach((b,j)=>b.setAttribute('aria-pressed',i===j))
    $('result').innerHTML='<small>Test 0'+(i+1)+'</small><h3>'+title+'</h3><p>'+text+'</p><p>'+limit+'</p>'
    if(draw)$('detail').innerHTML=draw()
    else clock(0)
  }
  panels.forEach(([name],i)=>{
    const b=document.createElement('button');b.textContent=(i+1)+' · '+name;b.onclick=()=>select(i);$('tabs').append(b)
  })
  show();select(4)
})()
