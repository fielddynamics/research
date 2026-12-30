;(()=>{
  'use strict'
  const $=id=>document.getElementById(id),put=(id,t)=>{$(id).textContent=t}
  const pct=x=>(100*x).toFixed(2)+'%',address=Circulation.pascal()
  const cases={
    tile:[{seed:'tile'},'Word 123 overlaps the signed shell. Its filtered oscillation keeps constant amplitude while the whole cell develops a more complex signal.'],
    transfer:[{seed:'transfer'},'The signed launch lies entirely inside the two-mode system. The curves overlap. Each extremum exchanges all power between the chambers.'],
    pulse:[{seed:'pulse'},'This launch has zero initial signed overlap. In the isolated linear cell it stays zero, so this detector supplies no clock.'],
    tileContact:[{seed:'tile',g:1},'Contact mixes the signed component with other modes. Both its share and its timing can now change.'],
    contact:[{seed:'transfer',g:1},'The fully signed launch still transfers completely, but the contact changes the interval between peaks.'],
    pair:[{seed:'transfer',count:2,port:1},'A resolved neighbour at port 1 lets power leave the first cell. These two signals observe only the source cell.']
  }
  let run,ref,result
  function render(){
    const [cfg,note]=cases[$('case').value]
    run=NativeTrial.experiment(cfg)
    put('about',note)
    put('totalPeak',run.total[1].time.toFixed(6))
    put('signedPeak',run.signed?run.signed[1].time.toFixed(6):'None')
    put('share',pct(run.share))
    let svg='<g fill="#4d6770" font-size="13">'
    for(const x of [-1,0,1]){
      const y=112-94*x
      svg+='<path stroke="#c5d4cd" d="M30 '+y+'H503"/><text x="23" y="'+(y+5)+'" text-anchor="end">'+x+'</text>'
    }
    for(let t=0;t<7;t++)svg+='<text x="'+(30+73*t)+'" y="232" text-anchor="middle">'+t+'</text>'
    for(const key of run.signed?['whole','mode']:['whole']){
      svg+='<polyline fill="none" stroke-width="'+(key==='whole'?3:2.5)+'" stroke="'+(key==='whole'?'#7b8da3':'#087468')+'" points="'+run.record.map(r=>(30+73*r.t)+','+(112-94*r[key])).join(' ')+'"/>'
    }
    $('wave').innerHTML=svg+'</g>'
    interactions()
  }
  function interactions(){
    const i=+$('event').value,v=run.total[i]
    put('eventLabel',(i?'Extremum '+i:'Launch')+' · t = '+v.time.toFixed(5))
    $('ledger').innerHTML=v.g.map((x,d)=>'<b>'+d.toString(2).padStart(3,'0')+'</b>').join('')+
      v.g.map(x=>'<span style="background:rgba(8,104,94,'+(.04+.5*x/Math.max(...v.g))+')">'+(100*x).toFixed(1)+'</span>').join('')
    const diff=[v.xy,v.yz,...v.delta],max=Math.max(.01,...diff.map(Math.abs)),scale=117/max
    const names=['Top + middle','Middle + bottom','Outer · middle 0','Outer · middle 1']
    let s='<g font-size="15" fill="#314e57"><path d="M277 7 V210" stroke="#9aaba8"/>'
    diff.forEach((x,k)=>{
      const y=17+49*k
      s+='<text x="0" y="'+(y+19)+'">'+names[k]+'</text><rect x="'+(277+scale*Math.min(0,x))+'" y="'+y+'" width="'+(Math.abs(x)*scale)+'" height="27" rx="3" fill="'+(k<2?'#147467':'#ad491f')+'"/><text text-anchor="end" x="477" y="'+(y+19)+'">'+(Math.abs(x)<1e-7?'0.0000':x.toFixed(4))+'</text>'
    })
    $('mixed').innerHTML=s+'</g>'
    const residual=Math.hypot(...v.delta)
    put('outcome',residual<1e-9?'Both outside differences vanish here to numerical precision. One sample cannot establish an interaction law.':'An adjacent-only read requires both orange values to vanish. Their combined magnitude here is '+residual.toFixed(5)+'.')
  }
  $('case').onchange=render;$('event').oninput=interactions;render()
  function view(n){
    n=Math.max(1,Math.min(result.ticks.length,n))
    $('tick').value=n
    const r=result.ticks[n-1]
    put('tickLabel','Tick '+n+' · '+r.size+' distinct pairs')
    put('reading',r.a+' + '+r.digit+' → '+r.b+' (mod 8) · word '+r.word)
    put('target',pct(r.onTarget));put('peak',pct(r.peak));put('ties',r.leaders)
    const labels=Array.from({length:8},(_,i)=>'<span>'+i+'</span>')
    let html='<span></span>'+labels.join('')
    r.powers.forEach((p,i)=>{
      if(i%8===0)html+=labels[i>>3]
      const intensity=Math.sqrt(p/r.peak)
      const cls=(r.peak-p<=1e-9?'peak ':'')+(i===8*r.a+r.b?'target':'')
      html+='<span title="'+pct(p)+'" class="'+cls+'" style="background:rgba(5,97,85,'+(.04+.93*intensity)+');color:'+(intensity>.59?'white':'#153540')+'">'+address[i].word+'</span>'
    })
    $('heat').innerHTML=html
  }
  function launch(){
    result=NativeTrial.score({seed:$('launch').value},ref)
    put('score','Over '+result.ticks.length+' ticks, average target power is '+pct(result.mean)+'. The target is the unique strongest pair '+result.wins+' times and shares the peak '+result.tied+' times.')
    view(+$('tick').value)
  }
  $('launch').onchange=launch
  $('tick').oninput=()=>view(+$('tick').value)
  $('prev').onclick=()=>view(+$('tick').value-1)
  $('next').onclick=()=>view(+$('tick').value+1)
  document.querySelectorAll('[data-n]').forEach(b=>b.onclick=()=>view(+b.dataset.n))
  setTimeout(()=>{
    ref=NativeTrial.reference()
    const c=ref.clock
    put('digits',c.integer+'.'+c.digits.slice(0,48)+'…  (base 8)')
    put('precision','Rate '+c.rate+' · measured T ≈ '+ref.tick.toFixed(9)+'. The first 332 octal places require 996 fractional bits of data. The exact model calculation uses extra precision.')
    const check=CoreClock.walk().steps
    const matches=ref.steps.filter((s,j)=>s.a===check[j]?.a&&s.b===check[j]?.b&&s.digit===check[j]?.digit).length
    put('check','Independent BBP verification · '+matches+' of '+check.length+' transitions agree. A single measured interval at ordinary precision cannot supply that many digits.')
    $('tick').max=ref.steps.length;launch()
    $('trajectory').hidden=false
  },10)
})()
