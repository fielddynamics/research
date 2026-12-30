/* One ordered cell interface. Rows and columns follow the solver's port order. */
const InterfaceView=(()=>{
  'use strict'
  const ink='#eaf6ff',muted='#a3b7cd',teal='#58e0ed',amber='#ffac58',zero='#1a2b3b'
  let table=null,bounds=null

  function build(e,index){
    const [a,b,port]=e.cells.bonds[index]
    const ids=(side,cell)=>e.local.ports[side][port].flat().map(id=>id+e.stride*cell)
    const rows=ids(0,a),cols=ids(1,b)
    const weights=e.portWeights(port)
    // W is geometric and stays defined when κ = 0. Use the actual Hamiltonian
    // entries for J, including sparse zeros for pairs with no overlap.
    const links=new Map(e.interfaces[index].map(([i,j,w])=>[i*e.length+j,w]))
    const pairs=rows.map((i,r)=>cols.map((j,c)=>({
      i,j,r,c,weight:weights[r][c],hop:links.get(i*e.length+j)??0
    })))
    const flat=pairs.flat()
    const representative=flat.reduce((best,p)=>p.weight>best.weight?p:best)
    return {e,index,a,b,port,rows,cols,pairs,flat,representative}
  }
  // Δφ = arg(conj(ψᵢ) ψⱼ). Ignore numerical noise at a dark site.
  function phase(e,i,j){
    const floor=1e-10*Math.sqrt(e.reference.norm)
    if(Math.hypot(e.x[i],e.y[i])<floor||Math.hypot(e.x[j],e.y[j])<floor)return null
    const re=e.x[i]*e.x[j]+e.y[i]*e.y[j],im=e.x[i]*e.y[j]-e.y[i]*e.x[j]
    return re||im?Math.atan2(im,re):null
  }
  function pick(x,y){
    if(!bounds)return null
    const {left,top,step,n}=bounds
    const r=Math.floor((y-top)/step),c=Math.floor((x-left)/step)
    if(!(r>=0&&r<n&&c>=0&&c<n))return null
    const {i,j,weight,current}=table.pairs[r][c]
    return {i,j,weight,current,phase:phase(table.e,i,j)}
  }
  function number(v,digits=6){
    if(!v)return '0'
    return Math.abs(v)<.001||Math.abs(v)>=1000?v.toExponential(digits-1):String(+v.toPrecision(digits))
  }
  function signed(v,digits){return (v>0?'+':'')+number(v,digits)}
  function text(g,x,y,s,color=muted,size=12,align='left',mono=false){
    g.fillStyle=color;g.textAlign=align
    g.font=size+'px '+(mono?'ui-monospace, monospace':'system-ui')
    g.fillText(s,x,y)
  }
  function rect(g,x,y,w,h,color){
    g.fillStyle=color;g.fillRect(x,y,w,h)
  }
  function frame(g,x,y,w,h,color,width=1){
    g.strokeStyle=color;g.lineWidth=width;g.strokeRect(x,y,w,h)
  }
  const tile=i=>table.e.local.nodes[i%table.e.stride]
  function address(i,child=true){
    const q=tile(i)
    return 'AB'[q.side]+q.f+q.c+(child&&table.rows.length===16?q.u:'')
  }
  function layout(w,h,n){
    const start=w<690?118:86
    const avail=h-start-55
    const wide=w>=560
    const axis=n===16?41:25
    const side=Math.floor(Math.min(w-axis-(wide?302:24),avail-axis-(wide?0:66)))
    if(side<72)return null
    const step=side/n
    const left=Math.round((w-side-axis-(wide?258:0))/2)+axis
    const top=start+axis+Math.floor((avail-axis-side-(wide?0:66))/2)
    return {left,top,side,step,n,wide,axis}
  }
  function axes(g,focus){
    const {left,top,step,n,side}=bounds
    const refined=n===16,span=side/4
    // The opposite chamber supplies the fourth (base) patch. Build both
    // sets of labels directly from nodes instead of assuming one chamber.
    for(let k=0;k<4;k++){
      const first=k*(n/4),offset=span*(k+.5)
      const row=table.rows[first],col=table.cols[first]
      const x=left-(refined?28:16),y=top-(refined?30:12)
      const hiRow=Math.floor(focus.r*4/n)===k,hiCol=Math.floor(focus.c*4/n)===k
      text(g,x,top+offset,address(row,false),hiRow?ink:muted,11,'center',true)
      text(g,left+offset,y,address(col,false),hiCol?ink:muted,11,'center',true)
    }
    if(refined){
      text(g,left-23,top-29,'→ '+table.b,muted,10,'center')
      text(g,left-23,top-15,'↓ '+table.a,muted,10,'center')
    }
    if(refined)for(let k=0;k<n;k++){
      const offset=step*(k+.5),size=Math.min(11,step*.86)
      text(g,left-9,top+offset,tile(table.rows[k]).u,k===focus.r?ink:muted,size,'center',true)
      text(g,left+offset,top-10,tile(table.cols[k]).u,k===focus.c?ink:muted,size,'center',true)
    }
  }
  function matrix(g,focus,key,limit){
    const {left,top,side,step,n}=bounds,span=side/4
    const inset=step<16?.65:1
    rect(g,left,top,side,side,'#08121c')
    for(const p of table.flat){
      const x=left+p.c*step,y=top+p.r*step,value=p[key],strength=Math.abs(value)/limit
      const box=step-inset*2
      rect(g,x+inset,y+inset,box,box,zero)
      if(strength){
        g.globalAlpha=Math.sqrt(strength)
        rect(g,x+inset,y+inset,box,box,value>0?teal:amber)
        g.globalAlpha=1
      }
      if(n===4&&step>65){
        const digits=step>82?4:2
        text(g,x+step/2,y+step/2,number(value,digits),strength>.25?'#08121c':ink,11,'center',true)
      }
    }
    for(let k=0;k<=4;k++){
      const offset=span*k
      rect(g,left+offset-.6,top,1.2,side,'#6a8095')
      rect(g,left,top+offset-.6,side,1.2,'#6a8095')
    }
    const x=left+focus.c*step,y=top+focus.r*step
    frame(g,left,y,side,step,'#ecf7ff7a')
    frame(g,x,top,step,side,'#ecf7ff7a')
    frame(g,x+1,y+1,step-2,step-2,'#061220',3)
    frame(g,x+.6,y+.6,step-1.2,step-1.2,ink,1.6)
    axes(g,focus)
  }
  function scale(g,x,y,w,limit,flow){
    // Match the square-root transfer function of the matrix on a linear axis.
    const grad=g.createLinearGradient(x,y,x+w,y)
    for(let k=0;k<=32;k++){
      const v=flow?k/16-1:k/32
      const alpha=Math.round(255*Math.sqrt(Math.abs(v))).toString(16).padStart(2,'0')
      grad.addColorStop(k/32,(v<0?amber:teal)+alpha)
    }
    rect(g,x,y,w,7,zero)
    rect(g,x,y,w,7,grad)
    text(g,x,y+20,flow?number(-limit,3):'0',flow?amber:muted,11)
    if(flow)text(g,x+w/2,y+20,'0',muted,11,'center')
    text(g,x+w,y+20,flow?signed(limit,3):number(limit,3),teal,11,'right')
  }
  function details(g,p,key,limit,total,automatic,w){
    const {a,b,port,e}=table
    const {left,top,wide,side,axis}=bounds
    const flow=key==='current'
    const angle=phase(e,p.i,p.j)
    const delta=angle==null?'—':(angle*180/Math.PI).toFixed(1)+'°'
    const source='Cell '+a+' · '+address(p.i),target='Cell '+b+' · '+address(p.j)
    const sign=p.current===0?ink:p.current>0?teal:amber
    if(!wide){
      const y=top+side+16
      text(g,w/2,y,source+'    →    '+target,ink,12,'center')
      text(g,w/2,y+18,'W '+number(p.weight,4)+'    J '+signed(p.current,4)+'    Δφ '+delta,muted,11,'center',true)
      const len=Math.min(132,w*.33)
      scale(g,(w-len)/2,y+30,len,limit,flow)
      return
    }
    const x=left+side+38,width=215
    const line=Math.min(34,(side+axis-26)/8)
    const y=top+(side-axis)/2-4*line
    text(g,x,y,'PORT '+port+'   /   '+(automatic?'MAX WEIGHT':'TILE PAIR'),teal,11)
    text(g,x,y+line,source+'   →   '+target,ink,14)
    const field=(k,label,value,color=ink)=>{
      text(g,x,y+k*line,label,muted,12)
      text(g,x+width,y+k*line,value,color,12,'right',true)
    }
    rect(g,x,y+line*1.62,width,1,'#263b50')
    field(2.3,'Weight  W',number(p.weight))
    field(3.3,'Current  J',signed(p.current),sign)
    field(4.3,'Phase  φⱼ − φᵢ',delta)
    field(5.3,'Net  '+a+' → '+b,signed(total))
    rect(g,x,y+line*5.97,width,1,'#263b50')
    text(g,x,y+6.7*line,flow?'Signed current':'Overlap weight',ink,12)
    scale(g,x,y+7.18*line,width,limit,flow)
  }
  function draw(canvas,e,view,index,key){
    const {width:w,height:h}=canvas.getBoundingClientRect()
    const dpi=Math.min(2,globalThis.devicePixelRatio||1)
    if(canvas.width!==Math.round(w*dpi)||canvas.height!==Math.round(h*dpi)){
      canvas.width=Math.round(w*dpi);canvas.height=Math.round(h*dpi)
    }
    const g=canvas.getContext('2d')
    g.setTransform(dpi,0,0,dpi,0,0);g.clearRect(0,0,w,h)
    bounds=null
    if(!e.cells.bonds[index]){table=null;return}
    if(table?.e!==e||table.index!==index)table=build(e,index)
    bounds=layout(w,h,table.rows.length)
    if(!bounds)return
    const match=hit=>hit&&table.flat.find(p=>p.i===hit.i&&p.j===hit.j)
    const focus=match(view.interfaceHover)||match(view.interfaceSelection)
    const p=focus||table.representative
    // A symmetric live scale keeps both signs comparable. Do not expand
    // floating-point residuals in nominally dark interfaces to full scale.
    let limit=key==='current'?1e-12*e.reference.norm:0,total=0
    for(const pair of table.flat){
      pair.current=e.current(pair.i,pair.j,pair.hop)
      total+=pair.current
      limit=Math.max(limit,Math.abs(pair[key]))
    }
    g.save();g.textBaseline='middle'
    matrix(g,p,key,limit)
    details(g,p,key,limit,total,!focus,w)
    g.restore()
  }
  return {draw,pick}
})()
if(typeof module!=='undefined')module.exports=InterfaceView
