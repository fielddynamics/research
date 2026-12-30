/* Finite history of real integration states. Seeking never interpolates the field. */
const Timeline=(()=>{
  const colors=['#52e3f5','#ffac53','#be9bff']
  function values(p,key,ref){
    if(key==='pair')return p.cells.map(v=>100*v/p.norm)
    if(key==='receiverA')return p.receive.slice(0,4)
    if(key==='receiverB')return p.receive.slice(4)
    if(key==='loops')return [p.loops[0],p.loops[1],p.loops[2],p.loops[3]]
    if(key==='sign')return [100*p.signed/p.norm]
    if(key==='flux')return [p.flux.reduce((s,f,i)=>s+(i<4?f:0),0)]
    if(key==='error')return [(p.norm-ref.norm)/ref.norm,(p.energy-ref.energy)/Math.max(1,Math.abs(ref.energy))]
    return p.power.map(q=>q*100/p.norm)
  }
  function names(key,ret){
    if(key==='pair')return ['Cell 0','Cell 1']
    if(['loops','receiverA','receiverB'].includes(key))return ['TIME','Face 1','Face 2','Face 3']
    if(key==='sign')return ['Signed']
    if(key==='flux')return ['From cell 0']
    if(key==='error')return ['Norm','Energy']
    return ['TetA','TetB',ret?'Core + O':'Origin']
  }
  function format(x,key){
    return key==='power'||key==='sign'||key==='pair'?x.toFixed(2)+'%':Math.abs(x)<.0001||key==='error'?x.toExponential(2):x.toFixed(5)
  }
  function draw(canvas,points,key,index,ref){
    if(!points.length)return
    const {width:w,height:h}=canvas.getBoundingClientRect()
    const dpi=Math.min(2,window.devicePixelRatio||1)
    if(canvas.width!==Math.round(w*dpi)||canvas.height!==Math.round(h*dpi)){
      canvas.width=Math.round(w*dpi);canvas.height=Math.round(h*dpi)
    }
    const ctx=canvas.getContext('2d'),a=points[0].time,b=points.at(-1).time
    ctx.setTransform(dpi,0,0,dpi,0,0);ctx.clearRect(0,0,w,h)
    const rows=points.map(p=>values(p,key,ref))
    // Keep roundoff in a symmetry-forbidden signal close to the baseline.
    const max=Math.max(key==='error'?1e-14:1e-9,...rows.flat().map(Math.abs))
    const percent=key==='power'||key==='sign'||key==='pair'
    const high=(key==='power'||key==='pair')?100:max*1.08,low=percent?0:-high
    const x=t=>50+(w-57)*(t-a)/Math.max(1e-15,b-a)
    const y=v=>8+(h-23)*(high-v)/(high-low)
    ctx.textAlign='left';ctx.font='10px system-ui';ctx.fillStyle='#91a6be';ctx.lineWidth=1
    for(const v of [high,(high+low)/2,low]){
      const r=Math.abs(v)
      const label=r<1e-15?'0':r<.01?v.toExponential(0):Number(v.toPrecision(3)).toString()
      ctx.fillText(label+(percent?'%':''),0,y(v)+3)
      ctx.strokeStyle=v===0?'#43566a':'#253341'
      ctx.beginPath();ctx.moveTo(50,y(v));ctx.lineTo(w-7,y(v));ctx.stroke()
    }
    ctx.fillText(a.toFixed(2),46,h-1)
    ctx.textAlign='right';if(b>a)ctx.fillText(b.toFixed(2),w-4,h-1)
    ctx.lineWidth=1.6
    const t=points[index].time
    if(index!==points.length-1){
      ctx.fillStyle='#0c151e77';ctx.fillRect(x(t),0,w,h-12)
      ctx.strokeStyle='#c1d2e7';ctx.beginPath();ctx.moveTo(x(t),0);ctx.lineTo(x(t),h-13);ctx.stroke()
    }
    for(let col=0;col<rows[0].length;col++){
      ctx.fillStyle=ctx.strokeStyle=colors[col]||'#98d878'
      ctx.beginPath()
      for(let i=0;i<points.length;i++)ctx.lineTo(x(points[i].time),y(rows[i][col]))
      ctx.stroke()
      ctx.beginPath();ctx.arc(x(t),y(rows[index][col]),2.9,0,Math.PI*2);ctx.fill()
    }
  }
  function pick(points,x,width){
    const a=points[0].time,b=points.at(-1).time
    const t=a+Math.max(0,Math.min(1,(x-50)/(width-57)))*(b-a)
    let lo=0,hi=points.length-1
    while(lo<hi){
      const mid=(lo+hi)>>1
      if(points[mid].time<t)lo=mid+1
      else hi=mid
    }
    return lo&&t-points[lo-1].time<points[lo].time-t?lo-1:lo
  }
  return {values,names,format,draw,pick}
})()
if(typeof module!=='undefined')module.exports=Timeline
