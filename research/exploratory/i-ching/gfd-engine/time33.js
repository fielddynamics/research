// Passive diagnostics of the resolved field. No rate is fed back into step().
const Time33=(()=>{
  'use strict'
  const node=typeof module!=='undefined'
  const core=node?require('./core31'):Core31
  const o=node?require('./observe31'):Observe31
  const w=node?require('./walk32'):Walk32
  const clocks=node?require('./lapse33'):Lapse33
  // Outward orientation, in +X,+Y,+Z,-X,-Y,-Z order.
  const faces=Array.from({length:8},(_,i)=>{
    const f=[0,1,2].map(j=>j+3*((i>>j)&1))
    return [1,2,4,7].includes(i)?f.reverse():f
  })
  function start({tile=6,amp=.75,model='corner',mask=15,g=1}={}){
    const e=core.launch(tile,1,g,model)
    e.x[tile]=amp
    const {ptr,j,v}=e.H
    for(let i=0;i<e.length;i++)for(let k=ptr[i];k<ptr[i+1];k++){
      const a=Math.min(i,j[k])
      if(a<128&&Math.max(i,j[k])>=128&&!(mask&(1<<((a>>4)&3))))v[k]=0
    }
    return e
  }
  function read(e){
    const {x,y}=e,J=w.currents(e)
    let peak=0,loops=0,re=0,im=0,received=0,coreFlux=0
    for(const f of faces){
      const v=f.map((i,k)=>e.current(128+i,128+f[(k+1)%3]))
      const m=Math.min(...v),M=Math.max(...v)
      if(m>1e-8||M< -1e-8){loops++;peak=Math.max(peak,m,-M)}
    }
    for(let i=0;i<64;i++){
      const j=i+64
      received+=x[j]**2+y[j]**2
      for(let k=128;k<134;k++)coreFlux+=e.current(k,j)
      if(i<16){re+=x[i]*x[j]+y[i]*y[j];im+=x[i]*y[j]-y[i]*x[j]}
    }
    return {t:e.time,loops,peak,cycle:Math.hypot(...o.split(J).cycle),signed:w.signed(J),
      re,im,received,coreFlux,...clocks.read(e),...Object.fromEntries(J.map((v,i)=>['j'+i,v]))}
  }
  function scan(config){
    const e=start(config),rows=[read(e)]
    let re=0,im=0,size=0,hits=0,peakIndex=0
    for(let n=1;n<=400;n++){
      e.step(.02)
      const r=read(e)
      re+=r.re;im+=r.im;size+=Math.hypot(r.re,r.im)
      if(r.loops)hits++
      if(r.peak>rows[peakIndex].peak)peakIndex=n
      rows.push(r)
    }
    return {rows,lock:size>1e-10?Math.hypot(re,im)/size:null,hits,peakIndex}
  }
  function csv(rows){return [Object.keys(rows[0]).join(','),...rows.map(r=>Object.values(r).join(','))].join('\n')+'\n'}
  return {faces,scan,csv,start,read,bonds:o.bonds}
})()
if(typeof module!=='undefined')module.exports=Time33
