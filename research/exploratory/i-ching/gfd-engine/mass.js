/* A two-site periodic cell at zero crystal momentum. The four port blocks
   add coherently. This construction stays separate from open pair snapshots. */
const Mass=(()=>{
  'use strict'
  const {Engine,dot,S}=typeof module==='undefined'?GFD:require('./engine')
  class Periodic extends Engine{
    build(){
      this.cells.bonds=[0,1,2,3].map(i=>[0,1,i])
      super.build()
    }
  }
  const periodic=(law='resolved',kappa=1,g=0)=>new Periodic({count:2,seed:'origin',interface:law,kappa,g})
  const norm=a=>Math.sqrt(dot(a,a))
  function scale(a,t){for(let j=0;j<a.length;j++)a[j]*=t;return a}
  function add(a,b,t){for(let j=0;j<a.length;j++)a[j]+=b[j]*t;return a}
  function ground(e){
    // A uniform positive starting vector has a nonzero invariant component.
    let u=new Float64Array(e.length).fill(1/Math.sqrt(e.length)),w=u.slice()
    for(let step=0;step<3500;step++){
      e.multiply(u,u,w,w)
      if(step%8===0){
        const E=dot(u,w),res=norm(add(w.slice(),u,-E))
        if(res<2e-13)return {u,E,res}
      }
      add(w,u,-e.maxRow);scale(w,-1/norm(w))
      const tmp=w;w=u;u=tmp
    }
    throw Error('Γ eigenmode did not converge')
  }
  function curvature(e,mode,axis=0){
    // H' u = i d. The real conjugate-gradient solve acts orthogonally to u.
    const {u,E}=mode,d=new Float64Array(e.length)
    let direct=0
    e.interfaces.forEach((edges,f)=>{
      for(const [i,j,w] of edges){
        d[i]+=w*S[f][axis]*u[j];d[j]-=w*S[f][axis]*u[i]
        direct-=w*u[i]*u[j]
      }
    })
    add(d,u,-dot(d,u))
    const r=d.slice(),p=r.slice(),z=new Float64Array(e.length),hp=z.slice()
    let rr=dot(r,r)
    for(let k=0;rr>1e-24&&k<e.length;k++){
      e.multiply(p,p,hp,hp)
      add(hp,p,-E);add(hp,u,-dot(hp,u))
      const alpha=rr/dot(p,hp)
      add(z,p,alpha);add(r,hp,-alpha)
      const next=dot(r,r);scale(p,next/rr);add(p,r,1);rr=next
    }
    if(!(rr<1e-20))throw Error('Curvature solve failed')
    return direct-dot(d,z)
  }
  function sweep(){
    const x=[.25,.5,.75,.95,1,1.05,1.25,1.5,2,3]
    const series=['resolved','uniform'].map(law=>({
      name:law==='resolved'?'Resolved':'Uniform',
      values:x.map(k=>{const e=periodic(law,k);return .5/curvature(e,ground(e))})
    }))
    const m=series[0].values[4]
    return {x,xlabel:'Intercell coupling κ',ylabel:'Effective band mass',series,
      stats:[['Resolved at κ = 1',m.toFixed(5)],['Uniform at κ = 1',series[1].values[4].toFixed(5)],['Resolved D',(.5/m).toFixed(6)]],
      finding:'Changing the hopping changes the mass continuously. The value close to five at unit coupling depends on that choice.',
      setup:'At zero momentum (Γ), sum the four bond blocks and compute the lowest band curvature D along x. The effective mass is 1/(2D) in model units.',
      limit:'This measures how a long-wave envelope spreads. No physical mass unit or particle identity is implied.'}
  }
  function prepare(e,seed,u){
    e.x.fill(0);e.y.fill(0)
    if(seed==='mode')e.x.set(u)
    else if(seed==='equal'){
      for(let i=0;i<e.length;i++)if(i%132<128)e.x[i]=1
    }else{
      const q=new Engine({seed:seed==='dark'?'origin':seed})
      for(const offset of [0,132])e.x.set(q.x,offset)
      if(seed==='dark')add(e.x,u,-dot(e.x,u))
    }
    scale(e.x,1/norm(e.x))
    e.reference=e.measure()
    return e
  }
  const share=(e,u)=>100*(dot(u,e.x)**2+dot(u,e.y)**2)/e.reference.norm
  const pct=v=>Math.abs(v)<1e-12?'≈ 0%':v.toPrecision(5)+'%'
  function follow(seed,desc){
    const {u}=ground(periodic()),x=Array.from({length:161},(_,i)=>i/20)
    let drift=0
    const series=[0,1,2].map(g=>{
      const e=prepare(periodic('resolved',1,g),seed,u)
      const values=x.map((t,i)=>{
        if(i)e.step(.05)
        const m=e.measure()
        drift=Math.max(drift,Math.abs(m.norm-1),Math.abs(m.energy-e.reference.energy))
        return share(e,u)
      })
      return {name:'g = '+g,values}
    })
    if(!(drift<1e-8))throw Error('Conservation check failed')
    const peak=Math.max(...series[2].values),start=series[0].values[0],end=series[2].values.at(-1)
    const finding=seed==='mode'?'The isolated linear eigenmode stays occupied. The vacancy interaction permits leakage into other modes.':
      seed==='dark'?'After removing the lowest mode from the input, nonlinear evolution can feed some power back into it. The linear control stays orthogonal.':
      'Linear evolution preserves initial band occupancy. Compare the two vacancy strengths to see how much power the nonlinear term redistributes.'
    return {x,xlabel:'Model time',ylabel:'Lowest Γ mode · power (%)',series,stats:[['Initial share',pct(start)],['Peak at g = 2',pct(peak)],['Final at g = 2',pct(end)]],
      finding,setup:desc+' Both sublattices repeat periodically. Total norm is one, κ = 1 and ω = 0. Occupancy uses the fixed linear Γ eigenvector.',
      limit:'Only spatially periodic inputs at zero momentum are tested. Finite-time transfer gives no evidence of attraction to a permanent mass state.'}
  }
  const mass=[{label:'Mass versus coupling',run:sweep},
    ...[['dark','Orthogonal input','Start with the scalar origins and subtract their projection onto the lowest mode.'],
        ['origin','Scalar origin','Excite the two scalar origins equally.'],
        ['equal','Equal tiles','Give all 256 tiles equal real amplitudes, leaving the two origins empty.'],
        ['pulse','TetB contrast','Repeat the unbiased TetB contrast.'],
        ['mode','Prepared eigenmode','Prepare the lowest linear Γ eigenvector.']]
      .map(([id,label,desc])=>({label,run:()=>follow(id,desc)}))]
  return {mass,periodic,ground,curvature,prepare,share}
})()
if(typeof module!=='undefined')module.exports=Mass
