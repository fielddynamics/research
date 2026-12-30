/* Event measurements in the existing resolved GFD solver. This module does
   not load target digits or use the BBP preset as a clock. */
const NativeFlow=(()=>{
  'use strict'
  const {Engine}=typeof module==='undefined'?GFD:require('./engine')
  const {pascal}=typeof module==='undefined'?Circulation:require('./circulation')
  const rows=pascal(),indices=Array.from({length:8},(_,i)=>i)
  const sign=rows.map(v=>v.sign)
  const table=indices.map(a=>indices.map(d=>sign[8*a+((a+d)%8)]))
  const sum=a=>a.reduce((s,x)=>s+x,0)
  const dot=(a,b)=>sum(a.map((x,k)=>x*b[k]))
  function shell(){
    // Verify the two-column reduction against every slot, including origins.
    const e=new Engine({seed:'transfer'})
    const b=e.x.slice(),a=new Float64Array(e.length)
    a.set(b.subarray(64,128))
    const [ha,hb]=e.scratch
    e.multiply(a,b,ha,hb)
    const j=a.findIndex(x=>x!==0)
    const diagonal=ha[j]/a[j],coupling=hb[j]/a[j]
    if(j<0||!coupling||b.some((x,k)=>ha[k]!==diagonal*a[k]+coupling*x||
      hb[k]!==coupling*a[k]+diagonal*x))throw Error('Signed shell is not closed')
    if(rows.some(r=>2*b[64+r.tile]!==r.sign))throw Error('Pascal mismatch')
    return {diagonal,coupling,rate:2*Math.abs(coupling)}
  }
  // On the verified reduction the normalized imbalance obeys D''=-D
  // in scaled time. Locate the first positive zero of its velocity by
  // fixed-point Taylor recurrence. All arithmetic in the bracket is integer.
  function root(count){
    if(!Number.isSafeInteger(count)||count<1||count>512)throw Error('Use 1–512 octal places')
    const mode=shell(),places=3*count
    for(let guard=40;guard<=160;guard+=40){
      const bits=BigInt(places+guard),S=1n<<bits
      function velocity(x){
        const square=x*x
        let t=x,y=x
        for(let j=1n;;j++){
          t=(t*square)/((2n*j)*(2n*j+1n)<<2n*bits)
          y+=j%2n?-t:t
          if(!t){
            // From term 2 onward, each factor is at most 16/20.
            // Each floored term loses <5 units, omitted tail included.
            const err=5n*(j+1n)
            return y>err?1:y< -err?-1:0
          }
        }
      }
      let lo=2n*S,hi=4n*S
      if(velocity(lo)!==1||velocity(hi)!==-1)throw Error('Unbracketed crossing')
      const shift=BigInt(guard)
      while((lo>>shift)!==(hi>>shift)){
        const mid=(lo+hi)>>1n
        const side=velocity(mid)
        if(!side)break
        if(side===1)lo=mid
        else hi=mid
      }
      if((lo>>shift)===(hi>>shift)){
        const oct=(lo>>shift).toString(8)
        return {...mode,integer:Number(oct[0]),digits:oct.slice(1),
          lower:String(lo),upper:String(hi),bits:Number(bits)}
      }
    }
    throw Error('No common certified prefix at this precision')
  }
  function decode(clock){
    const seen=new Set(),lights=new Set([clock.integer]),cycles=[]
    let a=clock.integer
    const steps=[...clock.digits].map((c,j)=>{
      const digit=Number(c),b=(a+digit)%8,idx=8*a+b
      seen.add(idx);lights.add(b)
      if(lights.size===8){cycles.push(j+1);lights.clear()}
      const step={n:j+1,digit,a,b,size:seen.size,word:rows[idx].word,sign:sign[idx]}
      a=b
      return step
    })
    return {steps,cycles,closure:steps.find(q=>q.size===64)?.n??null}
  }
  function inspect(g){
    // x is top, y middle, z bottom. Difference between top-bit effects
    // when the bottom bit changes at fixed middle-bit value.
    const delta=[0,2].map(i=>-g[i]+g[i+1]+g[i+4]-g[i+5])
    const xy=g[3]-g[2]-g[1]+g[0],yz=g[6]-g[4]-g[2]+g[0]
    return {delta,xy,yz,weights:table.map(row=>dot(row,g))}
  }
  function measure(e){
    const p=new Array(64),g=Array(8).fill(0)
    let difference=0
    for(let i=0;i<64;i++){
      const k=rows[i].tile,u=e.x[k]**2+e.y[k]**2,v=e.x[k+64]**2+e.y[k+64]**2
      difference+=u-v
      p[i]=u+v
      g[((i&7)-(i>>3)+8)%8]+=p[i]
    }
    const total=sum(g)
    if(total<1e-14)throw Error('No tile power in the observed cell')
    for(let d=0;d<8;d++)g[d]/=total
    const peak=Math.max(...p),leaders=rows.flatMap((r,i)=>peak-p[i]<1e-9*total?[i]:[])
    return {time:e.time,D:difference/e.reference.norm,tileFraction:total/e.reference.norm,
      g,...inspect(g),leaders,peak:peak/total,
      current:e.ring(0,0,0)-e.ring(0,1,0)}
  }
  function projection(e,derivative=false){
    // Overlap with the two real signed Pascal columns on the source cell.
    // Signed pairs have equal density-dependent diagonal shifts.
    const [hx,hy]=e.scratch
    if(derivative){
      e.multiply(e.x,e.y,hx,hy)
      if(e.config.g)for(const [i,j] of e.pairs){
        if(i>=128)continue
        const r=Math.sqrt((e.x[i]**2+e.y[i]**2+e.x[j]**2+e.y[j]**2)/2)
        const shift=e.config.g*r/(1-r)
        for(const k of [i,j]){hx[k]+=shift*e.x[k];hy[k]+=shift*e.y[k]}
      }
    }
    const terms=[0,64].map(start=>{
      let x=0,y=0,u=0,v=0
      for(const r of rows)if(r.sign){
        const j=start+r.tile
        x+=r.sign*e.x[j];y+=r.sign*e.y[j]
        if(derivative){u+=r.sign*hx[j];v+=r.sign*hy[j]}
      }
      return [(x*x+y*y)/24,2*(x*v-y*u)/24]
    })
    return {power:terms[0][0]+terms[1][0],D:terms[0][0]-terms[1][0],velocity:terms[0][1]-terms[1][1]}
  }
  function speed(e){
    const [hx,hy]=e.scratch
    e.multiply(e.x,e.y,hx,hy)
    let v=0
    for(let i=0;i<128;i++)v+=(i<64?2:-2)*(e.x[i]*hy[i]-e.y[i]*hx[i])
    return v/e.reference.norm
  }
  // Scan without prescribed event spacing. Reuse the left state for refinement.
  function events(config={},count=9,h=.05,read="total"){
    if(!Number.isInteger(count)||count<2||count>64||h<.005||h>.1||!Number.isFinite(h))throw Error('Invalid event search')
    const e=new Engine({seed:'transfer',...config})
    if(e.stride!==132)throw Error('Use resolved cells')
    if(!['total','signed'].includes(read))throw Error('Unknown detector')
    const out=[],s0=projection(e).power
    if(read==='signed'&&s0<1e-12)throw Error('No initial signed power')
    const velocity=()=>read==='signed'?projection(e,true).velocity/s0:speed(e)
    function record(){
      const v=measure(e),q=projection(e)
      out.push({...v,signedPower:q.power/e.reference.norm,signal:read==='signed'?q.D/s0:v.D})
    }
    if(Math.abs(velocity())<1e-13)record()
    let previous=velocity()
    for(let step=0;step<Math.ceil(count*3/h)&&out.length<count;step++){
      const x=e.x.slice(),y=e.y.slice(),t=e.time
      e.step(h)
      const next=velocity()
      if(Math.abs(previous)>1e-11&&previous*next<=0){
        const rightX=e.x.slice(),rightY=e.y.slice(),rightT=e.time
        let lo=0,hi=h
        for(let j=0;j<40;j++){
          const m=(lo+hi)/2
          e.x.set(x);e.y.set(y);e.time=t;e.step(m)
          if(velocity()*previous>0)lo=m
          else hi=m
        }
        record()
        e.x.set(rightX);e.y.set(rightY);e.time=rightT
      }
      previous=next
    }
    if(out.length<count)throw Error('Too few resolved extrema in the observation window')
    return out
  }
  return {shell,root,decode,table,measure,events,inspect,projection}
})()
if(typeof module!=='undefined')module.exports=NativeFlow
