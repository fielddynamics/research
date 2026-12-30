// Relative equilibria of the full engine. No evolution or rescaling is applied here.
const Closure29=(()=>{
  'use strict'
  const node=typeof module!=='undefined',{Engine,S}=node?require('./engine'):GFD
  function inspect(e){
    const {x,y,length:n}=e,a=new Float64Array(n),b=new Float64Array(n)
    e.multiply(x,y,a,b)
    let q=0,inner=0,imag=0,peak=0
    for(const [i,j] of e.pairs){
      const r=Math.hypot(x[i],y[i],x[j],y[j])/Math.SQRT2
      peak=Math.max(peak,r)
      if(!e.config.g)continue
      if(r>=1)throw Error('Outside contact capacity')
      const f=e.config.g*r/(1-r)
      for(const l of [i,j]){a[l]+=f*x[l];b[l]+=f*y[l]}
    }
    for(let i=0;i<n;i++){
      q+=x[i]*x[i]+y[i]*y[i]
      inner+=x[i]*a[i]+y[i]*b[i]
      imag+=x[i]*b[i]-y[i]*a[i]
    }
    if(!(q>0&&Number.isFinite(q)))throw Error('Need a nonzero finite field')
    const mu=inner/q
    let balance=0,phase=0,empty=0,defect=0
    const local=[]
    for(let i=0;i<n;i++){
      const u=a[i]-mu*x[i],v=b[i]-mu*y[i],r=Math.hypot(x[i],y[i])
      a[i]=u;b[i]=v
      const s=(u*u+v*v)/q
      local.push(s)
      defect+=s
      if(r){
        balance+=((x[i]*v-y[i]*u)/r)**2/q
        phase+=((x[i]*u+y[i]*v)/r)**2/q
      }else empty+=s
    }
    if(!Number.isFinite(defect))throw Error('Non-finite closure residual')
    const grades=[132,134].includes(e.stride)?tree(a,b,q,e.stride):null
    return {grades,mu,q,peak,speed:Math.sqrt(defect),balance,phase,empty,defect,local,drift:2*imag/q}
  }
  // Sine of the angle between two complex lines, evaluated by projection.
  function distance(e,p){
    if(p.x.length!==e.length||p.y.length!==e.length)throw Error('Incompatible fields')
    let r=0,i=0,q=0,n=0,w=0
    for(let j=0;j<e.length;j++){
      const a=p.x[j],b=p.y[j],x=e.x[j],y=e.y[j]
      r+=a*x+b*y;i+=a*y-b*x
      q+=a*a+b*b;n+=x*x+y*y
    }
    if(!(q*n>0))throw Error('Undefined zero ray')
    r/=q;i/=q
    for(let j=0;j<e.length;j++){
      w+=(e.x[j]-p.x[j]*r+p.y[j]*i)**2+(e.y[j]-p.x[j]*i-p.y[j]*r)**2
    }
    return Math.sqrt(w/n)
  }
  function signed(g=0,left=.125,right=.125){
    const e=new Engine({seed:'origin',g})
    e.x.fill(0)
    for(let i=0;i<128;i++)e.x[i]=(i<64?left:right)*e.local.nodes[i].chi
    return e
  }
  // Apply the same orthogonal four-face read at every internal node.
  function tree(x,y,q,stride=132){
    const out=[0,0,0,0,0]
    function visit(off,n,depth){
      if(n===1)return [x[off],y[off]]
      const kids=S.map((_,j)=>visit(off+j*n/4,n/4,depth+1))
      const mean=[0,0]
      for(let k=0;k<2;k++){
        mean[k]=kids.reduce((s,v)=>s+v[k],0)/2
        for(let a=0;a<3;a++){
          const d=kids.reduce((s,v,j)=>s+v[k]*S[j][a],0)/2
          out[depth+1]+=d*d/q
        }
      }
      return mean
    }
    for(let i=0;i<x.length;i+=stride){
      for(const j of [i,i+64]){
        const [u,v]=visit(j,64,0)
        out[0]+=(u*u+v*v)/q
      }
      for(let j=i+128;j<i+stride;j++)out[4]+=(x[j]**2+y[j]**2)/q
    }
    return out
  }
  // Equal power in two disjoint sectors. The base pattern avoids every contact.
  function mixed(a=.25,g=1,phase=0){
    const e=signed(g,a,a)
    for(let i=0;i<128;i++){
      const {f,c,u,side}=e.local.nodes[i]
      if(f===c){
        const v=(side?-1:1)*a*(f===u?3:1)/Math.SQRT2
        e.x[i]=v*Math.cos(phase);e.y[i]=v*Math.sin(phase)
      }
    }
    return e
  }
  const a0=(155-Math.sqrt(9913))/126
  function linked(ratio=9/8,kappa=1){
    const mass=node?require('./mass'):Mass
    const e=mass.periodic('resolved',kappa,1)
    const a=a0*Math.sqrt((1+(9/8)**2)/(1+ratio**2))
    e.x.fill(0);e.y.fill(0)
    for(let j=0;j<2;j++)for(let i=0;i<128;i++){
      const {side,chi}=e.local.nodes[i]
      e.x[132*j+i]=a*chi*(side===j?1:ratio)
    }
    return e
  }
  return {inspect,distance,signed,tree,mixed,linked}
})()
if(typeof module!=='undefined')module.exports=Closure29
