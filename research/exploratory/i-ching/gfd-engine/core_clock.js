/* Independent event sampler and certified digit read. No supplied period or digits. */
const CoreClock=(()=>{
  'use strict'
  const {Engine,S}=typeof module==='undefined'?GFD:require('./engine')
  const lab=typeof module==='undefined'?CoreLab:require('./core_lab')
  function velocity(e){
    // Real diagonal contact terms cancel in the power derivative.
    const [hx,hy]=e.scratch
    e.multiply(e.x,e.y,hx,hy)
    let sum=0
    for(let j=0;j<128;j++)sum+=(j<64?2:-2)*(e.x[j]*hy[j]-e.y[j]*hx[j])
    return sum
  }
  function events(ratio=4,g=0,h=.08,count=17){
    if(![3,4,5].includes(ratio)||![0,1].includes(g)||!(h>=.01&&h<=.1)||!Number.isInteger(count)||count<2||count>40)throw Error('Invalid scan')
    const e=new Engine({seed:'bbp',g}),scale=Math.sqrt(18/(2+ratio*ratio))
    for(let j=0;j<e.length;j++){e.x[j]*=scale;e.y[j]*=scale*ratio/4}
    e.reference=e.measure()
    const initial=lab.contrast(e),samples=[]
    function record(){
      samples.push({time:e.time,d:lab.contrast(e),signal:lab.sample(e,initial),velocity:velocity(e)})
    }
    record()
    e.step(h)
    for(let step=0;step<5000&&samples.length<count;step++){
      const sign=Math.sign(velocity(e)),x=e.x.slice(),y=e.y.slice(),t=e.time
      function advance(dt){e.x.set(x);e.y.set(y);e.time=t;e.step(dt)}
      e.step(h)
      if(!sign||sign*velocity(e)>0)continue
      let lo=0,hi=h
      for(let k=0;k<40;k++){
        const mid=(hi+lo)/2
        advance(mid)
        if(sign*velocity(e)>0)lo=mid
        else hi=mid
      }
      advance((hi+lo)/2);record()
      e.step(h)
    }
    if(samples.length<count)throw Error('Missing extremum')
    return samples
  }
  function discount(samples){
    let lo=0,hi=1
    const p=q=>samples.slice(0,8).reduceRight((a,v)=>v.signal+q*a,0)
    if(samples.length<8||p(0)<=0||p(1)>=0)throw Error('Unbracketed closure')
    for(let j=0;j<54;j++){
      const q=(lo+hi)/2
      if(p(q)>0)lo=q
      else hi=q
    }
    return (lo+hi)/2
  }
  function modPow16(n,m){
    let a=16n,r=1n
    while(n>0){
      if(n%2)r=r*a%m
      a=a*a%m;n=Math.floor(n/2)
    }
    return r%m
  }
  // Return digits after skipping offset hex places. Bound both truncation
  // and the omitted tail before applying the final mask, including negatives.
  function hex(offset=0,length=12){
    if(!Number.isInteger(offset)||offset<0||offset>100000||
       !Number.isInteger(length)||length<1||length>512)throw Error('Invalid digit range')
    const b=lab.selected().taps,guard=80n,bits=BigInt(length*4)
    const scale=1n<<(bits+guard),tail=length+24
    let center=0n,error=0n
    for(let k=0;k<=offset+tail;k++)for(let j=1;j<=8;j++){
      if(!b[j-1])continue
      const m=BigInt(k*8+j)
      const num=k<=offset?modPow16(offset-k,m):1n
      const den=k<=offset?m:m<<BigInt(4*(k-offset))
      center+=BigInt(b[j-1])*scale*num/den
      error++
    }
    const weight=BigInt(b.reduce((s,w)=>s+Math.abs(w),0))
    error+=1n+scale*weight/(15n<<BigInt(4*tail))
    const low=(center-error)>>guard
    if(low!==(center+error)>>guard)throw Error('Uncertain last digit')
    return (low&((1n<<bits)-1n)).toString(16).padStart(length,'0').toUpperCase()
  }
  function walk(){
    // The leading series block and tail bound give 3 < integral < 4.
    const bits=Array.from(hex(0,384),c=>parseInt(c,16).toString(2).padStart(4,'0')).join('')
    const first=Array(64).fill(0),steps=[]
    let a=3,size=0
    for(let i=0;i<bits.length&&size<64;i+=3){
      const digit=parseInt(bits.slice(i,i+3),2),b=(a+digit)%8
      if(!first[8*a+b]){first[8*a+b]=steps.length+1;size++}
      steps.push({a,b,digit,size})
      a=b
    }
    return {first,steps}
  }
  function chain(ports,routing='resolved'){
    if(!Array.isArray(ports)||ports.length!==3||ports.some((p,j)=>!Number.isInteger(p)||p<0||p>3||p===ports[j-1]))
      throw Error('Expected three ports without backtracking')
    // Research-only cluster. Rebuild the sparse solver on four sites without
    // changing the lab snapshot format or the list of replayable geometries.
    const e=new Engine({seed:'transfer',interface:routing})
    const [a,b,c]=ports,sites=[[0,0,0]]
    ports.forEach((p,i)=>sites.push(sites[i].map((x,k)=>x+(i===1?-1:1)*S[p][k])))
    e.cells={sites,bonds:[[0,1,a],[2,1,b],[2,3,c]]}
    e.length=4*e.stride;e.pairs=[]
    e.x=new Float64Array(e.length);e.y=new Float64Array(e.length)
    e.build();e.prepare()
    const norm=Math.sqrt(e.measure().norm)
    for(let j=0;j<e.length;j++)e.x[j]/=norm
    const samples=[]
    for(let i=0;i<=160;i++){
      if(i)e.step(.05)
      let x=0,y=0
      for(let f=0;f<4;f++)for(let u=0;u<4;u++){
        const k=3*e.stride+20*f+u,w=(u===f?3:1)/Math.sqrt(96)
        x+=w*(e.x[k]-e.x[k+64])
        y+=w*(e.y[k]-e.y[k+64])
      }
      samples.push({x,y})
    }
    if(Math.abs(e.measure().norm-1)>1e-10)throw Error('Chain norm drift')
    return samples
  }
  return {events,discount,hex,walk,chain}
})()
if(typeof module!=='undefined')module.exports=CoreClock
