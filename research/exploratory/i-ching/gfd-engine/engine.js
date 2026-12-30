/* GFD Field Lab | independent browser and Node numerical kernel */
const GFD = (() => {
'use strict'
const D=[0,1,2,3], S=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]]
const times=(v,s)=>v.map(x=>x*s), plus=(a,b)=>a.map((x,i)=>x+b[i])
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0)
const avg=vs=>times(vs.reduce(plus),1/vs.length)
const tips=S.concat(S.map(x=>times(x,-1)))
const axes=[[1,0,0],[0,1,0],[0,0,1]]
const core=axes.concat(axes.map(x=>times(x,-1)))
const loop=[4,6,3,9,8,11,1,14,12,13,2,7]
const W=[[0,2,2,1],[2,0,2,1],[2,2,0,1],[1,1,1,6]]
const val=(x,y,i)=>x[i]*x[i]+y[i]*y[i]
function sign(w){
  if(new Set(w).size!==4)return 0
  let a=1
  for(let i=0;i<4;i++)for(let j=0;j<i;j++)if(w[j]>w[i])a=-a
  return a
}
// Child labels travel with the similarity, including the central inversion.
function triangle(side,f,children){
  const other=D.filter(i=>i!==f)
  let t=other.map(i=>tips[side*4+i])
  for(const k of children){
    const center=avg(t)
    t=t.map(p=>k===f ? plus(times(center,1.5),times(p,-.5)) : avg([p,t[other.indexOf(k)]]))
    t=t.map(p=>p.map(x=>Math.round(4*x)/4))
  }
  return t
}
function topology(mode){
  const nodes=[], edges=new Map(), pairs=[], ports=[[],[]]
  function add(i,j,w){
    if(i>j){const tmp=i;i=j;j=tmp}
    let key=i*256+j
    edges.set(key,(edges.get(key)||0)+w)
  }
  if(mode==='return'){
    const links=[-.22111131923252178,-1.1230145733166992,-.4068205315359477]
    ;[[0,0,0],...core,...tips].forEach((pos,i)=>{
      nodes.push({pos,side:i<7?-1:i<11?0:1,kind:i===0?'Origin':i<7?'Core':'Corner',label:i===0?'O':i<7?['+X','+Y','+Z','−X','−Y','−Z'][i-1]:'AB'[i>=11?1:0]+((i-7)%4)})
      add(i,i,i<7?1:i<11?0:2)
      if(i)add(0,i,links[i<7?0:i<11?1:2])
    })
    core.forEach((p,i)=>{
      core.forEach((q,j)=>{if(i<j&&!dot(p,q))add(1+i,1+j,-.5)})
      tips.forEach((q,j)=>{if(dot(p,q)===1)add(1+i,7+j,-Math.sqrt(3)/2)})
    })
  }else{
    const n=mode==='fine'?4:1, size=16*n, shared=new Map()
    const parent=(s,f,c)=>Array.from({length:n},(_,u)=>s*size+f*4*n+c*n+u)
    for(const side of [0,1])for(const f of D)for(const c of D){
      if(n===4&&f===0) for(const u of D)if(c!==u)
        pairs.push(D.filter(i=>i!==c&&i!==u).map(i=>parent(side,i,c)[u]))
      for(let u=0;u<n;u++){
        const tri=triangle(side,f,n===1?[c]:[c,u])
        const i=nodes.length
        nodes.push({tri,pos:avg(tri),side,f,c,u,kind:'Tile',label:'AB'[side]+' · '+f+c+(n===4?u:''),chi:n===4?sign([c,u,f^c^u,f]):0})
        for(let j=0;j<3;j++){
          const key=[tri[j].join(),tri[(j+1)%3].join()].sort().join('|')
          if(!shared.has(key))shared.set(key,[])
          for(const a of shared.get(key)){
            if(Math.floor(i/n)===Math.floor(a/n)){
              add(i,i,1);add(a,a,1);add(i,a,-1)
            }else add(i,a,-Math.sqrt(n))
          }
          shared.get(key).push(i)
        }
        if(f===c)[1,...tips[4*(1-side)+f]].forEach((v,k)=>add(i,size*2+k,-v/Math.sqrt(n)))
      }
    }
    for(const s of [0,1])for(const i of D){
      ports[s][i]=D.filter(f=>f!==i).map(f=>parent(s,f,i))
      ports[s][i].push(parent(1-s,i,i))
    }
    for(const k of D)nodes.push({side:-1,pos:[0,0,0],kind:'Origin',label:['O · scalar','O · X','O · Y','O · Z'][k]})
  }
  return {nodes,pairs,ports,edges:[...edges].map(([k,w])=>[k>>8,k%256,w]).filter(e=>e[2])}
}
// Develop the port into the plane S_i.p = 1. The physical hinge stays
// fixed and the lateral apex S_i unfolds to -S_f. The other cell is
// its central reflection after projecting away the bond displacement.
function sectionBounds(node,i){
  const vertices=node.tri.map(p=>{
    const apex=(dot(S[i],p)-1)/2
    return p.map((v,d)=>v-apex*(S[i][d]+S[node.f][d]))
  })
  // Barycentric coordinates in units of 1/12. All coordinates are exact.
  return D.filter(j=>j!==i).map(j=>{
    const q=vertices.map(p=>3*(1-dot(S[j],p)))
    return [Math.min(...q),Math.max(...q)]
  })
}
function overlap(a,b){
  // The reflected section sends q to 8-q in the plane sum(q)=12.
  // Inclusion-exclusion clips the lower-bounded simplex at its upper bounds.
  let radius=12
  const widths=[]
  for(let d=0;d<3;d++){
    const lo=Math.max(a[d][0],8-b[d][1]),hi=Math.min(a[d][1],8-b[d][0])
    if(hi<=lo)return 0
    widths.push(hi-lo)
    radius-=lo
  }
  const [x,y,z]=widths,sq=t=>Math.max(t,0)**2
  const area=sq(radius)-sq(radius-x)-sq(radius-y)-sq(radius-z)
    +sq(radius-x-y)+sq(radius-x-z)+sq(radius-y-z)-sq(radius-x-y-z)
  return area/(a[0][1]-a[0][0])**2
}
function cluster(count,port=0){
  const sites=[[0,0,0]],bonds=[]
  if(!D.includes(port))throw Error('Invalid port')
  if(count>1)for(const i of count===2?[port]:D){
    sites.push(S[i]); bonds.push([0,sites.length-1,i])
  }
  if(count===17)for(const i of D)for(const j of D)if(i!==j){
    sites.push(plus(S[i],times(S[j],-1)))
    bonds.push([sites.length-1,i+1,j])
  }
  return {sites,bonds}
}
function read64(x,y,off){
  // Squared powers in nested means. Each parent holds its normalized sum.
  let a=Array.from(x.slice(off,off+64)),b=Array.from(y.slice(off,off+64)),power=[]
  for(let n=64;n>=1;n/=4){
    power.unshift(dot(a,a)+dot(b,b))
    if(n>1)for(const v of [a,b]){
      for(let i=0;i<n/4;i++)v[i]=(v[4*i]+v[4*i+1]+v[4*i+2]+v[4*i+3])/2
      v.length=n/4
    }
  }
  return power.map((p,i)=>Math.max(0,p-(power[i-1]||0)))
}
function walsh(v,depth=Math.round(Math.log(v.length)/Math.log(4))){
  if(![4,16,64].includes(v.length)||!Number.isInteger(depth)||depth<0||4**depth>v.length)throw Error('Invalid four-way register')
  const a=Array.from(v)
  for(let d=v.length/4;depth>0;depth--,d/=4)for(let j=0;j<a.length;j+=4*d)for(let k=j;k<j+d;k++){
    const [r,s,t,u]=[a[k],a[k+d],a[k+2*d],a[k+3*d]]
    a[k]=(r+s+t+u)/2;a[k+d]=(r+s-t-u)/2;a[k+2*d]=(r-s+t-u)/2;a[k+3*d]=(r-s-t+u)/2
  }
  return a
}
const defaults={mode:'fine',count:1,kappa:1,omega:0,g:0,seed:'pulse',bias:0,phase:0,interface:'resolved',port:0}
// Isometry from four antipodal-pair amplitudes into the even dark sector.
// Apply to real and imaginary parts separately. See FOLDED.md.
function foldedLift(a){
  const mean=(a[0]+a[1]+a[2]+a[3])/4
  const v=a.map(x=>mean/Math.sqrt(48)+(x-mean)/8)
  const z=new Float64Array(132)
  for(const f of D)for(const c of D)for(const u of D){
    const j=16*f+4*c+u
    let value=2*sign([c,u,f^c^u,f])*v[c]
    if(f===c)for(const t of D)value+=sign([f,u,t,f^u^t])*v[t]
    z[j]=z[j+64]=value
  }
  return z
}
const preparations={
  fine:['whirl','reverseWhirl','tile102','tile230','bbp','axis','helix','hidden','bridge','pulse','vortex','origin','beam','tile','transfer','opposite'],
  coarse:['pulse','vortex','origin','beam','tile'],
  return:['corner','core','origin','vortex']
}
// Fehlberg 7(8), 13 internal stages followed by the eighth-order weights.
// Store only nonzero entries so stage assembly is a sequence of vector additions.
const rk=[
  [],[2/27],[1/36,1/12],[1/24,0,1/8],[5/12,0,-25/16,25/16],
  [1/20,0,0,1/4,1/5],[-25/108,0,0,125/108,-65/27,125/54],
  [31/300,0,0,0,61/225,-2/9,13/900],
  [2,0,0,-53/6,704/45,-107/9,67/90,3],
  [-91/108,0,0,23/108,-976/135,311/54,-19/60,17/6,-1/12],
  [2383/4100,0,0,-341/164,4496/1025,-301/82,2133/4100,45/82,45/164,18/41],
  [3/205,0,0,0,0,-6/41,-3/205,-3/41,3/41,6/41],
  [-1777/4100,0,0,-341/164,4496/1025,-289/82,2193/4100,51/82,33/164,12/41,0,1],
  [0,0,0,0,0,34/105,9/35,9/35,9/280,9/280,0,41/840,41/840]
].map(row=>row.flatMap((v,i)=>v?[[i,v]]:[]))
// Project a threefold phase seed to the triplet near 1.414 by shifted inverse iteration.
let vortexCache
function vortexPair(){
  if(vortexCache)return vortexCache
  const e=new Engine({seed:'origin'}),hand=1
  const n=132
  if(e.stride!==n)throw Error('Resolved cell required')
  const a=Array.from({length:n},(_,i)=>Float64Array.from({length:n},(_,j)=>e.weight(i,j)-(i===j?1.414:0)))
  const order=Array.from({length:n},(_,i)=>i)
  for(let j=0;j<n;j++){
    let p=j
    for(let i=j+1;i<n;i++)if(Math.abs(a[i][j])>Math.abs(a[p][j]))p=i
    if(Math.abs(a[p][j])<1e-12)throw Error('Singular shift')
    ;[a[p],a[j]]=[a[j],a[p]]
    ;[order[p],order[j]]=[order[j],order[p]]
    for(let i=j+1;i<n;i++){
      const f=a[i][j]/=a[j][j]
      for(let k=j+1;k<n;k++)a[i][k]-=f*a[j][k]
    }
  }
  function solve(q){
    const r=order.map(i=>q[i])
    for(let i=0;i<n;i++)for(let j=0;j<i;j++)r[i]-=a[i][j]*r[j]
    for(let i=n-1;i>=0;i--){
      for(let j=i+1;j<n;j++)r[i]-=a[i][j]*r[j]
      r[i]/=a[i][i]
    }
    return r
  }
  let x=Array(n).fill(0),y=x.slice()
  x[68]=1;x[72]=x[76]=-.5;y[72]=Math.sqrt(3)*hand/2;y[76]=-y[72]
  for(let k=0;k<8;k++){
    x=solve(x);y=solve(y)
    const norm=Math.hypot(...x,...y)
    x=x.map(v=>v/norm);y=y.map(v=>v/norm)
  }
  return vortexCache={x,y}
}
class Engine{
  constructor(o={}){
    if(!o||typeof o!=='object'||Array.isArray(o)||Object.keys(o).some(k=>!Object.hasOwn(defaults,k)))throw Error('Invalid configuration')
    const c=this.config={...defaults,...o}
    if(c.mode==='return'&&!Object.hasOwn(o,'seed'))c.seed='corner'
    if(!['fine','coarse','return'].includes(c.mode)||![1,2,5,17].includes(c.count))throw Error('Unknown geometry')
    if(!preparations[c.mode].includes(c.seed)||['hidden','bbp','whirl','reverseWhirl','tile102','tile230'].includes(c.seed)&&(c.bias||c.phase)||c.seed==='bridge'&&(c.count!==2||c.bias||c.phase))throw Error('Incompatible initial state')
    for(const [key,min,max] of [['g',0,2],['omega',0,3],['kappa',0,3],['bias',-.5,.5],['phase',-180,180]])
      if(!Number.isFinite(c[key])||c[key]<min||c[key]>max)throw Error('Invalid '+key)
    if(!['resolved','uniform'].includes(c.interface))throw Error('Invalid interface')
    if(c.mode==='return')c.count=1
    if(c.mode!=='fine')c.interface='uniform'
    if(c.mode!=='fine')c.omega=c.g=0
    this.local=topology(c.mode)
    this.stride=this.local.nodes.length
    this.cells=cluster(c.count,c.port)
    this.length=this.stride*c.count
    this.pairs=[]
    this.x=new Float64Array(this.length);this.y=new Float64Array(this.length)
    this.time=0
    this.build()
    this.prepare()
    this.reference=this.measure()
    if(!Number.isFinite(this.reference.energy))throw Error('Preparation exceeds capacity')
    this.initial=this.snapshot()
  }
  // Positive overlap before multiplication by -kappa. Rows and columns
  // follow local.ports[0][i].flat() and local.ports[1][i].flat().
  portWeights(i=this.config.port){
    if(!D.includes(i)||this.config.mode==='return')throw Error('Invalid port')
    const {nodes,ports}=this.local
    if(this.config.mode==='coarse')return W.map(row=>row.map(w=>w/9))
    if(this.config.interface==='uniform')return W.flatMap(row=>D.map(()=>row.flatMap(w=>D.map(()=>w/36))))
    const section=ports[0][i].flat().map(k=>sectionBounds(nodes[k],i))
    return section.map(a=>section.map(b=>overlap(a,b)))
  }
  build(){
    const {config:c,local:L,stride:n,length:m}=this
    const rows=Array.from({length:m},()=>new Map())
    function add(i,j,v){
      rows[i].set(j,(rows[i].get(j)||0)+v)
      if(i!==j)rows[j].set(i,(rows[j].get(i)||0)+v)
    }
    for(let t=0;t<m;t+=n){
      for(const [i,j,v] of L.edges)add(t+i,t+j,v)
      for(const [i,j] of L.pairs)this.pairs.push([t+i,t+j])
      if(c.omega)for(let i=0;i<128;i++)for(let j=i;j<(i|15)+1;j++)
        add(t+i,t+j,c.omega*((i===j?2:0)-1/16-((i>>2)===(j>>2)?.25:0)))
    }
    this.interfaces=[]
    const kernels=[]
    for(const [a,b,i] of this.cells.bonds){
      const links=[],weights=kernels[i]??=this.portWeights(i)
      const p=L.ports[0][i].flat(),q=L.ports[1][i].flat()
      for(let j=0;j<p.length;j++)for(let k=0;k<q.length;k++)if(weights[j][k]){
        const x=a*n+p[j],y=b*n+q[k],v=-c.kappa*weights[j][k]
        add(x,y,v);links.push([x,y,v])
      }
      this.interfaces.push(links)
    }
    const index=[],value=[],ptr=[0]
    this.maxRow=0
    for(const row of rows){
      let total=0
      for(const [j,v] of row)if(v){index.push(j);value.push(v);total+=Math.abs(v)}
      this.maxRow=Math.max(this.maxRow,total);ptr.push(index.length)
    }
    this.H={ptr:Int32Array.from(ptr),j:Int32Array.from(index),v:Float64Array.from(value)}
    this.scratch=Array.from({length:6},()=>new Float64Array(m))
  }
  prepare(){
    const {x,y,config:c}=this
    if(c.mode==='return'){
      if(c.seed==='vortex')for(let i=0;i<4;i++){x[7+i]=S[i][0]/Math.sqrt(8);y[7+i]=S[i][1]/Math.sqrt(8)}
      else if(c.seed==='core')x[1]=1
      else if(c.seed==='origin')x[0]=1
      else x[7]=1
      return
    }
    const w=c.mode==='fine'?64:16,n=w/16
    if(c.seed==='whirl'||c.seed==='reverseWhirl'){
      const v=vortexPair()
      x.set(v.x);y.set(c.seed==='whirl'?v.y:v.y.map(q=>-q))
    }else if(c.seed==='tile102')x[116]=1
    else if(c.seed==='tile230')x[91]=1
    else if(c.seed==='axis'||c.seed==='helix'){
      if(c.seed==='axis')x.set(foldedLift([1,0,0,0]))
      else{
        x.set(foldedLift([0,1,-.5,-.5].map(t=>t/Math.sqrt(3))))
        y.set(foldedLift([0,0,.5,-.5]))
      }
      for(let i=0;i<128;i++){
        const {f,c:j,side}=this.local.nodes[i]
        if(f!==0)continue
        const p=c.phase*Math.PI/180,re=x[i]+(side&&j===0?c.bias:0),im=y[i]
        x[i]=Math.cos(p)*re-Math.sin(p)*im
        y[i]=Math.sin(p)*re+Math.cos(p)*im
      }
    }else if(c.seed==='hidden'){
      const p=hiddenPair(),scale=Math.sqrt(dot(p.x,p.x)+dot(p.y,p.y))
      x.set(p.x.map(a=>a/scale));y.set(p.y.map(a=>a/scale))
    }else if(c.seed==='bridge'){
      // Unit-norm difference of the centre and one corner on the outgoing base.
      const base=this.local.ports[0][c.port][3]
      x[base[c.port]]=Math.SQRT1_2
      x[base[c.port^1]]=-Math.SQRT1_2
    }else if(c.seed==='origin')x[w*2]=1
    else if(c.seed==='beam'){x.set([.5,.5,.5,.5],2*w)}
    else for(let i=0;i<2*w;i++){
      const {side,f,c:j,u,chi}=this.local.nodes[i]
      let re=0,im=0
      if(c.seed==='pulse')re=side*[0,1,0,-1][f^j]/Math.sqrt(n)
      if(c.seed==='vortex'&&side&&j!==f){
        const t=D.filter(k=>k!==j).indexOf(f)*2*Math.PI/3
        re=Math.cos(t)/Math.sqrt(3*n);im=Math.sin(t)/Math.sqrt(3*n)
      }
      // Prepared 1, 5 and 2 eigenmodes. The evolution and current operator are unchanged.
      if(c.seed==='bbp'){
        re=side?0:2*chi/Math.sqrt(48*18)
        if(f===j)im=(side?4:-4)*(u===f?3:1)/Math.sqrt(96*18)
      }
      if(c.seed==='transfer'&&side)re=.5*chi
      if(c.seed==='opposite')re=(side?-1:1)*.5*chi
      if(c.seed==='tile'&&i===w+Math.floor(w/16)*1+(n===4?2:0))re=.75
      if(side&&f===0&&j===0)re+=c.bias
      let p=f===0?c.phase*Math.PI/180:0
      x[i]=Math.cos(p)*re-Math.sin(p)*im
      y[i]=Math.sin(p)*re+Math.cos(p)*im
    }
    if(!dot(x,x)&&!dot(y,y))throw Error('Select a compatible preparation')
  }
  multiply(a,b,r,s){
    const {ptr,j,v}=this.H
    for(let i=0;i<this.length;i++){
      let p=0,q=0
      for(let k=ptr[i];k<ptr[i+1];k++){p+=v[k]*a[j[k]];q+=v[k]*b[j[k]]}
      r[i]=p;s[i]=q
    }
  }
  // Evaluate the degree 17 exponential by Horner recurrence.
  linear(dt){
    const {x,y}=this
    let [a,b,r,s]=this.scratch
    a.set(x);b.set(y)
    for(let k=17;k>=1;k--){
      this.multiply(a,b,r,s)
      const f=dt/k
      for(let i=0;i<x.length;i++){
        const v=r[i]
        r[i]=x[i]+f*s[i];s[i]=y[i]-f*v
      }
      const p=a,q=b
      a=r;b=s;r=p;s=q
    }
    x.set(a);y.set(b)
  }
  pairKick(dt){
    if(!this.config.g)return
    const {x,y}=this
    for(const [i,j] of this.pairs){
      let r=Math.sqrt((val(x,y,i)+val(x,y,j))/2)
      if(r>=1)throw Error('Capacity reached. Reduce the initial amplitude.')
      const angle=this.config.g*dt*r/(1-r),a=Math.cos(angle),b=Math.sin(angle)
      for(const k of [i,j]){const prev=x[k];x[k]=a*prev+b*y[k];y[k]=a*y[k]-b*prev}
    }
  }
  // Reject a trial before evaluating a singular force. Only accepted
  // high-order endpoints are copied to x,y. No norm or energy projection.
  trial(h,tol2){
    const {x,y,kx,ky,pairs,length:n}=this
    const [a,b]=this.scratch
    for(let k=0;k<=13;k++){
      a.set(x);b.set(y)
      for(const [j,w] of rk[k]){
        const u=kx[j],v=ky[j],f=h*w
        for(let i=0;i<n;i++){a[i]+=f*u[i];b[i]+=f*v[i]}
      }
      const r=kx[k],s=ky[k]
      if(k<13){
        this.multiply(b,a,r,s)
        for(let i=0;i<n;i++)s[i]=-s[i]
      }
      for(let p=0;p<pairs.length;p++){
        const i=pairs[p][0],j=pairs[p][1]
        const rho=Math.sqrt((val(a,b,i)+val(a,b,j))/2)
        if(!(rho<1))return Infinity
        const f=this.config.g*rho/(1-rho)
        if(Math.abs(h)*f>.6)return Infinity
        if(k<13){
          r[i]+=f*b[i];r[j]+=f*b[j]
          s[i]-=f*a[i];s[j]-=f*a[j]
        }
      }
    }
    let err=0
    for(let i=0;i<n;i++){
      const dx=kx[0][i]+kx[10][i]-kx[11][i]-kx[12][i]
      const dy=ky[0][i]+ky[10][i]-ky[11][i]-ky[12][i]
      err+=dx*dx+dy*dy
    }
    const ratio=err*(h*41/840)**2/tol2
    if(ratio<=1){x.set(a);y.set(b)}
    return ratio
  }
  step(dt){
    if(!Number.isFinite(dt)||Math.abs(dt)>1000||!Number.isFinite(this.time+dt)||(dt&&this.time+dt===this.time))throw Error('Invalid duration')
    if(!dt)return
    const {x,y,length:n}=this
    if(!this.config.g){
      const steps=Math.ceil(Math.abs(dt)*this.maxRow/.8)
      for(let i=0;i<steps;i++)this.linear(dt/steps)
    }else{
      if(!this.kx){
        this.kx=Array.from({length:13},()=>new Float64Array(n))
        this.ky=Array.from({length:13},()=>new Float64Array(n))
      }
      const [,,,,bx,by]=this.scratch
      bx.set(x);by.set(y)
      const tol2=Math.max(Number.MIN_VALUE,(dot(x,x)+dot(y,y))*(2e-13)**2)
      const cap=Math.min(.8/this.maxRow,1/120)
      let left=Math.abs(dt),h=Math.min(left,cap),budget=Math.ceil(512+left*1200)
      try{
        while(left>0){
          if(--budget<0||left-h===left)throw Error('Capacity or accuracy limit. Reduce the initial amplitude.')
          const ratio=this.trial(Math.sign(dt)*h,tol2)
          if(ratio<=1)left-=h
          const scale=Number.isFinite(ratio)?Math.max(.2,.9*ratio**(-1/16)):.25
          h=Math.min(left,cap,h*Math.min(3,scale))
        }
      }catch(e){x.set(bx);y.set(by);throw e}
    }
    this.time+=dt
  }
  weight(i,l){
    const {ptr,j,v}=this.H
    for(let k=ptr[i];k<ptr[i+1];k++)if(j[k]===l)return v[k]
    return 0
  }
  current(i,j,w=this.weight(i,j)){return -2*w*(this.x[i]*this.y[j]-this.y[i]*this.x[j])}
  ring(cell,side,face){
    if(this.stride!==132&&this.stride!==134)return null
    const offset=cell*this.stride+side*64,mask=face*21
    return loop.reduce((s,k,i)=>s+this.current(offset+(k^mask),offset+(loop[(i+1)%12]^mask)),0)
  }
  measure(){
    const {x,y,stride:n}=this
    const [a,b]=this.scratch
    this.multiply(x,y,a,b)
    let energy=dot(x,a)+dot(y,b),maxR=0,signed=0
    const power=[0,0,0],cells=this.cells.sites.map(()=>0)
    for(let start=0;start<x.length;start+=n){
      const sr=[0,0],si=[0,0]
      for(let j=0;j<n;j++){
        const {side,chi}=this.local.nodes[j],k=start+j,v=val(x,y,k)
        cells[start/n]+=v
        power[side<0?2:side]+=v
        if(chi){sr[side]+=chi*x[k];si[side]+=chi*y[k]}
      }
      signed+=(dot(sr,sr)+dot(si,si))/24
    }
    for(const [i,j] of this.pairs){
      let r=Math.sqrt((val(x,y,i)+val(x,y,j))/2)
      maxR=Math.max(maxR,r)
      if(this.config.g){
        const barrier=r<.001?r**3*(1/3+r*(1/4+r*(1/5+r*(1/6+r/7)))):-Math.log1p(-r)-r-r*r/2
        energy+=4*this.config.g*barrier
      }
    }
    const flux=this.interfaces.map(links=>links.reduce((t,[i,j,w])=>t+this.current(i,j,w),0))
    return {time:this.time,norm:power[0]+power[1]+power[2],energy,power,cells,flux,maxR,signed}
  }
  snapshot(){return {version:2,config:{...this.config},time:this.time,x:Array.from(this.x),y:Array.from(this.y)}}
  static from(data){
    if(!data||![1,2].includes(data.version)||!data.config||typeof data.config!=='object'||Array.isArray(data.config)||!Number.isFinite(data.time)||data.time+.01===data.time)throw Error('Unrecognized snapshot')
    const c={...data.config}
    if(data.version===1){
      c.interface='uniform';c.port=0
      if(c.mode==='return'&&c.seed==='pulse')c.seed='corner'
    }else if(!Object.hasOwn(c,'interface')||!Object.hasOwn(c,'port'))throw Error('Missing interface or port')
    const e=new Engine(c)
    for(const k of ['x','y']){
      if(!Array.isArray(data[k])||data[k].length!==e.length)throw Error('Invalid state vector')
      for(const a of data[k])if(!Number.isFinite(a)||Math.abs(a)>=1e4)throw Error('Invalid state vector')
      e[k].set(data[k])
    }
    e.time=data.time;e.reference=e.measure()
    if(!e.reference.norm||!Number.isFinite(e.reference.energy))throw Error('State outside model domain')
    e.initial=e.snapshot()
    return e
  }
}
  // Compute the entire eigenspace. No current or target vector enters elimination.
  function basis5(){
    const e=new Engine(),n=e.length
    const a=Array.from({length:n},(_,i)=>Float64Array.from({length:n},(_,j)=>e.weight(i,j)-(i===j?5:0)))
    const pivots=[],free=[]
    for(let j=0;j<n;j++){
      const r=pivots.length
      let best=r
      for(let i=r+1;i<n;i++)if(Math.abs(a[i][j])>Math.abs(a[best][j]))best=i
      if(Math.abs(a[best][j])<1e-9){free.push(j);continue}
      const row=a[best],pivot=row[j]
      a[best]=a[r];a[r]=row
      for(let k=j;k<n;k++)row[k]/=pivot
      for(let i=0;i<n;i++)if(i!==r){
        const f=a[i][j]
        for(let k=j;k<n;k++)a[i][k]-=f*row[k]
      }
      pivots.push(j)
    }
    if(free.length!==6)throw Error('Unexpected eigenspace dimension')
    const basis=[]
    for(const j of free){
      const u=new Float64Array(n)
      u[j]=1
      pivots.forEach((col,i)=>u[col]=-a[i][j])
      for(const v of basis){
        const d=dot(v,u)
        for(let i=0;i<n;i++)u[i]-=d*v[i]
      }
      const scale=Math.sqrt(dot(u,u))
      basis.push(u.map(x=>x/scale))
    }
    return basis
  }
  function hiddenPair(){
    const v=basis5()
    const column=j=>Float64Array.from({length:132},(_,i)=>v.reduce((s,u)=>s+u[i]*u[j],0))
    return {x:column(70),y:column(67)} // B012 and B003
  }
return {Engine,foldedLift,basis5,hiddenPair,D,S,tips,core,triangle,topology,cluster,read64,walsh,plus,times,avg,dot,val,loop}
})()
if(typeof module!=='undefined')module.exports=GFD
