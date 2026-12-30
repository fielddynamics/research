(()=>{
  'use strict'
  const d=CoreData25,a=TeamData25,$=id=>document.getElementById(id)
  const fmt=v=>Math.abs(v)<1e-14?'0':Math.abs(v)<.001?v.toExponential(3):v.toFixed(5)
  const colors=['#85e2c8','#ffd08b','#c9b6ff','#ffa8af']
  const experiments=[
    {name:'Source',choices:['Full profile · 147 cells','Full profile · 41 cells','Rescaled site · 363 cells','Rescaled site · 147 cells','Rescaled site · 41 cells','Full profile · 239 cells'],
      draw(index){
        const q=[a.extend,a.compact,a.wide,d.main[5],d.main[3],a.bigger][index]
        return {t:q.t,at:96,title:'Does the source persist?',units:'Accumulated phase source',
          series:{'Core':q.source[0],'5 cells':q.source[1],'17 cells':q.source[2]},label:'Core integral',key:v=>fmt(v[0]),
          text:'Each curve encloses a different number of cells on the same real carrier. The slope gives the source. A steady source would produce a straight line with nonzero slope.',
          note:(index<2||index===5)?'The full vacuum solution is released on the carrier. Its larger initial power and its neighboring amplitudes both differ from the rescaled launch.':'The rescaled launch has power 0.526818. Its early response weakens and the slope changes sign.'}
      }},
    {name:'Boundary flow',choices:['Core','Core + 1 layer','Core + 2 layers'],
      draw(index){
        const q=a.bigger
        return {t:q.t,at:96,title:'Power inside the boundary',units:'Change in perturbation power',
          series:{'Stored':q.power[index].map(v=>v-q.power[index][0]),'Outward':q.flux[index],'−2 × source':q.source[index].map(v=>-2*v)},
          label:'Balance error',key:v=>fmt(Math.abs(v[0]+v[1]-v[2])),
          text:'Stored change plus integrated outward current equals minus twice the accumulated phase source. All three are measured independently.',
          note:'Full vortex on a 239-cell carrier. Perturbation power measures departure from the reference field. It can grow even as power flows out.'}
      }},
    {name:'Acceleration',choices:['Full on carrier','Rescaled on carrier','Stationary in vacuum','Phase mix in vacuum'],
      draw(index){
        const rows=index===0?a.full.large.t.map((t,i)=>({t,acc:a.full.large.acc[i]})):index===1?d.probe.reflection.rows:a.fall.rows
        const t=rows.map(r=>r.t),j=index===3?4:0
        const series={'Flip 3':rows.map(r=>r.acc[j]),'Flip 2':rows.map(r=>r.acc[j+1])}
        if(index<3){
          series['Flip 3 · 90°']=rows.map(r=>r.acc[2])
          series['Flip 2 · 90°']=rows.map(r=>r.acc[3])
        }
        return {t,at:t.indexOf([.7,.4,.8,1.697][index]),title:'Do matched probes fall together?',units:'Excess acceleration · outward positive',series,
          label:'First pair',key:v=>v[0]*v[1]<0?'Opposite signs':Math.abs(v[0]-v[1])<1e-10?'Equal here':'Same sign',
          text:'Subtract each packet’s control acceleration with the core absent. The two flips exchange reflected subchannels of the signed Pascal shell.',
          note:['All four launches shift inward at the first six samples. At 0.7 two shift outward and two inward.','The two reference trajectories coincide. At 0.4 the core pushes their excess responses in opposite directions.','The vortex is a stationary vacuum solution at frequency 10. A phase turn reverses both excess signs at 0.8.','Average packet power over all launch phases before computing centroids. The selected crossing near 1.697 was found by scanning. Both integrated shifts over 0–2 are inward.'][index]}
      }},
    {name:'AQUAL',choices:['AQUAL gain','Linear gain'],draw(index){
      const q=a.aqual.large,z=index?q.linear:q.aqual
      return {t:q.times,at:q.times.length-1,title:'Flux through nested cuts',units:'Signed outward flux',
        series:{'Core':z.flux.map(v=>v[0]),'5 cells':z.flux.map(v=>v[1]),'17 cells':z.flux.map(v=>v[2])},
        label:'Outer two cuts',key:v=>v[1]*v[2]<0?'Opposite signs':'Compare flux',
        text:'A static potential sourced only inside the five-cell region requires equal flux through the two larger cuts. The calibrated unit-source control gives one on each cut.',
        note:'The test uses a trial phase potential on the rescaled release. At time 4 the sign reversal holds for every positive AQUAL drive scale in this stencil.'}
    }},
    {name:'Controls',choices:['Rotate or reverse','Replace the core'],draw(index){
      const c=d.controls,series={Vortex:d.main[3].source[0].slice(0,c.reverse.t.length)}
      Object.assign(series,index?{Rotor:c.oscillator.source[0],Signed:c.signed.source[0]}:{Conjugate:c.reverse.source[0],'90°':c.quarter.source[0]})
      return {t:c.reverse.t,at:96,title:'Change the preparation',units:'Accumulated core phase source',series,
        label:'Spread',key:v=>fmt(Math.max(...v)-Math.min(...v)),
        text:'Keep perturbation power at 0.526818 on the same 41-cell carrier. The periodic vortex crop, stationary rotor crop and signed shell are different initial states.',
        note:'Reversing the original circulation does not reverse the integrated response at time 12. The signed shell also produces a transient.'}
    }}
  ]
  let active=0,chart,timer
  function display(){
    const {t,series,key}=chart,i=+$('time').value,names=Object.keys(series),values=Object.values(series)
    const w=Math.max(255,$('plot').clientWidth),h=w<450?192:241,l=w<450?59:74,r=w-14
    const low=Math.min(0,...values.flat()),high=Math.max(0,...values.flat()),dx=t.at(-1)-t[0]
    const x=v=>l+(r-l)*(v-t[0])/dx,y=v=>12+(h-44)*(high-v)/(high-low)
    let svg=''
    for(const v of [low,(low+high)/2,high]){
      const tick=v===0?0:Math.abs(v)<.001?v.toExponential(1):+v.toPrecision(3)
      svg+='<path d="M'+l+' '+y(v)+'H'+r+'" stroke="#456570"/><text x="'+(l-7)+'" y="'+(y(v)+4)+'" text-anchor="end">'+tick+'</text>'
    }
    if(high*low<0)svg+='<path d="M'+l+' '+y(0)+'H'+r+'" stroke="#93afb2"/>'
    for(let j=0;j<=4;j++){
      const v=t[0]+dx*j/4
      svg+='<text x="'+x(v)+'" y="'+(h-7)+'" text-anchor="middle">'+(+v.toFixed(3))+'</text>'
    }
    svg+='<path d="M'+x(t[i])+' 5V'+(h-28)+'" stroke="#fffdf3" stroke-dasharray="3 4"/>'
    values.forEach((v,j)=>{
      const pts=t.map((s,k)=>x(s)+','+y(v[k])).join(' ')
      svg+='<polyline fill="none" stroke="'+colors[j]+'" stroke-width="2" points="'+pts+'"/><circle fill="'+colors[j]+'" cx="'+x(t[i])+'" cy="'+y(v[i])+'" r="4"/>'
    })
    $('plot').setAttribute('viewBox','0 0 '+w+' '+h)
    $('plot').innerHTML='<g font-size="12" fill="#bed7d4">'+svg+'</g>'
    $('stamp').textContent='t '+t[i]
    $('numbers').innerHTML=names.map((v,j)=>'<div class="row"><span>'+v+'</span><b style="color:'+colors[j]+'">'+fmt(series[v][i])+'</b></div>').join('')
    $('key').textContent=key(values.map(v=>v[i]))
  }
  function stop(){clearInterval(timer);timer=null;$('play').textContent='Play'}
  function reset(){stop();$('time').value=chart.at;display()}
  function prepare(){
    chart=experiments[active].draw(+$('mode').value)
    for(const k of ['title','units','label'])$(k).textContent=chart[k]
    $('caption').textContent=chart.text;$('limit').textContent=chart.note
    $('time').max=chart.t.length-1
    $('legend').innerHTML=Object.keys(chart.series).map((v,i)=>'<span><i style="color:'+colors[i]+'"></i>'+v+'</span>').join('')
    reset()
  }
  function select(i){
    active=i
    Array.from($('tabs').children).forEach((b,j)=>b.setAttribute('aria-pressed',i===j))
    $('mode').replaceChildren(...experiments[i].choices.map((s,j)=>new Option(s,j)))
    prepare()
  }
  experiments.forEach((item,i)=>{
    const b=document.createElement('button')
    b.textContent=item.name;b.onclick=()=>select(i);$('tabs').append(b)
  })
  $('mode').onchange=prepare
  $('reset').onclick=reset
  $('time').oninput=()=>{stop();display()}
  $('play').onclick=()=>{
    if(timer)return stop()
    const e=$('time')
    if(e.value===e.max)e.value=0
    $('play').textContent='Pause'
    timer=setInterval(()=>{e.value++;display();if(e.value===e.max)stop()},Math.max(28,5000/chart.t.length))
  }
  window.addEventListener('resize',display)
  $('freq').onchange=()=>{
    const r=a.bound.rows.find(v=>v.depth===5&&v.mu===+$('freq').value)
    for(const k of ['outside','direct']){
      const arrow=$(k),reverse=k==='direct'?r.direct<0:r.outwardB<0
      arrow.removeAttribute('marker-'+(reverse?'end':'start'))
      arrow.setAttribute('marker-'+(reverse?'start':'end'),'url(#a)')
    }
    $('paths').textContent='A → Origin → B carries '+fmt(r.inlet)+'. The direct current is '+fmt(r.direct)+' in the A to B convention. Outward A and B currents of '+fmt(r.outwardA)+' and '+fmt(r.outwardB)+' cancel across the core boundary.'
  }
  $('freq').onchange();select(2)
})()
