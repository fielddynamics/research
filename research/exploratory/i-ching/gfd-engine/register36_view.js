;(()=>{
  'use strict'
  const $=id=>document.getElementById(id)
  const {map,gates,words,scan}=Register36
  const name=i=>'A'+i.toString(4).padStart(3,'0')
  $('tile').innerHTML=words.map((w,i)=>'<option value="'+i+'">'+name(i)+'</option>').join('')
  function show(i){
    $('tile').value=i
    $('lines').innerHTML=[i,map(i,'C'),map(i,'Z')].map((j,p)=>{
      const w=words[j],bits=[...w.map(x=>x>>1),...w.map(x=>x&1)]
      let s='<g transform="translate('+(p*132+20)+' 0)" text-anchor="middle"><text x="48" y="17">'+['Input','Cuo · opposite','Zong · inverted'][p]+'</text>'
      bits.forEach((b,n)=>{
        s+='<path stroke="'+['#ffdc9e','#74e0c9','#e2c2ff'][p]+'" stroke-width="12" d="M0 '+(148-22*n)+(b?'h96':'h40m16 0h40')+'"/>'
      })
      return s+'<text x="48" y="186">'+name(j)+'</text></g>'
    }).join('')
  }
  for(const k of ['C','Z'])$(k).onclick=()=>show(map(+$('tile').value,k))
  $('tile').onchange=()=>show(+$('tile').value)
  $('reset').onclick=()=>show(6)
  show(6)
  function image(g,k){
    return gates.find(h=>h.v.every((v,i)=>v===g.v[map(i,k)])).q.join('')
  }
  const labels={12:'Generic pair member',4:'Odd binary',3:'Even binary',2:'Pascal pair member'}
  function choose(g){
    const q=g.q.join(''),active=g.block===12||g.block===4
    for(const b of $('gates').querySelectorAll('button'))b.classList.toggle('active',b.textContent===q)
    const signs=g.signs.map(x=>x>0?'+':'−').join('  ')
    $('result').innerHTML='<b>'+labels[g.block]+' · '+q+'</b><p>Cuo [ '+signs+' ] &nbsp; · &nbsp; Gate power '+(active?'1/9':'1')+' &nbsp; · &nbsp; Rotating '+(active?'8/9':'0')+'</p><p>Zong → '+image(g,'Z')+' &nbsp; · &nbsp; Cycle → '+image(g,'S')+' &nbsp; · &nbsp; Exchange → '+image(g,'E')+'</p>'
  }
  for(const n of [12,4,3,2]){
    const line=document.createElement('div')
    line.className='group'
    line.innerHTML='<b>G<sub>'+n+'</sub></b>'
    for(const g of gates.filter(x=>x.block===n)){
      const b=document.createElement('button')
      b.textContent=g.q.join('')
      b.onclick=()=>choose(g)
      line.append(b)
    }
    $('gates').append(line)
  }
  choose(gates.find(g=>g.block===2))
  let rows,timer
  const percent=x=>(100*Math.max(0,x)).toFixed(2)+'%'
  const val=(row,k)=>row[k+$('port').value]
  const ratio=(r,k)=>val(r,k)/val(r,'port')
  function render(){
    const n=+$('index').value,r=rows[n-1]
    $('t').textContent=r.time.toFixed(2)
    $('v').textContent=percent(ratio(r,'nontrivial'))
    $('r').textContent=percent(ratio(r,'rot'))
    $('count').textContent=val(r,'loops')
    for(const key of ['x1','x2'])$('mark').setAttribute(key,40+2*n)
  }
  function plot(){
    const line=(k,color)=>'<polyline fill="none" stroke="'+color+'" stroke-width="2.3" points="'+rows.map((r,j)=>(42+2*j)+','+(146-134*ratio(r,k))).join(' ')+'"/>'
    const grid=[0,50,100].map(n=>'<text x="0" y="'+(150-1.34*n)+'">'+n+'%</text><path stroke="#b0c9bf" d="M40 '+(146-1.34*n)+'h800"/>').join('')
    $('traces').innerHTML=grid+line('nontrivial','#057364')+line('rot','#ab5013')+
      rows.map((r,j)=>val(r,'loops')?'<rect x="'+(41+j*2)+'" y="151" width="2" height="6" fill="#0c2b37"/>':'').join('')+
      [0,2,4,6,8].map(n=>'<text x="'+(38+n*100)+'" y="176">'+n+'</text>').join('')+
      '<line id="mark" y1="8" y2="158" stroke="#253946"/>'
    $('hits').textContent=rows.filter(r=>val(r,'loops')).length+' / 400 samples with loops'
    $('explanation').textContent=$('port').value==='0'?'The axial port stays R-fixed. A local core loop would break that symmetry.':
        $('seed').value==='triple'?'The three-tile input breaks translation symmetry. The 8/9 rule no longer applies, and core triangles can carry directed currents.':
        'The orange curve equals 8/9 of the green curve throughout this run. The rotating amplitudes coexist with zero detected core loops.'
    render()
  }
  function stop(){clearInterval(timer);timer=null;$('play').textContent='Play'}
  function compute(){
    stop()
    rows=scan($('seed').value,+$('contact').value).rows
    plot()
  }
  $('seed').onchange=$('contact').onchange=compute
  $('port').onchange=plot
  $('traces').onclick=e=>{
    const b=$('traces').getBoundingClientRect()
    $('index').value=Math.round(((e.clientX-b.left)*850/b.width-40)/2)
    render()
  }
  $('index').oninput=render
  $('play').onclick=()=>{
    if(timer)return stop()
    $('play').textContent='Pause'
    timer=setInterval(()=>{$('index').value=+$('index').value%400+1;render()},42)
  }
  $('csv').onclick=()=>{
    const a=document.createElement('a')
    a.download=$('seed').value+$('contact').value+'.csv'
    a.href=URL.createObjectURL(new Blob([Time33.csv(rows)],{type:'text/csv'}))
    a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)
  }
  compute()
})()
