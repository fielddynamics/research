/* Experiments use independent preparations. Opening this dialog suspends the 3D lab. */
;(()=>{
  'use strict'
  const dialog=$('researchDialog'),options=$('expOptions'),canvas=$('expCanvas'),cursor=$('expCursor')
  const colors=['#5de2ed','#ffac58','#bd9bff','#81e6a4','#ff8098']
  const entries=Experiments.list()
  const workerCode=[...document.querySelectorAll('script[data-compute]')].map(s=>s.textContent).join('\n;\n')
  let track='field29',result,worker,url,timer,plotX
  function element(type,text){
    const e=document.createElement(type)
    e.textContent=text
    return e
  }
  const format=n=>n===0?'0':Math.abs(n)<.0001||Math.abs(n)>=1e5?n.toExponential(3):String(+n.toPrecision(5))
  function draw(){
    if(!result||!dialog.open)return
    const {x,series}=result,i=+cursor.value
    cursor.style.setProperty('--range',(100*i/(x.length-1))+'%')
    const width=canvas.clientWidth,height=canvas.clientHeight,dpr=window.devicePixelRatio||1
    canvas.width=Math.round(width*dpr)
    canvas.height=Math.round(height*dpr)
    const c=canvas.getContext('2d')
    c.scale(dpr,dpr)
    const all=series.flatMap(s=>s.values)
    let lo=Math.min(...all),hi=Math.max(...all)
    const span=Math.max(hi-lo,1e-12,Math.max(Math.abs(hi),Math.abs(lo))*1e-6)
    lo-=.08*span
    hi+=.08*span
    if(result.atlas){lo=0;hi=20}
    const left=77,right=width-12,bottom=height-22
    plotX=v=>left+(v-x[0])/(x.at(-1)-x[0])*(right-left)
    const y=v=>bottom-(v-lo)/(hi-lo)*(bottom-8)
    function line(x1,y1,x2,y2,color){
      c.strokeStyle=color
      c.beginPath();c.moveTo(x1,y1);c.lineTo(x2,y2);c.stroke()
    }
    c.font='11px monospace';c.fillStyle='#9bb1cb';c.textAlign='right'
    for(let j=0;j<=4;j++){
      const v=lo+(hi-lo)*j/4
      line(left,y(v),right,y(v),'#213043')
      c.fillText(format(v),left-7,y(v)+4)
    }
    if(lo<0&&hi>0)line(left,y(0),right,y(0),'#516682')
    const count=result.atlas?6:width<480?2:4
    for(let j=0;j<=count;j++){
      const v=x[0]+(x.at(-1)-x[0])*j/count
      c.textAlign=j===count?'right':j?'center':'left'
      c.fillText(format(v),plotX(v),height-4)
    }
    line(plotX(x[i]),8,plotX(x[i]),bottom,'#91a5be')
    series.forEach(({values},k)=>{
      c.beginPath();c.lineWidth=2;c.strokeStyle=colors[k]
      c.setLineDash([[],[7,4],[3,4],[10,3,2,3],[]][k])
      values.forEach((v,j)=>c.lineTo(plotX(x[j]),y(v)))
      c.stroke()
      c.fillStyle=colors[k];c.beginPath();c.arc(plotX(x[i]),y(values[i]),4,0,Math.PI*2);c.fill()
      $('expLegend').children[k].lastChild.textContent=format(values[i])
    })
    $('expX').textContent=result.xlabel+' = '+format(x[i])
  }
  function stop(){
    clearTimeout(timer)
    if(worker)worker.terminate()
    if(url)URL.revokeObjectURL(url)
    url=worker=null
  }
  let hexIndex=29
  function drawAddress(){
    const {bits,word,tile,hits,weight,sign}=result.atlas[hexIndex]
    const a=hexIndex>>3,b=hexIndex&7
    cursor.value=bits.split('1').length-1
    $('hexBits').textContent=bits.slice(0,3)+' / '+bits.slice(3)+'   ·   bottom first'
    const fcu=[tile>>4,tile>>2&3,tile&3].join('')
    $('hexTile').textContent='Word '+word+'   →   tile '+fcu+'   ·   sign '+(sign===1?'+1':sign)
    $('hexWeight').textContent='Coefficient '+weight+'   ·   '+hits+' odd '+(hits===1?'hit':'hits')
    ;[...$('hexLines').children].forEach((line,j)=>line.setAttribute('aria-pressed',String(bits[j]==='1')))
    for(let i=0;i<8;i++)for(let j=0;j<8;j++){
      const cell=$('oddGrid').children[8*i+j]
      cell.classList.toggle('marked',(i===a||i===7-a)&&(j===b||j===7-b))
    }
  }
  for(let j=0;j<6;j++){
    const line=element('button','')
    line.setAttribute('aria-label','Solid line '+(j+1)+' from bottom')
    line.onclick=()=>{hexIndex^=1<<(5-j);drawAddress();draw()}
    $('hexLines').append(line)
  }
  for(let i=0;i<8;i++){
    let n=1
    for(let j=0;j<8;j++){
      const cell=element('span',j<=i?n:'')
      if(n%2)cell.className='odd'
      $('oddGrid').append(cell)
      n=n*(i-j)/(j+1)
    }
  }
  function basisPanel(r){
    const dims=r.diagnostics?.dimensions
    $('expBasis').hidden=!dims
    if(!dims)return
    const [parent,means,all]=dims,n=all/132*36
    const parts=[n,parent-n,means-parent,all-means]
    const names=['Parent','Returning detail','Hidden · mean','Hidden · transient']
    $('basisTotal').textContent=all+' total'
    $('basisBar').replaceChildren()
    $('basisKey').replaceChildren()
    parts.forEach((size,i)=>{
      const bar=element('span','')
      bar.style.background=colors[i]
      bar.style.width=(100*size/all)+'%'
      $('basisBar').append(bar)
      const key=element('span',names[i]+' ')
      key.style.color=colors[i]
      key.append(element('strong',size))
      $('basisKey').append(key)
    })
  }
  function show(r,error){
    stop()
    $('expRun').disabled=false
    if(error){$('expStatus').textContent='Run failed · '+error;return}
    result=r
    basisPanel(r)
    $('expAtlas').hidden=!r.atlas
    $('expStatus').textContent=(r.atlas?'Yang Hui triangle · rows 0–7':r.source==='solver'?'Independent solver run':'Saved Python scan · '+r.source)+'   /   '+r.x.length+' samples'
    $('expCSV').disabled=$('expJSON').disabled=false
    $('expStats').replaceChildren(...r.stats.map(([label,value])=>{
      const box=element('div',label);box.append(element('strong',value));return box
    }))
    $('expLegend').replaceChildren(...r.series.map(({name},k)=>{
      const key=element('span',name+' ');key.style.color=colors[k];key.append(element('output',''));return key
    }))
    $('expAxes').textContent=r.ylabel
    $('expFinding').textContent=r.finding
    $('expLimit').textContent=r.limit
    $('expReplay').hidden=r.id!=='circulation'&&!r.replay
    $('expReplay').textContent=r.replay?'Replace session with '+r.label:'Replace session with '+(r.index?'resolved pair':'isolated cell')+' · + current'
    $('expMethod').textContent=r.setup+'   See '+Experiments.tracks[track][2]+' in the source package.'
    const table=document.createElement('table')
    const header=table.insertRow()
    for(const label of [r.xlabel,...r.series.map(s=>s.name)])header.append(element('th',label))
    r.x.forEach((x,i)=>{
      const row=table.insertRow()
      for(const v of [x,...r.series.map(s=>s.values[i])])row.insertCell().textContent=format(v)
    })
    $('expRows').replaceChildren(table)
    cursor.max=r.x.length-1;cursor.value=cursor.max
    if(r.atlas)drawAddress()
    $('expResult').hidden=false
    draw()
  }
  function run(){
    stop()
    result=null
    const index=+options.value,live=index===-1||!!Experiments.get(track,index).run
    const snapshot=index===-1?engine.snapshot():undefined
    $('expRun').textContent=live?'Run again':'Reload'
    $('expCSV').disabled=$('expJSON').disabled=$('expRun').disabled=true
    $('expStatus').textContent=live?'Running solver…':'Loading saved scan…'
    $('expMore').open=false
    $('expResult').hidden=true
    function direct(){
      stop()
      timer=setTimeout(()=>{
        try{show(Experiments.run(track,index,snapshot))}catch(e){show(null,e.message)}
      },20)
    }
    if(!live||!workerCode)return direct()
    try{
      url=URL.createObjectURL(new Blob([workerCode,`
        ;self.onmessage=({data})=>{
          try{self.postMessage({result:Experiments.run(data.id,data.index,data.snapshot)})}
          catch(e){self.postMessage({error:e.message})}
        }`],{type:'text/javascript'}))
      worker=new Worker(url)
      worker.onmessage=({data})=>show(data.result,data.error)
      worker.onerror=e=>{e.preventDefault();direct()}
      worker.postMessage({id:track,index,snapshot})
    }catch{direct()}
  }
  function select(id){
    track=id
    for(const b of $('expTracks').children)b.setAttribute('aria-pressed',String(b.dataset.track===id))
    $('expQuestion').textContent=Experiments.tracks[id][1]
    options.replaceChildren(...entries.filter(e=>e.id===id).map(e=>new Option(e.label,e.index)))
    if(id==='field29')options.add(new Option('Current lab state',-1))
    if(id==='realization'){
      const c=engine.config
      const supported=c.mode==='fine'&&c.count<=2&&c.g===0&&c.omega===0&&c.kappa===1
      const current=new Option(supported?'Current lab state':'Current lab · needs linear fine cell or pair at κ = 1',-1)
      current.disabled=!supported
      options.add(current)
    }
    run()
  }
  Object.entries(Experiments.tracks).forEach(([id,[title]],i)=>{
    const b=element('button',title)
    b.dataset.track=id;b.prepend(element('span',String(i+1).padStart(2,'0')))
    b.onclick=()=>select(id)
    $('expTracks').append(b)
  })
  $('research').onclick=()=>{dialog.showModal();if(options.length&&track!=='realization')run();else select(track)}
  $('expReplay').onclick=()=>{
    const count=result.index?2:1
    dialog.close()
    setRun(false)
    create(result.replay||{mode:'fine',count,seed:'hidden',interface:'resolved'})
    tab(false);setView('orbit')
    traceKey='loops'
    $('traceType').value=traceKey
    landmark(result.replayTime??1)
  }
  function lab(key,page,title){
    $('axialLab').setAttribute('aria-label',title)
    $('axialFrame').title=title
    $('axialLab').showModal()
    const embedded=$(key+'Source')
    if(embedded)$('axialFrame').srcdoc=embedded.content.textContent
    else $('axialFrame').src=page
  }
  $('openAxial').onclick=()=>lab('axial','core31.html','Octahedral core lab')
  $('openTime').onclick=()=>lab('time','time33.html','TIME face lab')
  $('openClassic').onclick=()=>lab('classic','register36.html','Cuo and Zong')
  $('openTriad').onclick=()=>lab('triad','triad35.html','Three neighboring cores')
  $('openSectors').onclick=()=>lab('sectors','sectors34.html','Rotation sectors')
  $('closeAxial').onclick=()=>$('axialLab').close()
  $('axialLab').onclose=()=>{
    $('axialFrame').removeAttribute('srcdoc')
    $('axialFrame').src='about:blank'
  }
  $('expClose').onclick=()=>dialog.close()
  dialog.onclose=stop
  options.onchange=$('expRun').onclick=run
  cursor.oninput=draw
  function scrub(e){
    if(!result)return
    const x=e.clientX-canvas.getBoundingClientRect().left
    const dist=i=>Math.abs(plotX(result.x[i])-x)
    cursor.value=result.x.reduce((a,_,i)=>dist(i)<dist(a)?i:a,0)
    draw()
  }
  canvas.onpointerdown=e=>{canvas.setPointerCapture(e.pointerId);scrub(e)}
  canvas.onpointermove=e=>{if(canvas.hasPointerCapture(e.pointerId))scrub(e)}
  new ResizeObserver(draw).observe(canvas)
  const name=()=> 'gfd-'+track+'-'+result.index
  $('expCSV').onclick=()=>download(name()+'.csv',Experiments.csv(result),'text/csv')
  $('expJSON').onclick=()=>download(name()+'.json',JSON.stringify(result,null,2),'application/json')
})()
