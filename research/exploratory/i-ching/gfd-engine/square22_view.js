;(()=>{
  'use strict'
  const $=id=>document.getElementById(id),d=SquareData22,T=TimingData22
  const word=w=>w.toString(2).padStart(4,'0'),odd=w=>word(w).split('1').length%2===0
  const mint='#76e2c1',orange='#ffb06c',ink='#13333a',sum=v=>v.reduce((s,x)=>s+x,0)
  const text=(x,y,s,size=15,color='#f7f7ee',align='middle')=>'<text x="'+x+'" y="'+y+'" text-anchor="'+align+'" fill="'+color+'" font-size="'+size+'">'+s+'</text>'
  const row=v=>'<tr>'+v.map(x=>'<td>'+x+'</td>').join('')+'</tr>'
  const fixed=(x,n=2)=>(Math.abs(x)<.5*10**(-n)?0:x).toFixed(n)
  let w=1,timer=null
  const buttons=Array.from({length:16},(_,j)=>{
    const b=document.createElement('button')
    b.onclick=()=>{w=j;update()}
    $('atlas').append(b)
    return b
  })
  function loop(v,turn){
    let svg='<rect x="130" y="50" width="200" height="200" fill="#19424b" rx="8"/>'
    const labels=['A001','B223','A110','B332']
    const peak=Math.max(...v.map(Math.abs),1e-10)
    for(const [k,value] of v.entries()){
      const active=Math.abs(value)>1e-10,color=active?value>0?mint:orange:'#65848a'
      const angle=90*k
      svg+='<g transform="rotate('+angle+' 230 150)"><path d="M130 50L230 150" stroke="#65848a" stroke-width="1"/>'
      svg+='<g transform="translate(230 50) scale('+(value<0?-1:1)+' 1)"><path d="M-80 0H70" stroke="'+color+'" stroke-width="'+(1.5+6*Math.abs(value)/peak)+'"/>'
      if(active)svg+='<path d="M64 -8L81 0L64 8Z" fill="'+color+'"/>'
      svg+='</g><circle cx="130" cy="50" r="12" fill="'+(k%2?'#84bacc':'#f7f7ee')+'"/></g>'
      svg+=text([84,376,376,84][k],[55,55,255,255][k],labels[k],17)
      svg+=text([230,382,230,78][k],[26,155,286,155][k],fixed(value*1e6,2),17,color)
    }
    svg+='<circle cx="230" cy="150" r="57" fill="#102d37" stroke="#65848a"/>'
    svg+=text(230,138,'WINDING',12,'#a4cccb')+text(230,175,turn?turn>0?'+1':'−1':'—',33,turn?turn>0?mint:orange:'#d7e7e6')
    $('loop').innerHTML=svg
  }
  function plot(q,i){
    const r=q.flow.map(v=>sum(v[w])*1e6),peak=Math.max(1,Math.ceil(Math.max(...r.map(Math.abs))))
    const X=k=>65+815*k/240,Y=x=>73-60*x/peak
    let svg=''
    for(const y of [-peak,0,peak]){
      svg+=text(55,Y(y)+5,y,15,'#c3d9d8','end')+'<path d="M65 '+Y(y)+'H880" stroke="#698488" opacity=".6"/>'
    }
    for(let k=0;k<=12;k+=2)svg+=text(X(k*20),160,k,15)
    for(const [j,hit] of q.works.entries())if(hit)svg+='<rect x="'+(X(j)-1.7)+'" y="7" width="3.42" height="131" fill="#76e2c1" opacity=".14"/>'
    svg+='<polyline fill="none" stroke="'+mint+'" stroke-width="2.5" points="'+r.map((a,j)=>X(j)+','+Y(a)).join(' ')+'"/>'
    $('chart').innerHTML=svg+'<path d="M'+X(i)+' 7V138" stroke="white"/><circle cx="'+X(i)+'" cy="'+Y(r[i])+'" r="5" fill="'+orange+'"/>'
    $('net').textContent=fixed(r[i],3)+' × 10⁻⁶'
    $('windows').textContent='Shaded samples mark all 16 answers correct at once ('+sum(q.works)+' of 241). The curve adds the currents with their signs. A zero sum can include opposing flows.'
  }
  function clocks(){
    const c=d.clock.rows[w],peak=Math.max(...c.ppm.map(Math.abs))
    let svg='<path d="M225 3V308" stroke="#b6bfb5"/>',labels=['Signed']
    for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(i!==j)labels.push(i+','+j)
    c.ppm.forEach((x,k)=>{
      const width=Math.abs(x)*144/peak,y=15+23*k
      svg+=text(0,y+5,labels[k],15,ink,'start')+text(460,y+5,fixed(x,1),15,ink,'end')
      svg+='<rect x="'+(x>0?225:225-width)+'" y="'+(y-7)+'" width="'+width+'" height="14" rx="3" fill="'+(x>0?'#087569':'#c3632a')+'"/>'
    })
    $('bars').innerHTML=svg+text(87,323,'Faster',14,ink)+text(361,323,'Slower',14,ink)
    $('probe').textContent='Input '+word(w)+' gives a signed clock deficit of '+fixed(c.ppm[0],1)+' ppm. The twelve contact marks average '+fixed(c.mean,1)+' ppm.'
  }
  function update(){
    const q=d[$('mode').value],i=+$('time').value,v=q.flow[i][w],turn=q.turns[i][w]
    $('stamp').textContent='Time '+fixed(q.t[i]);$('word').textContent=word(w)
    $('answer').textContent=turn?'Directed loop · odd':'No directed loop · even'
    let score=0
    buttons.forEach((b,j)=>{
      const t=q.turns[i][j],ok=odd(j)===Boolean(t)
      b.innerHTML=word(j)+'<span>'+(t?t>0?'+1':'−1':'—')+'</span>'
      b.setAttribute('aria-pressed',j===w)
      b.classList.toggle('miss',!ok)
      score+=Number(ok)
    })
    $('score').textContent=score+' of 16 correct'
    $('explain').textContent='Input '+word(w)+' has '+(odd(w)?'odd':'even')+' parity. The loop '+(odd(w)===Boolean(turn)?'agrees.':'disagrees.')+' An orange underline marks errors.'
    loop(v,turn);plot(q,i);clocks()
  }
  $('pulse').innerHTML=T.event22[0].windows.map(x=>row([x.floor.toExponential(0),...x.common.length?x.common.map(y=>fixed(y,5)):['None','—']])).join('')
  $('scores').innerHTML=T.tolerance22.map(q=>'<div>'+q.correct+'<span style="height:'+q.correct*4+'px;background:'+(q.correct===16?'#087569':'#c3632a')+'"></span>'+q.angle+'°</div>').join('')
  $('gravity').innerHTML=d.gravity.rows.map(q=>row([q.time,fixed(q.quadrupole,7)])).join('')
  $('cuts').innerHTML=['center','free'].map((key,j)=>row([j?'Receivers':'Center',...['native','nativeOpen'].map(mode=>fixed(d.ablation[mode][key].findIndex(v=>v>.01)/20))])).join('')
  function stop(){clearInterval(timer);timer=null;$('play').textContent='Play'}
  function preset(i){stop();$('time').value=i;update()}
  $('early').onclick=()=>{w=1;$('mode').value='native';preset(40)}
  $('peak').onclick=$('reset').onclick=()=>{w=1;$('mode').value='native';preset(165)}
  $('reflect').onclick=()=>{w=((w&5)<<1)|((w&10)>>1);update()}
  $('chart').onclick=e=>{
    const p=new DOMPoint(e.clientX,e.clientY).matrixTransform($('chart').getScreenCTM().inverse())
    preset(Math.round((p.x-65)*240/815))
  }
  $('time').oninput=$('mode').onchange=update
  $('play').onclick=()=>{
    if(timer)return stop()
    if(+$('time').value===240)preset(0)
    $('play').textContent='Pause'
    timer=setInterval(()=>{$('time').stepUp();update();if(+$('time').value===240)stop()},100)
  }
  $('csv').onclick=()=>{
    const mode=$('mode').value,q=d[mode],rows=[['run','time','input','A001_B223','B223_A110','A110_B332','B332_A001','sum','directedWinding','oddExpected']]
    q.flow.forEach((a,i)=>a.forEach((v,j)=>rows.push([mode,q.t[i],word(j),...v,sum(v),q.turns[i][j],Number(odd(j))])))
    const link=document.createElement('a')
    link.href=URL.createObjectURL(new Blob([rows.map(row=>row.join(',')).join('\n')+'\n'],{type:'text/csv'}))
    link.download='core-'+mode+'.csv';link.click();setTimeout(()=>URL.revokeObjectURL(link.href),5000)
  }
  update()
})()
