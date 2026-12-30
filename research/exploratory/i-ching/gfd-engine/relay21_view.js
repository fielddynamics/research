;(()=>{
  'use strict'
  const $=id=>document.getElementById(id),D=TreeData21,M=TeamData21,C=CurrentData21
  const f=(x,n=4)=>x.toFixed(n),word=w=>w.toString(2).padStart(4,'0'),parity=w=>word(w).split('1').length%2===0
  const label=(x,y,s,size=15,color='#f8f8ed')=>`<text x="${x}" y="${y}" text-anchor="middle" fill="${color}" font-size="${size}">${s}</text>`
  let w=3,timer=null
  const mint='#76e2c1',amber='#ffb06c'
  const buttons=Array.from({length:16},(_,j)=>{
    const b=document.createElement('button')
    b.onclick=()=>{w=j;update()}
    $('atlas').append(b)
    return b
  })
  function paths(q,i,a,b){
    const bits=word(w)
    let lines='',nodes=''
    function point(x,y,r,name,color){
      nodes+=`<circle cx="${x}" cy="${y}" r="${r}" fill="#153d47" stroke="${color}" stroke-width="2"/>`+label(x,y+6,name,17,color)
    }
    function link(x,y,X,Y,value){
      lines+=`<path d="M${x},${y} C${x},${(y+Y)/2} ${X},${(y+Y)/2} ${X},${Y}" fill="none" stroke="#79b5ae" stroke-width="${value}" opacity=".8"/>`
    }
    for(let j=0;j<4;j++){
      const x=65+j*130
      point(x,51,20,bits[j],bits[j]==='1'?amber:mint)
      nodes+=label(x,17,'Cell '+[15,14,12,11][j],14,'#b4d3d1')
      link(x,51,j<2?130:390,143,2)
    }
    for(const [k,v] of [q.right[i][w],q.left[i][w]].entries()){
      const x=130+260*k
      point(x,143,23,k?3:4,mint)
      nodes+=label(x+(k?70:-70),148,f(v),15,mint)
      link(x,143,260,231,1+Math.min(v*60,7))
    }
    point(260,231,28,0,Math.min(a,b)>.01?amber:mint)
    nodes+=label(178,236,'Center',16)+label(343,236,f(Math.min(a,b)),16)
    $('diagram').innerHTML=lines+nodes
  }
  function wheel(v,turns){
    const net=v.reduce((x,y)=>x+y,0),max=Math.max(1e-10,...v.map(Math.abs))
    const coherent=v.every(x=>x>1e-10)||v.every(x=>x< -1e-10)
    $('ring').textContent=coherent?'All 12 edges agree':max<=1e-10?'No resolved current':'Mixed edge directions'
    const resolved=v.every(x=>Math.abs(x)>1e-10)
    $('turns').textContent=resolved?'Winding '+(turns>0?'+':'')+turns:'Winding unresolved'
    let svg=''
    for(let k=0;k<12;k++){
      const y=v[k],color=Math.abs(y)<=1e-10?'#c4cec4':y>0?'#087569':'#cc652d'
      svg+=`<g transform="rotate(${k*30} 145 124)"><circle cx="117.57" cy="21.63" r="3.6" fill="#183f43"/><g transform="translate(145 21.63) scale(${y<0?-1:1} 1)"><path d="M-21 0H14" stroke="${color}" stroke-width="${1+5*Math.abs(y)/max}"/>${Math.abs(y)>1e-10?'<path d="M10 -6L22 0L10 6Z" fill="'+color+'"/>':''}</g></g>`
    }
    $('wheel').innerHTML=svg+label(145,98,'CURRENT SUM',13,'#43646a')+label(145,132,f(net,6),25,'#12333b')+label(145,161,'Weakest '+f(Math.min(...v.map(Math.abs)),6),12,'#43646a')
  }
  function plot(q,i){
    const X=j=>42+j*1.66,Y=v=>192-165*v/.06
    let svg=''
    for(const v of [0,.01,.03,.06]){
      svg+=label(18,Y(v)+4,f(v,2),12)+`<path d="M42 ${Y(v)}H441" stroke="#eefbf8" opacity="${v===.01?.8:.2}" stroke-dasharray="${v===.01?'2 4':'none'}"/>`
    }
    for(let k=0;k<=12;k+=3)svg+=label(X(k*20),214,k,13)
    for(const [v,c] of [[q.tiles.low,mint],[q.tiles.high,amber]]){
      svg+=`<polyline fill="none" stroke="${c}" stroke-width="2.8" stroke-dasharray="${c===mint?'none':'8 4'}" points="${v.map((r,j)=>X(j)+','+Y(r)).join(' ')}"/><circle cx="${X(i)}" cy="${Y(v[i])}" r="4.5" fill="${c}"/>`
    }
    $('plot').innerHTML=svg+`<path d="M${X(i)} 17V192" stroke="white" opacity=".6"/>`
  }
  const checks={native:'17 cells',large:'41 cells',larger:'83 cells',phase:'Quarter turn',linear:'Linear',even:'Even links only',odd:'Odd links only'}
  function update(){
    const name=$('phase').value,q=D[name],r=C[name],i=+$('time').value
    $('timeOut').textContent=f(q.t[i],2)+' / 12'
    $('word').textContent=word(w)
    const [a,b]=q.tilesByWord[i][w],odd=Math.min(a,b)>.01
    paths(q,i,a,b);wheel(r[$('chamber').value][i][w],r['turns'+$('chamber').value][i][w]);plot(q,i)
    $('plus').textContent=f(a,5);$('minus').textContent=f(b,5)
    $('decision').textContent=odd?'Odd':'Even'
    let count=0
    buttons.forEach((el,j)=>{
      const val=Math.min(...q.tilesByWord[i][j]),ok=parity(j)===(val>.01)
      el.setAttribute('aria-pressed',j===w)
      el.innerHTML=word(j)+'<span>'+f(val)+'</span>'
      el.classList.toggle('miss',!ok)
      el.setAttribute('aria-label',word(j)+', '+f(val)+', '+(ok?'correct':'incorrect'))
      count+=Number(ok)
    })
    $('score').textContent=count+' of 16 correct'
    $('meaning').textContent='Word '+word(w)+' contains '+(parity(w)?'an odd':'an even')+' number of ones. The read '+(odd===parity(w)?'agrees.':'disagrees.')+' Values use the initial field norm as one unit.'
    $('compare').textContent='At '+f(q.t[i],2)+' the lowest odd score is '+f(q.tiles.low[i])+' and the highest even score is '+f(q.tiles.high[i])+'. '+(count===16?'The threshold separates every word.':'The threshold misses at least one word.')
    $('power').textContent='Mean central power for odd words minus that for even words is '+f(r.center[i],7)+'. Summing absolute differences over all cells gives '+f(r.l1[i],7)+'. Both quantities vanish in the linear control.'
    $('checks').innerHTML=Object.entries(checks).map(([key,title])=>{
      const {low,high}=D[key].tiles,first=low.findIndex((v,j)=>v>.01&&high[j]<=.01)
      return '<tr>'+[title,f(low[i]),f(high[i]),first<0?'None':f(q.t[first],2)].map(x=>'<td>'+x+'</td>').join('')+'</tr>'
    }).join('')
  }
  const first=v=>f(v.findIndex(r=>r>.01)/20,2)
  const findings=[
    ['Registration','Sixteen fixed tiles at sites 0, 3 and 13 first clear 0.010 at '+M.registration.sites.map(q=>first(q.fixed)).join(', ')+', respectively. The full tile state still carries more information.'],
    ['Transmission','On 41 cells the last receiver first passes at '+first(M.transport.fixedIntact)+'. Cutting the 3–13 bond delays its first pass to '+first(M.transport.fixedCut313)+'. A signal can travel around the cut.'],
    ['Synchronization','With a quarter turn between senders the best gap at the last receiver is '+f(M.phase.rows[2].maxGap[2])+'. The field admits persistent opposition as well as alignment.'],
    ['Circulation','The two-sender center has zero net TIME circulation by reflection. Four senders produce '+M.vortex.tree.events.length+' directed center samples across all words, times and chambers. A run of samples can describe one event.'],
    ['Clock comparison','For four inputs 0001 at time 10, three probes at site 13 give rate deficits of '+M.clock.tree.find(q=>q.word===1).ppm.map(x=>f(x,1)).join(', ')+' ppm. One common time change cannot explain them.'],
    ['Gravity','At time 12 the four-input energy difference sums to zero across the lattice within numerical precision. Its axial dipole changes sign between 10 and 12. A separate stationary test finds no shared long-range clock response.']
  ]
  $('findings').innerHTML=findings.map(([title,value])=>'<div><h3>'+title+'</h3><p>'+value+'</p></div>').join('')
  function stop(){clearInterval(timer);timer=null;$('play').textContent='Play'}
  function preset(j){
    stop();w=j;$('time').value=229;$('phase').value='native';$('chamber').value='B';update()
  }
  $('direct').onclick=$('reset').onclick=()=>preset(3)
  $('reverse').onclick=()=>preset(12)
  for(const id of ['phase','chamber','time'])$(id).oninput=update
  $('play').onclick=()=>{
    if(timer)return stop()
    if(+$('time').value>=229)$('time').value=0
    update();$('play').textContent='Pause'
    timer=setInterval(()=>{$('time').stepUp();update();if(+$('time').value===240)stop()},70)
  }
  $('csv').onclick=()=>{
    const key=$('phase').value,q=D[key],r=C[key],side=$('chamber').value
    const rows=[['phase','word','time','site4','site3','symmetric','antisymmetric','oddRead','oddExpected','centerPowerContrast',...r[side][0][0].map((_,j)=>side+'_edge_'+j)]]
    q.t.forEach((t,i)=>q.tilesByWord[i].forEach(([a,b],j)=>rows.push([key,word(j),t,q.right[i][j],q.left[i][j],a,b,Number(Math.min(a,b)>.01),Number(parity(j)),r.center[i],...r[side][i][j]])))
    const link=document.createElement('a')
    link.href=URL.createObjectURL(new Blob([rows.map(row=>row.join(',')).join('\n')+'\n'],{type:'text/csv'}))
    link.download='relay-'+key+'-'+side+'.csv';link.click();setTimeout(()=>URL.revokeObjectURL(link.href),5000)
  }
  update()
})()
