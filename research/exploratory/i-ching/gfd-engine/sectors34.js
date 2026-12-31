// Positive means z(Ri)=ζ z(i). Rotation includes cell positions.
const Sectors34=(()=>{
  'use strict'
  const node=typeof module!=='undefined'
  const core=node?require('./core31'):Core31
  const time=node?require('./time33'):Time33
  const p=[0,3,1,2],R=i=>16*p[i>>4]+4*p[i>>2&3]+p[i&3]
  function orbits(n,rotate){
    const result=[]
    for(let i=0;i<n;i++){
      const j=rotate(i),k=rotate(j)
      if(rotate(k)!==i)throw Error('Expected order three')
      if(i===j)result.push([i])
      else if(i<j&&i<k)result.push([i,j,k])
    }
    return result
  }
  const triples=orbits(64,R),axes=[[128,130,129],[131,133,132]]
  const cell=triples.concat(triples.map(a=>a.map(i=>i+64)),axes)
  function globalOrbits(e){
    const loc=e.cells.sites.map(([x,y,z])=>e.cells.sites.findIndex(a=>a[0]===y&&a[1]===z&&a[2]===x))
    if(loc.includes(-1)||e.stride!==134)throw Error('Need a rotationally closed six-axis cluster')
    const perm=[]
    for(const o of cell)o.forEach((i,k)=>perm[i]=o[(k+1)%o.length])
    return orbits(e.length,i=>134*loc[Math.floor(i/134)]+perm[i%134])
  }
  function powers(e,groups=cell,offset=0){
    const out=[0,0,0],{x,y}=e,h=Math.sqrt(3)/2
    for(const o of groups){
      const a=o[0]+offset
      if(o.length===1){out[0]+=x[a]**2+y[a]**2;continue}
      const b=o[1]+offset,c=o[2]+offset
      const dx=x[a]-.5*(x[b]+x[c]),dy=y[a]-.5*(y[b]+y[c])
      const u=h*(y[b]-y[c]),v=h*(x[c]-x[b])
      out[0]+=((x[a]+x[b]+x[c])**2+(y[a]+y[b]+y[c])**2)/3
      out[1]+=((dx+u)**2+(dy+v)**2)/3
      out[2]+=((dx-u)**2+(dy-v)**2)/3
    }
    return out
  }
  const modes={zero:[1,0,0],plus:[0,1,0],minus:[0,0,1],single:[1,1,1],dual:[1,1,0]}
  function start({mode='plus',tile=6,count=1,g=1,amp=.75,model='corner',mask=15}={}){
    if(!Object.hasOwn(modes,mode)||!Number.isInteger(tile)||tile<1||tile>63)throw Error('Invalid launch')
    const e=core.launch(tile,count,g,model)
    e.x.fill(0)
    const [a,b,c]=modes[mode],r=amp/Math.hypot(a,b,c)
    for(const [j,i] of [tile,R(tile),R(R(tile))].entries()){
      e.x[i]=r*(a+(j?-.5:1)*(b+c))/Math.sqrt(3)
      e.y[i]=r*(b-c)*[0,.5,-.5][j]
    }
    if(mask!==15){
      const {ptr,j,v}=e.H
      for(let i=0;i<e.length;i++)for(let k=ptr[i];k<ptr[i+1];k++){
        const a=i%134,b=j[k]%134
        if((a<128)!==(b<128)&&!(mask&(1<<((Math.min(a,b)>>4)&3))))v[k]=0
      }
    }
    e.reference=e.measure()
    if(!Number.isFinite(e.reference.energy))throw Error('Launch outside capacity')
    return e
  }
  function loopCount(e,index){
    const base=index*134+128
    return time.faces.filter(f=>{
      const j=f.map((a,i)=>e.current(base+a,base+f[(i+1)%3]))
      return Math.min(...j)>1e-8||Math.max(...j)<-1e-8
    }).length
  }
  function scan(config={},steps=400,dt=.02){
    const e=start(config),global=globalOrbits(e),norm=e.reference.norm,rows=[]
    const counts=Array(e.cells.sites.length).fill(0)
    let hits=0,peakIndex=0
    for(let n=0;n<=steps;n++){
      if(n)e.step(dt)
      const r=time.read(e)
      const frac=x=>x.map(a=>a/norm)
      const [fixed,plus,minus]=frac(powers(e,global))
      const [a0,ap,am]=frac(powers(e,triples)),[b0,bp,bm]=frac(powers(e,triples,64))
      const [o0,op,om]=frac(powers(e,axes))
      const J=e.current(128,129)
      const outside=1-a0-ap-am-b0-bp-bm-o0-op-om
      const phase={}
      for(let k=0;k<3;k++){
        phase['x'+k]=e.x[128+k];phase['y'+k]=e.y[128+k]
        phase['flow'+k]=e.current(128+k,128+(k+1)%3)
      }
      const row={...r,...phase,fixed,plus,minus,a0,ap,am,b0,bp,bm,o0,op,om,J,outside}
      for(let i=0;i<counts.length;i++){
        row['loops'+i]=i?loopCount(e,i):r.loops
        if(n&&row['loops'+i])counts[i]++
      }
      if(n&&r.loops)hits++
      rows.push(row)
      if(r.peak>rows[peakIndex].peak)peakIndex=n
    }
    return {norm,energy:e.reference.energy,rows,hits,peakIndex,counts}
  }
  return {R,orbits,triples,cell,axes,globalOrbits,powers,start,scan,loopCount,modes}
})()
if(typeof module!=='undefined')module.exports=Sectors34
