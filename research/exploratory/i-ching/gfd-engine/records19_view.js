;(()=>{
  'use strict'
  const d=RecordData19,r=Records19,el=id=>document.getElementById(id)
  const bin=n=>n.toString(2).padStart(3,'0'),fmt=x=>x===null?'—':x.toFixed(3)
  const text=(id,x)=>{el(id).textContent=x}
  let word=0,timer=null,series={},bits=3,eps=.01,triple=false
  const count=()=>1<<bits
  for(let i=0;i<8;i++){
    const b=document.createElement('button')
    b.textContent=bin(i);b.onclick=()=>{word=i;paint()}
    el('words').appendChild(b)
  }
  const index=()=>+el('time').value
  function conflict(k,i){
    const j=d.pairs.findIndex(([a,b])=>a===Math.min(i,word)&&b===Math.max(i,word))
    const q=index(),keys=k==='joint'?['near','second']:[k]
    return keys.every(key=>(triple?[q-12,q-6,q]:[q]).every(n=>d.distances[key][n][j]<=2*eps))
  }
  const X=t=>58+t*274
  function plot(){
    const base=series.near,both=series.joint,max=Math.max(.03,eps*2,...both)*1.1
    const Y=v=>167-150*v/max
    let html=''
    for(let i=0;i<=3;i++){
      html+='<text x="'+X(i)+'" y="197" text-anchor="middle">'+i+'</text>'
      const a=i*max/3
      html+='<text x="50" y="'+(Y(a)+5)+'" text-anchor="end">'+a.toFixed(2)+'</text><path stroke="#cdd9ce" d="M58 '+Y(a)+'h822"/>'
    }
    for(const [s,c,dash] of [[both,'#067969',''],[base,'#263d64','4 5']]){
      const pts=s.map((v,i)=>v===null?'':X(d.t[i])+','+Y(v)).join(' ')
      html+='<polyline points="'+pts+'" stroke="'+c+'" stroke-dasharray="'+dash+'" fill="none" stroke-width="3"/>'
    }
    el('plot').innerHTML=html+'<path stroke="#ca632e" stroke-width="2" d="M58 '+Y(eps*2)+'h822"/><path stroke="#173137" d="M'+X(d.t[index()])+' 7v161"/>'
  }
  function paint(){
    const i=index()
    text('now',fmt(d.t[i]));text('eps',(eps*100).toFixed(1)+'%')
    Array.from(el('words').children).forEach((b,j)=>{b.disabled=j>=count();b.setAttribute('aria-pressed',String(j===word))})
    text('headline','Message '+bin(word)+' · '+(triple?'three snapshots':'one snapshot'))
    let html=''
    for(const [k,label] of [['near','Port 0'],['second','Port 1'],['joint','Both ports']]){
      let tags='',amb=0
      for(let j=0;j<count();j++){
        const state=j===word?'target':conflict(k,j)?'risk':''
        if(state==='risk')amb++
        tags+='<span class="'+state+'" aria-label="'+bin(j)+' '+(state||'excluded')+'">'+bin(j)+'</span>'
      }
      html+='<div class="row"><small>'+label+'</small><span class="caption">'+(amb?amb+' possible '+(amb===1?'confusion':'confusions'):'Unique read')+'</span></div><div class="bits">'+tags+'</div>'
    }
    el('cards').innerHTML=html
    const ok=series.joint[i]>2*eps
    text('result',ok?'All '+count()+' messages distinguishable':'Some messages still overlap')
    text('caption','Weakest pair separation '+series.joint[i].toFixed(5)+' · Required above '+(eps*2).toFixed(4))
    plot()
    el('stats').innerHTML=[['Port 0 first','near'],['Port 1 first','second'],['Together','joint']].map(([k,v])=>'<div><small>'+k+'</small><div class="num">'+fmt(r.first(series[v],eps))+'</div></div>').join('')
    el('layers').innerHTML=Object.entries(r.labels).map(([k,name])=>'<tr><td>'+name+'</td><td>'+series[k][i].toFixed(5)+'</td><td>'+fmt(r.first(series[k],eps))+'</td></tr>').join('')
    const p=d.clocks.rows[word].ppm
    text('clocktext','For message '+bin(word)+', compare three probes on port 0 and the same signed probe at two more locations. The first two flips reverse one ordered contact each.')
    el('bars').innerHTML=['Signed','Flip (0,1)','Flip (1,0)','Port 1','Two hops'].map((name,j)=>{
      const w=65*Math.abs(p[j])/2500,x=32-(p[j]<0?w:0)
      return '<div class="bar"><span>'+name+'</span><div class="rail"><i style="width:'+w+'%;left:'+x+'%;background:'+(p[j]<0?'#b8582a':'#087569')+'"></i></div><b>'+p[j].toFixed(2)+'</b></div>'
    }).join('')
    text('conclusion','One probe runs faster and two run slower at the same site. Changing the number of possible messages while keeping this launch fixed leaves every clock unchanged.')
  }
  function stop(){clearInterval(timer);timer=null;text('play','Play')}
  function update(){
    stop()
    bits=+el('length').value;word%=count();eps=+el('error').value/1000
    triple=el('frames').value==='3'
    el('time').min=triple?12:0
    if(triple&&index()<12)el('time').value=12
    for(const k of Object.keys(r.labels))series[k]=r.curve(k,bits,0,triple)
    el('jump').disabled=r.first(series.joint,eps)===null
    paint()
  }
  el('length').onchange=el('frames').onchange=el('error').oninput=update
  el('time').oninput=()=>{stop();paint()}
  el('jump').onclick=()=>{stop();el('time').value=d.t.indexOf(r.first(series.joint,eps));paint()}
  el('reset').onclick=()=>{stop();el('time').value=el('time').min;paint()}
  el('play').onclick=()=>{
    if(timer!==null)return stop()
    if(index()===120)el('time').value=el('time').min
    text('play','Pause')
    timer=setInterval(()=>{el('time').stepUp();paint();if(index()===120)stop()},90)
  }
  el('csv').onclick=()=>{
    const a=document.createElement('a')
    const csv=[['bits','snapshots','error','time',...Object.keys(series)],...d.t.map((t,i)=>[bits,triple?3:1,eps,t,...Object.values(series).map(y=>y[i])])].map(row=>row.join(',')).join('\n')
    a.href=URL.createObjectURL(new Blob([csv],{type:'text/csv'}))
    a.download='GFD-records.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)
  }
  function junction(){
    const scan=el('size').value==='41'?Junction19:JunctionLarge19
    const eps=+el('noise').value
    const event=(q,k)=>q.t[q[k].findIndex(x=>x>2*eps)]??null
    const rows=[['Both',scan.both],['Cut 6–21',scan.cut6],['Cut 9–21',scan.cut9]]
    el('junction').innerHTML=rows.map(([title,q])=>'<tr><td>'+title+'</td><td>'+Math.max(...q.child).toFixed(5)+'</td><td>'+fmt(event(q,'child'))+'</td><td>'+fmt(event(q,'parent'))+'</td></tr>').join('')
    const n=rows.filter(([,q])=>event(q,'child')!==null).length
    text('junctionNote',n===0?'Even with both routes open, the weakest pair stays below threshold.':n===1?'Only the intact loop reaches the child threshold. The two signals combine inside the field before the read.':'At this precision a single remaining path can also suffice. Compare the first read times.')
  }
  el('size').onchange=el('noise').onchange=junction
  junction()
  update()
})()
