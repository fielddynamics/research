/* Periodic stationary states and their static and dynamical responses.
   The two quadratures are real fields in space, complex Bloch coefficients at k. */
const Collective=(()=>{
  'use strict'
  const node=typeof module!=='undefined'
  const {dot,S,Engine}=node?require('./engine'):GFD
  const mass=node?require('./mass'):Mass
  const n=264,vec=()=>new Float64Array(n),norm=x=>Math.sqrt(dot(x,x))
  function shifted(e,d){
    return {length:n,interfaces:e.interfaces,maxRow:e.maxRow+Math.max(...d),multiply(a,b,r,s){
      e.multiply(a,b,r,s)
      for(let i=0;i<n;i++){
        r[i]+=a[i]*d[i]
        if(s!==r)s[i]+=b[i]*d[i]
      }
    }}
  }
  function terms(e,z){
    const d=vec(),extra=[]
    for(const [i,j] of e.pairs){
      const r=Math.hypot(z[i],z[j])/Math.SQRT2
      if(r>=1)throw Error('Contact at capacity')
      if(!r)continue
      d[i]=d[j]=e.config.g*r/(1-r)
      extra.push([i,j,e.config.g/(2*r*(1-r)**2)])
    }
    return {d,extra}
  }
  function residual(e,z,d,mu){
    const a=vec()
    e.multiply(z,z,a,a)
    for(let i=0;i<n;i++)a[i]+=(d[i]-mu)*z[i]
    return norm(a)/norm(z)
  }
  function state(Q=6,g=1){
    if(!(Q>0&&Q<=16&&g>=0&&g<=2))throw Error('Invalid background')
    const e=mass.periodic('resolved',1,g)
    let q=mass.ground(e)
    for(let j=0;j<80;j++){
      const z=q.u.map(x=>x*Math.sqrt(Q)),{d,extra}=terms(e,z)
      const h=shifted(e,d),res=residual(e,z,d,q.E)
      if(res<1e-12){
        const b=mass.curvature(h,q)
        return {e,z,d,extra,u:q.u,mu:q.E,Q,g,b,res}
      }
      q=mass.ground(h)
    }
    throw Error('Stationary iteration did not converge')
  }
  function signed(a=.25){
    if(!(a>0&&a<=.6))throw Error('Invalid signed amplitude')
    let lo=0,hi=1
    const f=x=>x/(1-x)
    for(let j=0;j<65;j++){
      const b=(lo+hi)/2
      if(7/3-2*b/a+f(a)>3-2*a/b+f(b))lo=b
      else hi=b
    }
    const b=(lo+hi)/2,mu=7/3-2*b/a+f(a)
    const e=mass.periodic('resolved',1,1),z=vec()
    for(const [j,v] of [a,b,-b,-a].entries()){
      const off=132*(j>>1)+64*(j%2)
      for(let l=0;l<64;l++)z[off+l]=v*e.local.nodes[l].chi
    }
    const {d}=terms(e,z),h=shifted(e,d),lab=mass.ground(h)
    return {a,b,mu,Q:dot(z,z),lab:lab.E,res:residual(e,z,d,mu),e,z}
  }
  // Apply H(k) by adding the change from the zero-momentum ports.
  function operator(st,k,axis,amplitude){
    const {e,z,d,mu,extra}=st
    const length=Math.hypot(...axis)
    if(!(length>0&&axis.length===3))throw Error('Invalid direction')
    const ports=e.interfaces.map((edges,f)=>{
      const phase=k*dot(S[f],axis)/length
      return [edges,Math.cos(phase)-1,Math.sin(phase)]
    })
    return (x,y,r,s)=>{
      e.multiply(x,y,r,s)
      for(const [edges,c,h] of ports)for(const [i,j,w] of edges){
        r[i]+=w*(c*x[j]-h*y[j]); s[i]+=w*(c*y[j]+h*x[j])
        r[j]+=w*(c*x[i]+h*y[i]); s[j]+=w*(c*y[i]-h*x[i])
      }
      for(let i=0;i<n;i++){
        r[i]+=(d[i]-mu)*x[i];s[i]+=(d[i]-mu)*y[i]
      }
      if(amplitude)for(const [i,j,w] of extra){
        const a=w*(z[i]*x[i]+z[j]*x[j]),b=w*(z[i]*y[i]+z[j]*y[j])
        r[i]+=a*z[i];r[j]+=a*z[j];s[i]+=b*z[i];s[j]+=b*z[j]
      }
    }
  }
  function solve(op,x,y=vec()){
    const a=vec(),b=vec(),p=x.slice(),q=y.slice(),r=x.slice(),s=y.slice(),u=vec(),v=vec()
    let rr=dot(r,r)+dot(s,s),initial=rr
    for(let j=0;j<540&&rr>initial*1e-23;j++){
      op(p,q,u,v)
      const scale=rr/(dot(p,u)+dot(q,v))
      if(!(scale>0))throw Error('Nonpositive static operator')
      for(let i=0;i<n;i++){
        a[i]+=scale*p[i];b[i]+=scale*q[i];r[i]-=scale*u[i];s[i]-=scale*v[i]
      }
      const next=dot(r,r)+dot(s,s)
      for(let i=0;i<n;i++){
        p[i]=r[i]+(next/rr)*p[i];q[i]=s[i]+(next/rr)*q[i]
      }
      rr=next
    }
    op(a,b,u,v)
    let err=0
    for(let i=0;i<n;i++)err+=(u[i]-x[i])**2+(v[i]-y[i])**2
    if(err>initial*1e-15)throw Error('Static solve residual too large')
    return {a,b,value:dot(a,x)+dot(b,y),err:Math.sqrt(err/initial)}
  }
  function forcing(st,kind){
    if(kind==='power')return st.u
    if(kind!=='pascal')throw Error('Unknown probe')
    // Coefficient of the squared signed B0 tile amplitude in the
    // common part of the nonlinear force on the occupied background.
    const p=vec()
    for(const [i,j,w] of st.extra)if(i>=64&&i<128){
      p[i]=st.z[i]*w;p[j]=st.z[j]*w
    }
    return p
  }
  function response(st,k,axis=[1,0,0],kind='power'){
    if(!(k>=.003&&k<=.6))throw Error('Invalid wave number')
    const s=forcing(st,kind)
    const A=solve(operator(st,k,axis,true),s),B=solve(operator(st,k,axis,false),s)
    return {k,phase:B.value,density:A.value,scaledPhase:k*k*B.value,scaledDensity:k*k*A.value,err:Math.max(A.err,B.err)}
  }
  function limits(st,kind='power'){
    if(!(st.g>0))throw Error('A nonzero contact strength is required')
    const A=operator(st,0,[1,0,0],true),s=forcing(st,kind)
    const compress=solve(A,st.u).value
    return {speed:Math.sqrt(st.b/compress),phaseResidue:dot(st.u,s)**2/st.b,static:solve(A,s).value,compress}
  }
  // Unit complex channel phases. Rows of the alternant use integer exponents
  // (-2,0,1,2), the same coordinates that label the fifth spatial orbit.
  function alternant(phases,g=1){
    if(phases.length!==4||!phases.every(Number.isFinite))throw Error('Four channel angles required')
    let real=0,imag=0
    const powers=[-2,0,1,2]
    function term(index,order,sgn,angle){
      if(index===4){real+=sgn*Math.cos(angle);imag+=sgn*Math.sin(angle);return}
      order.forEach((j,r)=>term(index+1,order.filter(k=>k!==j),r%2?-sgn:sgn,angle+phases[index]*powers[j]))
    }
    term(0,[0,1,2,3],1,0)
    const factor=g*(2+g)/51840
    return {real:imag*factor,imag:-real*factor,size:Math.hypot(real,imag)*factor}
  }
  function channels(phases,{g=1,count=1,steps=25}={}){
    const leading=alternant(phases,g)
    if(!Number.isInteger(steps)||steps<1||steps>200)throw Error('Invalid time grid')
    const e=new Engine({count,seed:'transfer',g})
    for(let j=64;j<128;j++){
      const phi=phases[e.local.nodes[j].c]
      e.y[j]=e.x[j]*Math.sin(phi);e.x[j]*=Math.cos(phi)
    }
    const ref=e.measure()
    const data=Array.from({length:steps+1},(_,i)=>{
      if(i)e.step(1/steps)
      const m=e.measure()
      if(Math.abs(m.norm-ref.norm)>1e-8||Math.abs(m.energy-ref.energy)>1e-8)throw Error('Conservation failure')
      return {t:i/steps,scalar:Math.hypot(e.x[128],e.y[128]),real:e.x[128],imag:e.y[128],energy:m.energy}
    })
    return {data,leading:count===1?leading:null,power:ref.norm,energy:ref.energy}
  }
  function tracePower(){
    return [1,2,3,4,5,6,7,8,9,10,11,12].map(Q=>{
      const st=state(Q)
      return {Q,mu:st.mu,b:st.b,...limits(st)}
    })
  }
  // An actual stationary state provides an independent carrier clock.
  function clock(st,t=1){
    const e=mass.periodic('resolved',1,st.e.config.g)
    e.x.set(st.z);e.y.fill(0)
    e.step(t)
    const re=dot(e.x,st.z)/dot(st.z,st.z),im=dot(e.y,st.z)/dot(st.z,st.z)
    return Math.hypot(re-Math.cos(st.mu*t),im+Math.sin(st.mu*t))
  }
  function critical(){
    const f=k=>161*k**4+2244*k**3-126180*k*k+648000*k-548208
    let l=1.06,r=1.061
    for(let j=0;j<55;j++)if(f((l+r)/2)<0)l=(l+r)/2;else r=(l+r)/2
    return (l+r)/2
  }
  function mask(m,g=1){
    if(!Number.isInteger(m)||m<0||m>=64)throw Error('Use a six-bit mask')
    const e=new Engine({seed:'transfer',g})
    for(let j=64;j<128;j++){
      const {c,u,f}=e.local.nodes[j],k=c^u^f
      const low=4*(c>>1)+2*(u>>1)+(k>>1),upper=4*(c&1)+2*(u&1)+(k&1)
      let b=(low*8+upper)&m
      while(b){e.x[j]*=-1;b&=b-1}
    }
    const {energy,norm:power}=e.measure(),[x,y,z,w]=e.scratch
    e.multiply(e.x,e.y,x,y);e.multiply(x,y,z,w)
    const leading=-z[128]/2
    const digits=[2,1,0].map(i=>2*((m>>(3+i))&1)+((m>>i)&1))
    e.step(1)
    return {m,word:digits.join(''),leading,scalar:Math.hypot(e.x[128],e.y[128]),energy,power}
  }
  function optimum(){
    const a=Math.acos((Math.sqrt(.4)+Math.sqrt(1.2))/2)
    const b=Math.acos((Math.sqrt(.4)-Math.sqrt(1.2))/2)
    return [a,-a,b,-b]
  }
  return {mask,optimum,channels,alternant,tracePower,clock,critical,state,signed,terms,operator,solve,forcing,response,limits}
})()
if(typeof module!=='undefined')module.exports=Collective
