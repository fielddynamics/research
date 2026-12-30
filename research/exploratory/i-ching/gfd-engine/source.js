/* Native controls for a possible scalar source. Only the initial amplitudes
   and the observables vary. The actual stepper in engine.js is unchanged. */
const SourceStudy=(()=>{
  'use strict'
  const node=typeof module!=='undefined'
  const api=node?require('./engine'):GFD
  const {Engine,dot}=api
  const mass=node?require('./mass'):Mass
  const rows=(node?require('./circulation'):Circulation).pascal()
  const arr=(n,fn)=>Array.from({length:n},(_,i)=>fn(i))
  const chirality=rows.reduce((a,r)=>{a[r.tile]=r.sign;return a},[])
  function fresh(e){
    e.time=0;e.reference=e.measure();e.initial=e.snapshot()
    return e
  }
  // rho parametrizes a particular meridian in the degenerate space.
  // rho=0 is normalized X, +/-1 give opposite persistent orientations.
  function vortex(rho=1,opts={}){
    if(!Number.isFinite(rho)||Math.abs(rho)>1)throw Error('Choose a handedness from −1 to 1')
    const e=new Engine({...opts,mode:'fine',seed:'whirl'})
    const x=Math.sqrt(1+Math.sqrt(1-rho*rho)),y=rho/x
    for(let j=0;j<132;j++){e.x[j]*=x;e.y[j]*=y}
    return fresh(e)
  }
  const cache=new Map()
  function ground(law='resolved'){
    if(!cache.has(law)){
      const e=mass.periodic(law),q=mass.ground(e)
      const sigma=[0,0,0,0]
      for(const [i,j] of e.pairs)sigma[2*Math.floor(i/132)+(i%132>>6)]+=q.u[i]**2+q.u[j]**2
      cache.set(law,{...q,sigma,b:mass.curvature(e,q)})
    }
    return cache.get(law)
  }
  function readVortex(rho,t=1){
    const e=vortex(rho),m=e.reference,q=ground(),u=q.u.subarray(0,132)
    const ports=arr(4,port=>{
      const pair=vortex(rho,{count:2,port})
      pair.step(t)
      return pair.measure().cells[1]
    })
    const sideMean=(ports[1]+ports[2]+ports[3])/3
    const variance=ports.slice(1).reduce((a,p)=>a+(p-sideMean)**2/3,0)
    const density=e.x.map((x,i)=>x*x+e.y[i]*e.y[i])
    return {rho,energy:m.energy,current:e.ring(0,1,0),ports,sideMean,variance,
      intensity:dot(u,density)**2/q.b,field:(dot(u,e.x)**2+dot(u,e.y)**2)/q.b,
      excess:vortex(rho,{g:1}).reference.energy-m.energy}
  }
  function project(e,n){
    if(e.length!==132||![1,4,16,64].includes(n))throw Error('Choose 1, 4, 16 or 64 groups per chamber')
    const z=new Engine({seed:'origin',g:e.config.g,omega:e.config.omega})
    z.x.set(e.x);z.y.set(e.y)
    const width=64/n
    for(let i=0;i<128;i+=width)for(const a of [z.x,z.y]){
      let c=0
      for(let j=i;j<i+width;j++)c+=a[j]
      a.fill(c/width,i,i+width)
    }
    const raw=e.measure(),m=z.measure()
    return {n,energy:raw.energy,power:raw.norm,visible:m.norm,projected:m.energy,omitted:raw.norm-m.norm}
  }
  function hidden(g=1){
    return [1,-1].map(sign=>{
      const e=new Engine({seed:'origin',g})
      e.x.fill(0);e.x.fill(.25,4,8);e.x.fill(.25,52,56)
      e.y.set(chirality.map(c=>sign*c*.25))
      fresh(e)
      return arr(81,j=>{
        if(j)e.step(.0025)
        const avg=a=>(a[4]+a[5]+a[6]+a[7])/2
        return {time:j/400,power:avg(e.x)**2+avg(e.y)**2}
      })
    })
  }
  function pump(law,g,m,odd,eps=0,phase=0){
    const e=mass.periodic(law,1,g),{u}=ground(law)
    if(!(odd>=0&&odd<=1&&m>=0&&m<=.6))throw Error('Out of range')
    const a=m*(Math.sqrt(1-odd)-Math.sqrt(odd)),b=m*(Math.sqrt(1-odd)+Math.sqrt(odd))
    for(let j=0;j<264;j++){
      e.x[j]=eps*Math.cos(phase)*u[j]+(j<128?(j<64?a:b)*chirality[j%64]:0)
      e.y[j]=eps*Math.sin(phase)*u[j]
    }
    return fresh(e)
  }
  function differential({law='resolved',g=1,m=Math.sqrt(1/8),odd=.5,eps=.0001,phase=0,duration=1,steps=40}={}){
    if(!(eps>0&&eps<=.01&&duration>0&&duration<=3&&Number.isInteger(steps)&&steps>=4&&steps<=200))throw Error('Invalid probe')
    const {u,E,sigma}=ground(law)
    const e=pump(law,g,m,odd),plus=pump(law,g,m,odd,eps,phase),minus=pump(law,g,m,odd,-eps,phase)
    return arr(steps+1,k=>{
      if(k)for(const z of [e,plus,minus])z.step(duration/steps)
      const x=plus.x.map((v,i)=>(v-minus.x[i])/(2*eps)),y=plus.y.map((v,i)=>(v-minus.y[i])/(2*eps))
      const re=dot(u,x),im=dot(u,y),phi=phase-E*e.time
      let shift=0,emitted=0
      for(const [i,j] of e.pairs){
        const r=Math.hypot(e.x[i],e.y[i],e.x[j],e.y[j])/Math.SQRT2
        shift+=g*r/(1-r)*(u[i]**2+u[j]**2)
      }
      emitted=Math.hypot(dot(u,e.x),dot(u,e.y))
      return {t:k*duration/steps,emitted,shift,lag:Math.atan2(re*Math.sin(phi)-im*Math.cos(phi),re*Math.cos(phi)+im*Math.sin(phi)),
        fraction:re*re+im*im,norm:dot(x,x)+dot(y,y),floor:4*g*Math.min(...sigma)*e.reference.norm/24}
    })
  }
  // Uniform interface, first-order probe phase per unit g and time.
  // The signed subspace on site zero is closed in this control.
  function shift(m,D){
    if(!(m>0&&m<=.6&&D>=0&&D<=1))throw Error('Invalid signed amplitudes')
    const {sigma}=ground('uniform'),base=m/(1-m)
    let acc=0
    for(let k=0;k<1024;k++){
      const r=m*Math.sqrt(1+D*Math.cos(2*Math.PI*k/1024))
      acc+=r/(1-r)
    }
    const weight=sigma[0]+sigma[1],mean=acc/1024
    return {m,D,shift:weight*mean,delta:weight*(mean-base),
      quadratic:weight*m*(3*m-1)/(16*(1-m)**3)}
  }
  // Real-space diagnostic. Scalar and vector are Field Origin coordinates.
  // Split the complex vector into radial and transverse components before
  // averaging across a shell, so opposite signs cannot hide radial power.
  function cluster(seed='transfer',g=0,steps=20){
    const e=Number.isInteger(seed)?masked(seed,{count:17,g}):new Engine({count:17,seed,g}),out=[]
    const rms=(a,k)=>Math.sqrt(a/k)
    for(let j=0;j<=steps;j++){
      if(j)e.step(1/steps)
      const m=e.measure(),cells=e.cells.sites.map((pos,i)=>{
        const k=i*132+128,r=Math.hypot(...pos)
        const axis=pos.map(x=>r?x/r:0)
        const x=e.x.slice(k+1,k+4),y=e.y.slice(k+1,k+4)
        const px=dot(x,axis),py=dot(y,axis)
        const tx=x.map((v,i)=>v-axis[i]*px),ty=y.map((v,i)=>v-axis[i]*py)
        return {pos,scalar:Math.hypot(e.x[k],e.y[k]),sr:e.x[k],si:e.y[k],px,py,radial:Math.hypot(px,py),
          transverse:Math.hypot(...tx,...ty),x:Array.from(x),y:Array.from(y),power:m.cells[i]/m.norm}
      })
      const shell=cells.slice(5)
      const metric=key=>rms(shell.reduce((n,c)=>n+c[key]**2,0),12)
      const avg=key=>shell.reduce((n,c)=>n+c[key],0)/12
      out.push({t:j/steps,cells,sr:avg('sr'),si:avg('si'),pr:avg('px'),pi:avg('py'),
        scalarMean:Math.hypot(avg('sr'),avg('si')),radialMean:Math.hypot(avg('px'),avg('py')),radial:metric('radial'),transverse:metric('transverse'),
        scalar:metric('scalar'),maxScalar:Math.max(...cells.map(c=>c.scalar)),
        outer:shell.reduce((s,r)=>s+r.power,0)})
    }
    return out
  }
  const king='77 00 42 21 72 27 20 02 73 67 70 07 57 75 10 04 46 31 60 03 45 51 01 40 47 71 41 36 22 55 16 34 17 74 05 50 53 65 12 24 61 43 76 37 06 30 26 32 56 35 44 11 13 64 54 15 33 66 23 62 63 14 52 25'.split(' ').map(s=>parseInt(s,8))
  const gates={
    identity:i=>i,complement:i=>63-i,swap:i=>((i&7)<<3)+(i>>3),
    reversal:i=>parseInt(rows[i].bits.split('').reverse().join(''),2),
    nuclear:i=>parseInt(rows[i].bits.slice(1,4)+rows[i].bits.slice(2,5),2),
    binary:i=>(i+1)%64,king:i=>king[(king.indexOf(i)+1)%64],
    ...Object.fromEntries(arr(6,j=>['line'+(j+1),i=>i^(32>>j)]))
  }
  function gate(name){
    if(!Object.hasOwn(gates,name))throw Error('Unknown transformation')
    const map=arr(64,gates[name]),e=new Engine({seed:'origin'})
    e.x.fill(0)
    rows.forEach(({sign},i)=>{e.x[64+rows[map[i]].tile]+=sign})
    const power=dot(e.x,e.x),profile=rows.map(r=>e.x[64+r.tile])
    const u=ground().u.slice(0,132)
    const step=map.reduce((n,j,i)=>n+Number(e.weight(64+rows[i].tile,64+rows[j].tile)!==0&&i!==j),0)
    return {name,profile,map,power,distinct:new Set(map).size,step,
      parent:power?project(e,16).visible/power:null,
      signed:power?e.measure().signed/power:null,
      overlap:power?dot(u,e.x)**2/power:null}
  }
  function mark(index){
    if(!Number.isInteger(index)||index<0||index>7)throw Error('Invalid mark')
    const swap=(a,b)=>a&&b&&a!==b&&index&&![a,b,a^b].includes(index)
    const visited=new Set()
    let fixed=0,dim=0,shellDim=0,shellTrace=0,overlap=0
    for(let i=0;i<64;i++){
      const a=i>>3,b=i&7,c=a^b,flip=swap(a,b)
      overlap+=rows[i].sign*rows[flip?8*b+a:i].sign
      if(visited.has(i))continue
      const orbit=[i,8*b+c,8*c+a]
      for(const k of orbit)visited.add(k)
      dim++
      const invariant=orbit.includes(flip?8*b+a:i)
      if(invariant)fixed++
      if(rows[i].sign){shellDim++;if(invariant)shellTrace++}
    }
    return {index,dim:dim-1,even:(dim+fixed)/2-1,trace:fixed-1,
      shellDim,shellTrace,overlap:overlap/24}
  }
  // A mask is an active relabelling of all 64 inputs before evolution.
  // It is never an update rule in the Hamiltonian.
  function masked(mask,opts={}){
    if(!Number.isInteger(mask)||mask<0||mask>63)throw Error('Use a six-bit mask')
    const e=new Engine({...opts,mode:'fine',seed:'origin'})
    e.x.fill(0)
    rows.forEach((r,i)=>{e.x[64+rows[i^mask].tile]=r.sign/Math.sqrt(24)})
    return fresh(e)
  }
  function maskRead(mask,law='resolved'){
    const e=masked(mask),u=ground(law).u
    const x=e.x.slice(),[a,b,c,d]=e.scratch
    e.multiply(x,e.y,a,b);e.multiply(a,b,c,d)
    const curvature=-c[128],initial=project(e,16).visible
    const gamma=dot(x,u)*(u[128]<0?-1:1)
    e.step(1)
    return {...rows[mask],mask,gamma,initial,curvature,origin:Math.hypot(e.x[128],e.y[128]),
      parent:project(e,16).visible,power:e.reference.norm,energy:e.reference.energy}
  }
  function atlas(law='resolved'){return arr(64,i=>maskRead(i,law))}
  return {masked,maskRead,atlas,cluster,gate,gates,mark,vortex,readVortex,project,hidden,ground,pump,differential,shift}
})()
if(typeof module!=='undefined')module.exports=SourceStudy
