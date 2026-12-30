/* Variational diagnostics. Only the final identification reads the Pascal signs.
   No prescribed return time, target digits, trigonometric table or BBP launch. */
const Action=(()=>{
  'use strict'
  const node=typeof module!=='undefined'
  const {Engine}=node?require('./engine'):GFD
  const rows=(node?require('./circulation'):Circulation).pascal()
  const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0)
  const array=(n,f)=>Array.from({length:n},(_,i)=>f(i))
  const transpose=m=>array(m[0].length,j=>m.map(r=>r[j]))
  const mul=(a,b)=>{
    const t=transpose(b)
    return a.map(r=>t.map(c=>dot(r,c)))
  }
  const mv=(a,b)=>a.map(r=>dot(r,b))
  // Any geodesic B -> A must satisfy X b = 0 and B b = lambda b.
  // Remove all rows' existing pivots before adding a new one.
  function recover(){
    const e=new Engine({seed:'origin'})
    const block=(i,j,n=64)=>array(n,k=>array(64,l=>e.weight(k+i,l+j)))
    const a=block(0,0),b=block(64,64),v=block(0,64),p=block(128,0,4),q=block(128,64,4)
    const vb=mul(v,b)
    let x=q.concat(mul(p,v),mul(a,v).map((r,i)=>r.map((u,j)=>u-vb[i][j])))
    const basis=[],ranks=[]
    for(let k=0;k<=3;k++){
      for(const row of x){
        const r=row.slice()
        for(const [i,s] of basis){
          const c=r[i]
          if(c)for(let j=0;j<64;j++)r[j]-=c*s[j]
        }
        const i=r.reduce((m,u,j)=>Math.abs(u)>Math.abs(r[m])?j:m,0)
        if(Math.abs(r[i])>1e-7)basis.push([i,r.map(u=>u/r[i])])
      }
      ranks.push(basis.length)
      if(k<3)x=mul(x,b)
    }
    if(basis.length!==63)throw Error('No unique launch line')
    const out=array(64,j=>+(!basis.some(([i])=>i===j)))
    for(const [i,r] of basis.reverse())out[i]=-dot(out,r)
    const profile=out.map(t=>Math.round(t)||0)
    if(out.some((u,i)=>Math.abs(u-profile[i])>1e-7))throw Error('Nonintegral profile')
    const size=dot(profile,profile),cross=mv(v,profile),diagonal=dot(mv(b,profile),profile)/size
    const coupling=dot(cross,profile)/size
    for(const [matrix,scale] of [[a,diagonal],[b,diagonal],[v,coupling],[transpose(v),coupling],[p,0],[q,0]])
      if(mv(matrix,profile).some((t,i)=>t!==scale*profile[i]))throw Error('Failed invariance')
    const agreement=Math.abs(rows.reduce((sum,r)=>sum+profile[r.tile]*r.sign,0))
    return {profile,ranks,diagonal,coupling,size,agreement}
  }
  function inspect(e){
    const {g}=e.config,{x,y}=e,m=e.measure(),[a,b]=e.scratch
    // measure leaves Hz in the first scratch pair.
    if(g)for(const [i,j] of e.pairs){
      const r=Math.sqrt((x[i]**2+y[i]**2+x[j]**2+y[j]**2)/2)
      if(r>=1)throw Error('Capacity exceeded')
      const d=g*r/(1-r)
      for(const k of [i,j]){a[k]+=d*x[k];b[k]+=d*y[k]}
    }
    const kinetic=dot(x,a)+dot(y,b),mu=kinetic/m.norm
    let s=0
    for(let i=0;i<x.length;i++)s+=(a[i]-mu*x[i])**2+(b[i]-mu*y[i])**2
    return {...m,mu,speed:Math.sqrt(s/m.norm),lagrangian:kinetic-m.energy}
  }
  // Fixed power numerical energy descent is separate from e.step.
  function relax(g=0){
    const e=new Engine({seed:'origin',g}),trace=[]
    const normalize=()=>{
      const scale=Math.sqrt(6/dot(e.x,e.x))
      for(let j=0;j<e.length;j++)e.x[j]*=scale
    }
    e.x.fill(1);e.x.fill(0,129);e.y.fill(0);normalize()
    for(let i=0;i<=300;i++){
      const m=inspect(e)
      if(i%3===0)trace.push(m)
      if(i===300)break
      for(let j=0;j<e.length;j++)e.x[j]-=e.scratch[0][j]/16
      normalize()
    }
    return {trace,e,last:trace.at(-1)}
  }
  function launch(g,mode){
    const e=new Engine({seed:'origin',g})
    e.x.fill(0);e.y.fill(0)
    e.x.set(mode.profile.map(t=>t*Math.sqrt(6/mode.size)),64)
    e.reference=e.measure();e.initial=e.snapshot()
    return e
  }
  function events(e){
    function slope(){
      const [a,b]=e.scratch
      e.multiply(e.x,e.y,a,b)
      let s=0
      for(let i=0;i<64;i++)s+=e.x[i]*b[i]-e.y[i]*a[i]
      return s
    }
    const times=[]
    let prev=0
    for(let step=0;step<100&&times.length<2;step++){
      const x=e.x.slice(),y=e.y.slice(),t=e.time
      e.step(.04)
      const next=slope()
      if(prev*next<0){
        let lo=0,hi=.04
        for(let j=0;j<42;j++){
          const mid=(lo+hi)/2
          e.x.set(x);e.y.set(y);e.time=t;e.step(mid)
          if(slope()*prev>0)lo=mid
          else hi=mid
        }
        times.push(t+(lo+hi)/2)
        prev=0
        continue
      }
      prev=next
    }
    if(times.length!==2)throw Error('Incomplete exchange')
    return times
  }
  function trip(g=0,n=256,mode=recover()){
    if(!Number.isInteger(n)||n<8||n%4||n>8192)throw Error('Use 8–8192 intervals in multiples of four')
    const [T,end]=events(launch(g,mode)),e=launch(g,mode),start=e.x.slice()
    const trace=[]
    let length=0,action=0,phase=0,fidelity=0,transfer=0
    for(let i=0;i<=n;i++){
      const t=i<=n/2?2*T*i/n:T+(end-T)*(2*i/n-1)
      e.step(t-e.time)
      const m=inspect(e),a=m.power[0]/m.norm,b=m.power[1]/m.norm
      const overlap=(dot(start,e.x)**2+dot(start,e.y)**2)/(m.norm*e.reference.norm)
      if(i===n/2)transfer=a
      if(i===n)fidelity=overlap
      let re=0,im=0
      for(let j=0;j<64;j++){
        re+=e.x[j]*e.x[64+j]+e.y[j]*e.y[64+j]
        im+=e.x[j]*e.y[64+j]-e.y[j]*e.x[64+j]
      }
      trace.push({t,a,b,overlap,re:2*re/m.norm,im:2*im/m.norm,speed:m.speed,L:m.lagrangian,mu:m.mu})
      if(i&&i%2===0){
        const w=(t-trace[i-2].t)/6
        const integral=k=>w*(trace[i][k]+4*trace[i-1][k]+trace[i-2][k])
        length+=integral('speed');action+=integral('L');phase+=integral('mu')
      }
    }
    if(Math.min(transfer,fidelity)<1-1e-9)throw Error('Incomplete transfer or ray return')
    // Complex geometric holonomy. No choice of phase branch is needed.
    const re=dot(start,e.x),im=dot(start,e.y)
    return {g,T,end,length,action,transfer,fidelity,trace,
      get holonomy(){
        const angle=Math.atan2(im,re)+phase
        return [Math.cos(angle),Math.sin(angle)]
      }
    }
  }
  // Evaluate arbitrary real mixtures of the recovered even and odd modes.
  // Determine the common period once from the moving balanced member.
  function family(){
    const mode=recover(),{end}=trip(0,32,mode),e=launch(0,mode)
    return p=>{
      if(!(p>=0&&p<=1))throw Error('Use a power fraction between zero and one')
      const u=Math.sqrt(1-p),v=Math.sqrt(p)
      for(let i=0;i<64;i++){
        const c=Math.sqrt(3/mode.size)*mode.profile[i]
        e.x[i]=c*(u-v);e.x[i+64]=c*(u+v)
      }
      e.time=0;e.y.fill(0)
      const m=inspect(e),length=m.speed*end
      e.step(end/2)
      const swing=Math.abs(e.measure().power[0]-m.power[0])/m.norm
      const moving=p>0&&p<1
      return {p,energy:m.energy,swing:moving?swing:0,length:moving?length:0,
        perSwing:moving?length/swing:null,perSquared:moving?length/swing**2:null}
    }
  }
  // Three successive trigram pairs in each dual route. Construct the
  // chamber-even and chamber-odd return coefficients from H and H².
  function routes(weights=[4,2,1]){
    if(weights.length!==3||!weights.every(Number.isFinite)||!dot(weights,weights))throw Error('Use three nonzero-norm weights')
    const e=new Engine({seed:'origin'}),paths=[],axes=[1,2,4]
    for(const a of axes)for(const b of axes)if(a!==b){
      const path=[a,b,a+b,7-a]
      const addresses=path.slice(1).map((v,i)=>rows[path[i]*8+v])
      const score=sign=>{
        const [h,h2,s,t]=e.scratch
        e.x.fill(0)
        addresses.forEach((r,i)=>{e.x[r.tile]=weights[i];e.x[64+r.tile]=sign*weights[i]})
        e.multiply(e.x,e.y,h,s)
        e.multiply(h,s,h2,t)
        if(Math.abs(dot(e.x,h)-dot(e.x,e.x))+Math.abs(dot(h,h)-18*dot(e.x,e.x))>1e-9)throw Error('Moment mismatch')
        return (dot(h2,h2)-4*dot(h,h2))/dot(e.x,e.x)
      }
      const plus=score(1),minus=score(-1)
      paths.push({name:path.join(''),addresses,constant:(plus+minus)/2,slope:(plus-minus)/2})
    }
    return paths
  }
  return {recover,relax,inspect,trip,family,routes}
})()
if(typeof module!=='undefined')module.exports=Action
