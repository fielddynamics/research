;(()=>{
  'use strict'
  const $=id=>document.getElementById(id)
  const mode=Action.recover(),rows=Circulation.pascal(),cells=[],trips=new Map()
  const buttons=[...document.querySelectorAll('nav button')]
  const sample=Action.family(),family=Array.from({length:99},(_,j)=>sample((j+1)/100))
  const best=family.reduce((q,r)=>q.perSquared<r.perSquared?q:r)
  const fmt=n=>n.toFixed(7)
  let panel=0
  function gridCell(text,cl){
    const e=document.createElement('span')
    e.textContent=text;e.className=cl;$('grid').append(e)
    return e
  }
  gridCell('','axis')
  for(let j=0;j<8;j++)gridCell(j,'axis')
  rows.forEach((r,i)=>{
    if(i%8===0)gridCell(i/8,'axis')
    const val=mode.profile[r.tile],cell=gridCell(val>0?'+':val<0?'−':'·',val>0?'positive':val<0?'negative':'')
    cell.tabIndex=0;cell.style.cursor='pointer';cell.setAttribute('role','button')
    const txt=r.bits+' · word '+r.word+' · C = '+r.weight+' · '+(val>0?'+1':val<0?'−1':'0')
    cell.setAttribute('aria-label',txt)
    cell.onfocus=cell.onclick=cell.onmouseenter=()=>{$('tip').textContent=txt}
    cell.onkeydown=e=>{if([' ','Enter'].includes(e.key)){e.preventDefault();cell.click()}}
    cells.push(cell)
  })
  cells[rows.findIndex(r=>r.sign)].click()
  function chart(x,data,xLabel,marker){
    const series=data.flatMap(d=>d[1]),lo=Math.min(...series),hi=Math.max(...series)
    const px=v=>57+(v-x[0])/(x.at(-1)-x[0])*520,py=v=>202-157*(v-lo)/(hi-lo||1)
    const label=(x,y,s,color='#486263',align='middle')=>'<text x="'+x+'" y="'+y+'" fill="'+color+'" text-anchor="'+align+'">'+s+'</text>'
    const colors=['#126e63','#c1512c','#624988']
    let svg='<svg viewBox="0 0 600 257" role="img" aria-label="'+data.map(d=>d[0]).join(' and ')+' by '+xLabel+'" font-size="15">'
    for(let i=0;i<=4;i++){
      const v=lo+(hi-lo)*i/4,j=Math.round((x.length-1)*i/4)
      svg+='<path d="M57 '+py(v)+'h520" stroke="#d6dfd9"/>'+label(49,py(v)+5,+v.toFixed(2),'#486263','end')+label(px(x[j]),224,+x[j].toFixed(2))
    }
    svg+=label(317,252,xLabel)
    if(marker!==undefined)svg+='<path d="M'+px(x[marker])+' 40v166" stroke="#536368" stroke-dasharray="4 4"/>'
    data.forEach(([name,d],k)=>{
      svg+=label(59+175*k,20,'● '+name,colors[k],'start')
      svg+='<polyline fill="none" stroke="'+colors[k]+'" stroke-width="3.2" points="'+d.map((v,i)=>px(x[i])+','+py(v)).join(' ')+'"/>'
      if(marker!==undefined)svg+='<circle cx="'+px(x[marker])+'" cy="'+py(d[marker])+'" r="5" fill="'+colors[k]+'"/>'
    })
    $('plot').innerHTML=svg+'</svg>'
  }
  function stats(...items){$('stats').innerHTML=items.map(([k,v])=>'<div><small>'+k+'</small><b>'+v+'</b></div>').join('')}
  function draw(){
    const g=+$('g').value
    $('gv').textContent=g.toFixed(2)
    buttons.forEach((b,i)=>b.setAttribute('aria-pressed',i===panel))
    $('contact').hidden=panel>1;$('mix').hidden=panel!==2;$('route').hidden=panel!==3
    $('kicker').textContent=['01 / Motion in real time','02 / Fixed power 6','03 / Periodic linear fields','04 / Short-time return'][panel]
    $('title').textContent=['From B to A and back','Relaxing the field','Which orbit is most efficient?','Six paths through the cube'][panel]
    $('match').textContent=mode.agreement+' of 24 signed entries agree up to an overall sign. The linear constraints have ranks '+mode.ranks.join(', ')+', leaving one direction. The sign test comes after solving.'
    cells.forEach(c=>c.classList.remove('edge'))
    if(!panel){
      if(!trips.has(g))trips.set(g,Action.trip(g,256,mode))
      const t=trips.get(g),r=t.trace
      chart(r.map(q=>q.t),[['Chamber A',r.map(q=>q.a)],['Chamber B',r.map(q=>q.b)]],'Model time · power fractions',r.length>>1)
      stats(['Ray length',fmt(t.length)],['Action',fmt(t.action)],['Return time',fmt(t.end)])
      $('finding').textContent=g?'Contact bends the path. The same launch still transfers all its power and returns, but its length exceeds π. A nonlinear minimum has yet to be found.':'The shortest full exchange has length π. The action vanishes. The solver finds the launch from the matrix and the return time from current reversals.'
      $('limit').textContent='Required · full transfer and return up to phase'
    }else if(panel===1){
      const {trace,last}=Action.relax(g)
      chart(trace.map((m,i)=>i*3),[['Energy',trace.map(q=>q.energy)]],'Numerical descent step')
      stats(['Energy',last.energy.toFixed(5)],['Ray speed',last.speed.toFixed(5)],['Signed share',(100*last.signed/last.norm).toFixed(3)+'%'])
      $('finding').textContent='The lowest-energy field occupies the same 24 addresses and others too. Equal amplitudes on opposite signs cancel. All powers remain still as the field changes overall phase.'
      $('limit').textContent='Numerical minimization · fixed total power'
    }else if(panel===2){
      const j=+$('p').value-1,m=family[j]
      $('pv').textContent=(100*m.p).toFixed(0)+'%'
      chart(family.map(r=>r.p),[['Length',family.map(r=>r.length)],['Length / D',family.map(r=>r.perSwing)],['Length / D²',family.map(r=>r.perSquared)]],'Odd mode power fraction',j)
      stats(['Swing D',m.swing.toFixed(5)],['Length',fmt(m.length)],['Length / D²',fmt(m.perSquared)])
      $('finding').textContent='D is the change from minimum to maximum in A’s power fraction. All moving signed mixtures tie at π per unit swing. Dividing by swing squared rewards larger transfers. The best sampled odd share is '+Math.round(100*best.p)+'%.'
      $('limit').textContent='Extra objective · stationary endpoints excluded'
    }else{
      const x=+$('x').value/100
      $('xv').textContent=x.toFixed(2)
      const paths=Action.routes($('weights').selectedIndex?[1,1,1]:[4,2,1])
      const scores=paths.map(r=>r.constant+x*r.slope),high=Math.max(...scores)
      const wins=scores.map(s=>high-s<1e-9)
      $('plot').innerHTML='<table><tr><th>Route</th><th>Words</th><th>Return score</th></tr>'+paths.map((r,j)=>'<tr class="'+(wins[j]?'best':'')+'"><td>'+r.name+'</td><td>'+r.addresses.map(a=>a.word).join(' · ')+'</td><td>'+scores[j].toFixed(4)+'</td></tr>').join('')+'</table>'
      paths.forEach((r,j)=>{if(wins[j])r.addresses.forEach(a=>cells[parseInt(a.bits,2)].classList.add('edge'))})
      stats(['Highest',wins.filter(Boolean).length===1?paths[wins.indexOf(true)].name:'Tie × '+wins.filter(Boolean).length],['Energy','1'],['Action','0'])
      $('finding').textContent='Higher scores mean closer return at fourth order in time. Each score is the fourth energy moment minus four times the third. Energy and action tie for all six. Coherence +1 means equal in-phase chambers, −1 means opposite phases.'
      $('match').textContent='Outlined squares are the three trigram pairs on each leading route. Every route occupies three of the 24 signed addresses.'
      $('limit').textContent='Unit power · fourth-order test only'
    }
  }
  buttons.forEach((b,i)=>b.onclick=()=>{panel=i;draw()})
  for(const id of ['g','p','x','weights'])$(id).oninput=draw
  draw()
})()
