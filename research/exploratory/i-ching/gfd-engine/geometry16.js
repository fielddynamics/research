/* Closure tests. The carrier, Hessians and port currents come from the native
   resolved engine. Spatial geometry below is an effective acoustic description. */
const Geometry16=(()=>{
  'use strict'
  const node=typeof module!=='undefined'
  const c=node?require('./collective'):Collective
  const {Engine,dot,S}=node?require('./engine'):GFD
  const norm=(x,y)=>Math.sqrt(dot(x,x)+dot(y,y))
  const cache=new Map()
  function medium(Q=6){
    if(cache.has(Q))return cache.get(Q)
    const st=c.state(Q),lim=c.limits(st)
    let frozen=0
    for(const port of st.e.interfaces)for(const [i,j,w] of port)frozen-=w*st.u[i]*st.u[j]
    const stiffness=2*Q*st.b,compress=2*Q*lim.compress,speed=Math.sqrt(stiffness/compress)
    const spatial=Math.sqrt(stiffness*compress),lapse=Math.sqrt(spatial)*speed
    const out={Q,st,stiffness,compress,speed,spatial,lapse,frozenSpeed:Math.sqrt(frozen/lim.compress)}
    if(cache.size>64)cache.clear()
    cache.set(Q,out)
    return out
  }
  // Generalized inverse iteration, B v = w² A^(-1) v. All components are
  // retained. The weight uses the A^(-1) inner product.
  function branch(Q,k,axis=[1,0,0]){
    if(!(k>=.01&&k<=.6))throw Error('Choose k between .01 and .6')
    const {st,speed}=medium(Q)
    const A=c.operator(st,k,axis,true),B=c.operator(st,k,axis,false)
    let x=st.u.slice(),y=x.map(()=>0),p=c.solve(A,x,y)
    const initial=p.value
    for(let j=0;j<6;j++){
      const q=c.solve(B,p.a,p.b),scale=norm(q.a,q.b)
      x=q.a.map(v=>v/scale);y=q.b.map(v=>v/scale)
      p=c.solve(A,x,y)
    }
    const r=x.slice(),s=y.slice()
    B(x,y,r,s)
    const w2=(dot(x,r)+dot(y,s))/p.value
    for(let i=0;i<x.length;i++){r[i]-=w2*p.a[i];s[i]-=w2*p.b[i]}
    const residual=norm(r,s)
    if(!(w2>0&&residual<1e-8))throw Error('Acoustic eigenpair did not converge')
    const weight=(dot(st.u,p.a)**2+dot(st.u,p.b)**2)/(p.value*initial)
    return {k,speed,phase:Math.sqrt(w2)/k,omega:Math.sqrt(w2),weight,residual}
  }
  function moment(Q,k){
    const {st}=medium(Q),seed=c.solve(c.operator(st,k,[1,0,0],true),st.u)
    const a=st.u.slice(),b=a.map(()=>0)
    c.operator(st,k,[1,0,0],false)(st.u,b,a,b.slice())
    return {re:seed.a.map(v=>v/(2*Math.sqrt(Q)*seed.value)),im:seed.b.map(v=>v/(2*Math.sqrt(Q)*seed.value)),rms:Math.sqrt(dot(st.u,a)/seed.value)/k}
  }
  // The real-space plane quotient has one native site per integer x.
  // Alternating sublattices send two ports in each axial direction.
  function plane(Q,N,delta){
    if(!Number.isInteger(N)||N<12||N>64||N%2||Math.abs(delta)>.1*Q)throw Error('Invalid plane launch')
    class Ring extends Engine{
      build(){
        const sites=Array.from({length:N},(_,i)=>[i,0,0]),bonds=[]
        for(let i=0;i<N;i+=2)for(let j=0;j<4;j++)bonds.push([i,(i+S[j][0]+N)%N,j])
        this.cells={sites,bonds};this.config.count=N
        this.length=this.stride*N
        this.x=new Float64Array(this.length);this.y=this.x.slice()
        super.build()
      }
    }
    const e=new Ring({seed:'origin',g:1}),k=2*Math.PI/N,seed=moment(Q,k),{st}=medium(Q)
    for(let i=0;i<e.x.length;i++){
      const j=i%264,t=k*Math.floor(i/132)
      e.x[i]=st.z[j]+delta*(Math.cos(t)*seed.re[j]-Math.sin(t)*seed.im[j])
    }
    e.reference=e.measure();e.initial=e.snapshot()
    const signal=()=>4*e.measure().cells.reduce((s,p,i)=>s+p*Math.cos(k*i),0)/N
    return {e,signal}
  }
  function location(h){
    if(!Number.isInteger(h)||h<1||h>65536||(h&(h-1)))throw Error('Use a dyadic refinement')
    const y=[-2*h,0,h,h+1],p=[0,1,2].map(j=>S.reduce((n,s,i)=>n+s[j]*y[i],0))
    return {h,y,p,r:Math.hypot(...p),depth:4*h+1,coefficient:h**3*(3*h+1)*(h+1)/2}
  }
  // Sum the alternating orbit after scaling distances by 8h.
  function orbit(h,k,axis=[1,2,3]){
    const {y}=location(h)
    const q=S.map(v=>-dot(v,axis)*k/(8*h*Math.hypot(...axis)))
    let x=0,z=0
    function expand(i,left,sgn,angle){
      if(i===4){x+=sgn*Math.cos(angle);z+=sgn*Math.sin(angle);return}
      left.forEach((j,r)=>expand(i+1,left.filter(l=>l!==j),r%2?-sgn:sgn,angle+q[i]*y[j]))
    }
    expand(0,[0,1,2,3],1,0)
    return Math.hypot(x,z)
  }
  // Native TIME clock projected onto the six Walsh-phase targets.
  function timeTrace(g=1){
    const e=new Engine({seed:'transfer',g}),f=[29,30,43,46,51,53]
    const V=f.map(m=>e.local.nodes.slice(0,64).map(({chi,c,u,f})=>{
      const k=c^u^f
      let bits=m&((4*(c>>1)+2*(u>>1)+(k>>1))*8+4*(c&1)+2*(u&1)+(k&1))
      let sign=chi
      while(bits){bits&=bits-1;sign=-sign}
      return sign/Math.sqrt(24)
    }))
    function power(v,start){
      return dot(v,e.x.subarray(start,start+64))**2+dot(v,e.y.subarray(start,start+64))**2
    }
    return Array.from({length:41},(_,i)=>{
      if(i)e.step(.05)
      const target=V.map(v=>(power(v,0)+power(v,64))/6)
      return {t:i*.05,target,B:e.measure().power[1]/6}
    })
  }
  // An equal-radius lift on the alternating B support, with one free complex angle.
  function equalRadii({R=.5,theta=0,axis=[1,0,0],g=1}={}){
    if(!(R>0&&R<=.6&&Number.isFinite(theta)&&Math.hypot(...axis)>0))throw Error('Invalid lift')
    const z=S.map(s=>R*dot(s,axis)/(2*Math.hypot(...axis)))
    const e=new Engine({seed:'transfer',g})
    for(let i=64;i<128;i++){
      const {chi,c,u,f}=e.local.nodes[i],k=c^u^f
      if(!chi)continue
      e.x[i]=(z[c]-z[u]+Math.cos(theta)*(z[f]-z[k]))/Math.SQRT2
      e.y[i]=z[c]+z[u]+Math.sin(theta)*(z[f]-z[k])/Math.SQRT2
    }
    const ref=e.measure()
    return Array.from({length:41},(_,i)=>{
      if(i)e.step(.005)
      const r=e.pairs.slice(12).map(([a,b])=>Math.hypot(e.x[a],e.x[b],e.y[a],e.y[b])/Math.SQRT2)
      const m=e.measure()
      if(Math.abs(m.norm-ref.norm)+Math.abs(m.energy-ref.energy)>1e-8)throw Error('Energy or power drift')
      return {t:i*.005,r,min:Math.min(...r),max:Math.max(...r)}
    })
  }
  function flux(R,axis){
    const n=axis.map(v=>v/Math.hypot(...axis)),z=S.map(s=>R*dot(n,s)/2)
    const f=z.map((v,i)=>v*z.reduce((sum,x,j)=>{
      const a=Math.sqrt(2)*Math.hypot(v,x)
      return sum+(i===j?0:a/(1+a))
    },0)/3)
    const v=n.map((_,j)=>S.reduce((s,w,i)=>s+f[i]*w[j]/2,0))
    const along=dot(n,v)
    return {parallel:along/R,transverse:Math.hypot(...v.map((x,j)=>x-along*n[j])),shared:R/(1+R)}
  }
  function beats(Q){
    const {st}=medium(Q),delta=st.d[6]-st.d[70]
    const plus=Math.hypot(4,delta+2/3),minus=Math.hypot(4,delta-2/3)
    return {Q,plus,minus,ratio:plus/minus}
  }
  return {beats,timeTrace,equalRadii,flux,medium,branch,moment,plane,location,orbit}
})()
if(typeof module!=='undefined')module.exports=Geometry16
