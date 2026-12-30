/* Observable-dependent spectral realization. The three models share one
   eigensolve, but their time-dependent states contain only retained modes. */
const Reduction=(()=>{
  'use strict'
  const {Engine,loop}=typeof module==='undefined'?GFD:require('./engine')
  const MemoryAPI=typeof module==='undefined'?Memory:require('./memory')
  const list=(n,f)=>Array.from({length:n},(_,i)=>f(i))
  const zeros=n=>new Float64Array(n)
  const state=n=>({x:zeros(n),y:zeros(n)})
  function check(z,n){
    if(![z?.x,z?.y].every(a=>a?.length===n&&a.every(Number.isFinite)))throw Error('Invalid state for this reduction')
  }
  function inner(a,b){
    let s=0
    for(let k=0;k<a.length;k++)s+=a[k]*b[k]
    return s
  }
  function add(a,t,b){
    for(let i=0;i<a.length;i++)a[i]+=t*b[i]
  }
  // Real symmetric cyclic Jacobi rotations. Columns of V are stored as rows.
  function diagonalize(e){
    const n=e.length,A=list(n,i=>Float64Array.from(list(n,j=>e.weight(i,j))))
    const V=list(n,i=>{const v=zeros(n);v[i]=1;return v})
    for(let sweep=0;sweep<60;sweep++){
      let changed=false
      for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
        const a=A[i],b=A[j],v=V[i],w=V[j],g=a[j]
        if(Math.abs(g)<3e-16)continue
        changed=true
        const r=(b[j]-a[i])/(2*g)
        const t=(r<0?-1:1)/(Math.abs(r)+Math.sqrt(1+r*r))
        const c=1/Math.sqrt(1+t*t),s=t*c
        a[i]-=t*g;b[j]+=t*g;a[j]=b[i]=0
        for(let k=0;k<n;k++){
          const u=v[k],z=w[k]
          v[k]=c*u-s*z;w[k]=s*u+c*z
          if(k===i||k===j)continue
          const p=a[k],q=b[k]
          a[k]=A[k][i]=c*p-s*q
          b[k]=A[k][j]=s*p+c*q
        }
      }
      if(!changed)return V.map((v,i)=>({v,energy:A[i][i]})).sort((a,b)=>a.energy-b.energy)
    }
    throw Error('Spectral sweep failed to converge')
  }
  function loopEdges(e){
    return list(8*e.config.count,l=>{
      const offset=132*(l>>3)+64*(l>>2&1),mask=21*(l&3)
      return loop.map((i,k)=>{
        const a=offset+(i^mask),b=offset+(loop[(k+1)%12]^mask)
        return [a,b,-2*e.weight(a,b)]
      })
    })
  }
  function currents(edges,z){
    return edges.map(row=>row.reduce((s,[i,j,w])=>s+w*(z.x[i]*z.y[j]-z.x[j]*z.y[i]),0))
  }
  // Span the accessible dual rows INSIDE a degenerate eigenspace. Pivot by
  // largest residual. Arbitrary eigenvector choices in a multiplet are immaterial.
  function span(rows){
    const basis=[]
    for(;;){
      let best=1e-16,u=null
      for(const r of rows){
        const n=inner(r,r)
        if(n>best){u=r;best=n}
      }
      if(!u)return basis
      const v=u.map(a=>a/Math.sqrt(best))
      basis.push(v)
      for(const r of rows)for(let j=0;j<2;j++)add(r,-inner(r,v),v)
    }
  }
  function restrict(vs,rows,level,group,entries){
    const dim=vs.length
    for(const u of span(rows)){
      const v=zeros(vs[0].length)
      for(let k=0;k<dim;k++)add(v,u[k],vs[k])
      entries.push({v,level,group})
    }
  }
  function split(e){
    const edges=loopEdges(e),spec=diagonalize(e),groups=[]
    for(const {energy,v} of spec){
      if(!groups.length||energy-groups.at(-1).energy>1e-8)groups.push({energy,vs:[]})
      groups.at(-1).vs.push(v)
    }
    const modes=[]
    for(const group of groups){
      const {vs}=group,d=vs.length
      const p=vs.map(v=>MemoryAPI.project({x:v,y:zeros(v.length)}).x)
      const rows=list(p[0].length,i=>Float64Array.from(vs,(_,j)=>p[j][i]))
      const entries=[]
      restrict(vs,rows,0,group,entries)
      if(entries.length<d){
        const forms=[]
        for(const row of edges)for(const u of vs)forms.push(Float64Array.from(vs,v=>
          row.reduce((s,[i,j,w])=>s+w*(u[i]*v[j]-u[j]*v[i]),0)))
        for(const r of forms)for(const {v} of entries){
          const a=Float64Array.from(vs,u=>inner(u,v))
          add(r,-inner(r,a),a)
        }
        restrict(vs,forms,1,group,entries)
        const rest=list(d,i=>{const v=zeros(d);v[i]=1;return v})
        for(const r of rest)for(const {v} of entries){
          const a=Float64Array.from(vs,u=>inner(u,v))
          add(r,-inner(r,a),a)
        }
        restrict(vs,rest,2,group,entries)
      }
      if(entries.length!==d)throw Error('Incomplete eigenspace')
      modes.push(...entries)
    }
    const dims=[0,1,2].map(l=>modes.filter(m=>m.level<=l).length)
    const expected=e.length===132?[125,130,132]:e.config.interface==='uniform'?[250,260,264]:[258,264,264]
    if(dims.some((v,i)=>v!==expected[i]))throw Error('Inconsistent observable rank')
    return {modes,edges,dims}
  }
  const cache=new Map()
  function build(config={},target='instant'){
    const level=['parent','mean','instant'].indexOf(target)
    if(level<0)throw Error('Choose parent, mean or instant')
    const e=new Engine(config),c=e.config
    if(c.mode!=='fine'||c.count>2||c.g!==0||c.omega!==0||c.kappa!==1)
      throw Error('Use a linear refined cell or pair at unit hopping, g = ω = 0')
    const key=[c.count,c.interface,c.port].join('/')
    if(!cache.has(key))cache.set(key,split(e))
    const {modes,edges,dims}=cache.get(key)
    const basis=modes.filter(m=>m.level<=level),n=basis.length
    function encode(z){
      check(z,e.length)
      const r=state(n)
      basis.forEach(({v},j)=>{r.x[j]=inner(z.x,v);r.y[j]=inner(z.y,v)})
      return r
    }
    function decode(z,hidden=false){
      check(z,n)
      const r=state(e.length)
      basis.forEach(({v,level},j)=>{
        if(!hidden||level>0){add(r.x,z.x[j],v);add(r.y,z.y[j],v)}
      })
      return r
    }
    function step(z,dt){
      check(z,n)
      if(!Number.isFinite(dt)||Math.abs(dt)>1000)throw Error('Invalid duration')
      basis.forEach(({group},j)=>{
        const t=dt*group.energy,c=Math.cos(t),s=Math.sin(t),a=z.x[j],b=z.y[j]
        z.x[j]=c*a+s*b;z.y[j]=c*b-s*a
      })
      return z
    }
    function read(z){
      const a=decode(z)
      return {...MemoryAPI.project(a),loops:currents(edges,a)}
    }
    function mean(z){
      check(z,n)
      const total=edges.map(()=>0)
      for(let i=0,j;i<n;i=j){
        j=i+1
        while(j<n&&basis[j].group===basis[i].group)j++
        if(j-i===1)continue
        const r=state(e.length)
        for(let k=i;k<j;k++){
          add(r.x,z.x[k],basis[k].v);add(r.y,z.y[k],basis[k].v)
        }
        currents(edges,r).forEach((v,k)=>total[k]+=v)
      }
      return total
    }
    function hiddenBasis(){
      return basis.filter(m=>m.level>0).map(({v,group})=>({v:v.slice(),energy:group.energy}))
    }
    return {dimension:n,dimensions:dims.slice(),encode,decode,read,step,mean,hiddenBasis}
  }
  // Vacancy forces see each contact separately. Retain the part of the
  // parent-invisible space reached by projecting contact unit vectors into it.
  function contact(config={g:1}){
    const e=new Engine(config)
    if(!e.config.g)throw Error('Use a positive vacancy strength')
    const linear={...config,g:0}
    const visible=build(linear,'parent'),basis=build(linear,'instant').hiddenBasis().map(m=>m.v)
    const rows=e.pairs.flat().map(i=>Float64Array.from(basis,v=>v[i]))
    const hidden=span(rows).map(weights=>{
      const v=zeros(e.length)
      weights.forEach((w,i)=>add(v,w,basis[i]))
      return v
    })
    const n=visible.dimension,dimension=n+hidden.length
    function encode(input){
      const p=visible.encode(input),z=state(dimension)
      for(const k of ['x','y']){
        z[k].set(p[k])
        hidden.forEach((v,j)=>z[k][j+n]=inner(v,input[k]))
      }
      return z
    }
    function decode(z){
      check(z,dimension)
      const a=visible.decode({x:z.x.slice(0,n),y:z.y.slice(0,n)})
      for(const k of ['x','y'])hidden.forEach((v,j)=>add(a[k],z[k][n+j],v))
      return a
    }
    function step(z,dt){
      const a=decode(z)
      e.x.set(a.x);e.y.set(a.y);e.time=0
      e.step(dt)
      const next=encode(e)
      z.x.set(next.x);z.y.set(next.y)
      return z
    }
    return {dimension,encode,decode,step,read:z=>MemoryAPI.project(decode(z))}
  }
  return {build,contact}
})()
if(typeof module!=='undefined')module.exports=Reduction
