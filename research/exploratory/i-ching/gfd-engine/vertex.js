/* A digit walk, the missing signed route coordinate and independent preparations. */
(()=>{
  'use strict'
  const $=id=>document.getElementById(id),put=(id,x)=>{$(id).textContent=x}
  const labels=['Earth','Mountain','Water','Wind','Thunder','Fire','Lake','Heaven']
  const atlas=Circulation.pascal(),digits=CoreClock.walk().steps.map(s=>s.digit)
  const ints=Array.from({length:8},(_,i)=>i)
  const pair=(a,b)=>atlas[a*8+b],bits=a=>a.toString(2).padStart(3,'0')
  const pos=[[68,293],[68,114],[272,293],[272,114],[170,222],[170,43],[374,222],[374,43]]
  function cube(a,b){
    let body='<defs><marker id="tip" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="3.5" markerHeight="3.5" orient="auto"><path fill="#ffe9bc" d="M0 0L10 5L0 10Z"/></marker></defs>'
    for(const i of ints)for(const d of [4,2,1])if(i&d)
      body+='<path stroke="#65888e" stroke-width="2" d="M'+pos[i]+'L'+pos[i^d]+'"/>'
    const [x,y]=pos[a],[u,v]=pos[b],r=Math.hypot(x-u,y-v)
    if(r)body+='<path stroke="#ffe9bc" stroke-width="4" marker-end="url(#tip)" d="M'+pos[a]+'L'+(u-27*(u-x)/r)+' '+(v-27*(v-y)/r)+'"/>'
    else body+='<circle cx="'+x+'" cy="'+y+'" r="30" fill="none" stroke="#ffc06d" stroke-width="3"/>'
    for(const i of ints){
      const [x,y]=pos[i],shade=i===b?'#86ebc4':i===a?'#ffc06d':'#284b58'
      body+='<g transform="translate('+x+' '+y+')" text-anchor="middle"><circle r="22" fill="'+shade+'" stroke="#9fb8be"/><text fill="'+(i===a||i===b?'#102c34':'white')+'" y="6" font-size="18">'+i+'</text><text fill="#f7f4e9" y="41" style="paint-order:stroke;stroke:#112e39;stroke-width:5px" font-size="14">'+labels[i]+'</text></g>'
    }
    $('cube').innerHTML=body
  }
  function rank(columns){
    const basis=[]
    for(const x of columns){
      const v=x.slice()
      for(const {row,pivot} of basis){
        const factor=v[pivot]/row[pivot]
        for(const i of ints)v[i]-=factor*row[i]
      }
      const pivot=v.findIndex(q=>Math.abs(q)>1e-10)
      if(pivot!==-1)basis.push({row:v,pivot})
    }
    return basis.length
  }
  let xor=false
  const advance=(a,d)=>xor?a^d:(a+d)%8
  function faces(visited,cycles){
    let svg='',lights=0
    for(const [i,group] of [[1,2,4,7],[0,3,5,6]].entries()){
      group.forEach((tip,j)=>{
        const corners=group.filter(k=>k!==tip)
        const on=corners.every(v=>visited.has(v))
        const shade=i?'#ad4924':'#096758'
        lights+=Number(on)
        svg+='<g transform="translate('+(j*110+55)+' '+(i*92+2)+')" text-anchor="middle"><path d="M0 12 L-34 57 H34Z" stroke="#aec0bc" fill="'+(on?shade:'#f0f0eb')+'"/>'
        for(const [k,[x,y]] of [[0,12],[-34,57],[34,57]].entries()){
          const v=corners[k],active=visited.has(v)
          lights+=Number(active)
          svg+='<circle cx="'+x+'" cy="'+y+'" r="11" fill="'+(active?shade:'#dbe1df')+'" stroke="white"/><text x="'+x+'" y="'+(y+4)+'" font-size="12" fill="'+(active?'white':'#475a60')+'">'+v+'</text>'
        }
        svg+='<circle cy="41" r="6" fill="'+(on?'#ffdf92':'#dbe1df')+'"/><text y="83" font-size="13">'+(i?'B':'A')+tip+'</text></g>'
      })
    }
    $('faces').innerHTML=svg;put('cycles',cycles);put('lights',lights+' / 32')
  }
  function walk(n){
    n=Math.max(1,Math.min(n,digits.length))
    $('step').value=n
    $('add').setAttribute('aria-pressed',!xor)
    $('xor').setAttribute('aria-pressed',xor)
    let a,b=3,d,active=0
    const seen=new Set(),visited=new Set([3])
    let cycles=0
    for(let i=0;i<n;i++){
      a=b;d=digits[i];b=advance(a,d)
      if(!seen.has(8*a+d)&&pair(a,b).sign)active++
      seen.add(8*a+d)
      if(visited.size===8)visited.clear()
      visited.add(b)
      if(visited.size===8)cycles++
    }
    const low=Math.max(0,n-10),high=Math.min(n+9,digits.length)
    $('digits').innerHTML='π₈ = 3.'+(low?'…':'')+digits.slice(low,n-1).join('')+'<mark>'+d+'</mark>'+digits.slice(n,high).join('')+'…'
    put('position','Digit '+n+' of '+digits.length)
    put('seen',seen.size+' / 64');put('active',active+' / 24')
    put('equation',a+(xor?' XOR ':' + ')+d+' → '+b+(xor?'':'  (mod 8)'))
    const rec=pair(a,b)
    $('lines').innerHTML=[...rec.bits].map((v,i)=>'<path stroke="'+(i<3?'#a24421':'#096758')+'" stroke-width="6" d="M2 '+(66-10*i-(i>=3?9:0))+(v==='1'?'h50':'h21m8 0h21')+'"/>').join('')
    $('record').innerHTML='<b>'+labels[a]+' below '+labels[b]+'</b><br><code>'+bits(a)+' · '+bits(b)+' → '+rec.word+'</code><br>Pascal sign '+(rec.sign>0?'+1':rec.sign<0?'−1':'0')+' · face '+(rec.tile>>4)
    put('walknote',xor?'XOR flips the specified bits without carrying. The same digits now visit different pairs.':'Begin at 3. The highlighted digit is an increment. The two vertices together give six lines and three paired digits.')
    cube(a,b);faces(visited,cycles);put("pairs",seen.size+" / 64")
    let grid='<span></span>'+ints.map(i=>'<span>'+i+'</span>').join('')
    for(const i of ints){
      grid+='<span>'+i+'</span>'
      for(const j of ints){
        const s=pair(i,advance(i,j)).sign,hit=seen.has(8*i+j)
        grid+='<span class="'+(!hit?'off':s>0?'pos':s<0?'neg':'zero')+(i===a&&j===d?' now':'')+'">'+(!hit?'':s>0?'+':s<0?'−':'·')+'</span>'
      }
    }
    $('matrix').innerHTML=grid
    const ready=ints.filter(j=>ints.every(i=>seen.has(8*i+j)))
    const k=rank(ready.map(j=>ints.map(i=>pair(i,advance(i,j)).sign)))
    put('rank',k+' / '+(xor?2:5))
    put('coverage','Step '+n+' · complete digits '+(ready.length?ready.join(', '):'none')+'. '+(xor?'XOR control.':n>=209?'All five directions are available.':'Step 209 completes the fifth independent column.'))
  }
  $('add').onclick=$('xor').onclick=e=>{xor=e.target.id==='xor';walk(+$('step').value)}
  $('step').oninput=()=>walk(+$('step').value)
  $('back').onclick=()=>walk(+$('step').value-1)
  $('next').onclick=()=>walk(+$('step').value+1)
  document.querySelectorAll('[data-n]').forEach(btn=>btn.onclick=()=>{xor=false;walk(+btn.dataset.n)})
  walk(2)
  // Six independent phase-referenced trials. Each first edge sets the chain ports.
  const runs=[]
  for(const a of [1,2,4])for(const b of [1,2,4])if(a!==b){
    const first=pair(a,b)
    runs.push({path:[a,b,a+b,7-a],sign:first.sign,z:CoreClock.chain([...first.word].map(Number))})
  }
  function combine(){
    const t=+$('mix').value,weights=ints.map(()=>0)
    const ref=runs[0].z
    const trace=ref.map(()=>({x:0,y:0}))
    runs.forEach(({sign,path,z},j)=>{
      const g=(j===1?1:0)+t*sign
      path.forEach((v,i)=>weights[v]+=g*[4,-2,-1,-1][i])
      z.forEach((v,i)=>{trace[i].x+=g*v.x;trace[i].y+=g*v.y})
    })
    put('tap','Slots 1 to 8 · '+[...weights.slice(1),weights[0]].map(Math.round).join('  '))
    const a=trace[80],b=ref[80],q=(a.x*b.x+a.y*b.y)/(b.x*b.x+b.y*b.y)
    put('ratio',q.toFixed(0));put('power',((a.x*a.x+a.y*a.y)/(b.x*b.x+b.y*b.y)).toFixed(0))
    let s='<g fill="#345662" font-size="13">'
    for(const v of [-1,0,1])s+='<path stroke="#c5d3cf" d="M53 '+(110-90*v)+'H421"/><text x="48" y="'+(115-90*v)+'" text-anchor="end">'+v/100+'</text>'
    for(let i=0;i<=8;i+=2)s+='<text x="'+(51+46*i)+'" y="223">'+i+'</text>'
    for(const r of [trace,ref])s+='<polyline fill="none" stroke-width="2.2" '+(r===ref?'stroke="#b75026" stroke-dasharray="5 4"':'stroke="#11685d"')+' points="'+r.map((v,i)=>(53+i*2.3)+','+(110-9000*v.x)).join(' ')+'"/>'
    $('traces').innerHTML=s+'</g>'
  }
  $('mix').onchange=combine;combine()
  function bars(mode){
    const h=mode==='natural'?ints.map(i=>digits.filter(d=>d===i).length):mode==='equal'?ints.map(()=>1):[0,11,0,0,5,9,6,6]
    const v=ints.map(i=>h.reduce((s,n,d)=>s+n*pair(i,(i+d)%8).sign,0))
    for(const k of ['natural','equal','designed'])$(k).setAttribute('aria-pressed',mode===k)
    $('bars').innerHTML=v.map(x=>'<div class="bar"><em style="background:'+(x<0?'#ab4b25':'#137465')+';height:'+Math.abs(x)*2+'%;'+(x<0?'top':'bottom')+':50%"></em><b style="'+(x<0?'top':'bottom')+':'+(50+Math.abs(x)*2)+'%">'+x+'</b></div>').join('')
    $('letters').innerHTML=ints.map(i=>'<span>'+i+'</span>').join('')
    put('counts','Counts for digits 0–7 · '+h.join(' '))
    put('conclusion',mode==='natural'?'These weights sum to zero. Their ratios differ from BBP.':mode==='equal'?'Equal exposure erases the signed response.':'Divide these weights by four to recover BBP. These counts were solved for using the target.')
  }
  for(const k of ['natural','equal','designed'])$(k).onclick=()=>bars(k)
  bars('natural')
})()
