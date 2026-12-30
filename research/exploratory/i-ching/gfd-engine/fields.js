/* Static U(1) probes and recursive closure checks for Field Lab. */
const Fields=(()=>{
  'use strict'
  const api=typeof module==='undefined'?GFD:require('./engine')
  const {Engine,loop}=api
  const pi=Math.PI, list=(n,f)=>Array.from({length:n},(_,i)=>f(i))
  const rows=(x,names,f)=>{
    const values=x.map(f)
    return {x,series:names.map((name,k)=>({name,values:values.map(row=>row[k])}))}
  }
  const maxabs=a=>a.reduce((s,x)=>Math.max(s,Math.abs(x)),0)
  const sci=v=>v.toExponential(2)
  const signal=loop.map(i=>64+i),[from,to]=signal
  function phase(i,j,phi,chi){
    return chi[i]-chi[j]+(i===from&&j===to?phi:i===to&&j===from?-phi:0)
  }

  // Linear, Hermitian link experiment. Use the engine's actual sparse weights and
  // exponential step. Only the link action and corresponding current change.
  function linked(phi=0,change='none'){
    const e=new Engine({seed:'pulse'})
    const {ptr,j,v}=e.H,n=e.length
    const angle=list(n,i=>change==='none'?0:1.2*Math.sin(.71*i))
    const chi=change==='passive'?angle:new Array(n).fill(0)
    const real=new Float64Array(v.length),imag=new Float64Array(v.length)
    for(let i=0;i<n;i++){
      const a=e.x[i],b=e.y[i]
      e.x[i]=a*Math.cos(angle[i])-b*Math.sin(angle[i])
      e.y[i]=b*Math.cos(angle[i])+a*Math.sin(angle[i])
      for(let k=ptr[i];k<ptr[i+1];k++){
        const theta=phase(i,j[k],phi,chi)
        real[k]=v[k]*Math.cos(theta)
        imag[k]=v[k]*Math.sin(theta)
      }
    }
    e.multiply=(x,y,r,s)=>{
      for(let i=0;i<n;i++){
        let a=0,b=0
        for(let k=ptr[i];k<ptr[i+1];k++){
          const u=x[j[k]],w=y[j[k]]
          a+=real[k]*u-imag[k]*w
          b+=imag[k]*u+real[k]*w
        }
        r[i]=a;s[i]=b
      }
    }
    e.current=(i,l,w=e.weight(i,l))=>{
      const a=phase(i,l,phi,chi)
      return -2*w*((e.x[i]*e.y[l]-e.y[i]*e.x[l])*Math.cos(a)
                   +(e.x[i]*e.x[l]+e.y[i]*e.y[l])*Math.sin(a))
    }
    const total=signal.reduce((s,i,k)=>s+phase(i,signal[(k+1)%12],phi,chi),0)
    e.reference=e.measure()
    return {e,angle,holonomy:Math.atan2(Math.sin(total),Math.cos(total))}
  }
  function histories(flux){
    const h=flux?pi/2:0
    const a=linked(h),b=linked(h,'passive'),c=flux?linked(-h):linked(0,'state')
    const native=new Engine({seed:'pulse'})
    const runs=[a.e,b.e,c.e,native]
    let err=0,drift=0,control=0
    const data=rows(list(121,i=>i/40),
      flux?['+π/2','−π/2','Native']:['Native','Rephased basis','State only'],(_,k)=>{
        if(k)for(const e of runs)e.step(.025)
        for(const e of runs)drift=Math.max(drift,Math.abs(e.measure().norm-e.reference.norm))
        for(let i=0;i<a.e.length;i++){
          const co=Math.cos(b.angle[i]),si=Math.sin(b.angle[i])
          err=Math.max(err,Math.hypot(b.e.x[i]-co*a.e.x[i]+si*a.e.y[i],b.e.y[i]-si*a.e.x[i]-co*a.e.y[i]))
        }
        const [A,B,C,D]=runs.map(e=>e.ring(0,1,0))
        err=Math.max(err,Math.abs(A-B))
        control=Math.max(control,Math.abs(C-D))
        return flux?[A,C,D]:[D,B,C]
      })
    if(err>1e-10||drift>1e-10)throw Error('Link covariance or conservation check failed')
    return {...data,xlabel:'Model time',ylabel:'TetB TIME loop current',
      stats:[['Gauge error',sci(err)],['Norm drift',sci(drift)],flux?['Initial J (+π/2)',data.series[0].values[0].toFixed(3)]:['State-only ΔJ',control.toFixed(3)]],
      setup:flux?'One refined cell, TetB contrast. Impose a static phase on B010 → B012 and its conjugate in reverse. The native control uses real hopping.':'One refined cell, TetB contrast. Compare the original state, a joint phase change of sites and links, and rephasing only the initial state.',
      finding:flux?'Changing the imposed loop phase changes the current. Rephasing both the sites and links leaves the same signal.':'The native and rephased-basis traces coincide. Changing only the state can create current while the additional link phase around the loop stays zero.',
      limit:flux?'One changed edge also affects other cycles. The link phase is externally specified. There is no dynamical electromagnetic field in this test.':'This checks a static U(1) basis change. Norm current has no established conversion to electric current.'}
  }
  function phaseSweep(){
    let err=0,loopError=0
    const data=rows(list(73,i=>5*i-180),['Bond current','Energy slope','Loop at t = 0.5'],degrees=>{
      const phi=degrees*pi/180,h=1e-5
      const a=linked(phi,'passive'),e=a.e
      const slope=(linked(phi+h,'passive').e.reference.energy-linked(phi-h,'passive').e.reference.energy)/(2*h)
      const current=e.current(from,to)
      err=Math.max(err,Math.abs(slope-current))
      loopError=Math.max(loopError,Math.abs(Math.sin((a.holonomy-phi)/2))*2)
      e.step(.5)
      return [current,slope,e.ring(0,1,0)]
    })
    if(err>1e-7||loopError>1e-11)throw Error('Phase derivative or holonomy check failed')
    return {...data,xlabel:'Imposed phase (degrees)',ylabel:'Current / energy slope',
      stats:[['Peak initial J',maxabs(data.series[0].values).toFixed(3)],['Slope error',sci(err)],['Loop phase error',sci(loopError)]],
      setup:'Scan the B010 → B012 link with a fixed TetB preparation. Differentiate the initial energy per radian and compare to the initial bond current. The third curve is the later TIME loop sum.',
      finding:'The initial current equals the energy slope. A complete phase turn restores the response.',
      limit:'This is a prescribed link probe. No Maxwell equations, physical charge assignment or backreaction are assumed.'}
  }

  // Orthonormal embedding E = four children of amplitude 1/2, origin unchanged.
  function embed(i){
    const cell=Math.floor(i/36),k=i%36
    return k<32?list(4,j=>[cell*132+4*k+j,.5]):[[cell*132+128+k-32,1]]
  }
  function compression(fine,coarse){
    const map=list(coarse.length,embed)
    let err=0
    for(let i=0;i<map.length;i++)for(let j=0;j<map.length;j++){
      let value=0
      for(const [p,a] of map[i])for(const [q,b] of map[j])value+=a*b*fine.weight(p,q)
      err=Math.max(err,Math.abs(value-coarse.weight(i,j)))
    }
    return err
  }
  function leakage(){
    const fine=new Engine({count:2,seed:'pulse'}),coarse=new Engine({mode:'coarse',count:2,seed:'pulse'})
    const error=compression(fine,coarse),map=list(coarse.length,embed)
    const data=rows(list(121,i=>i/40),['Child detail','Parent discrepancy'],(_,k)=>{
      if(k){fine.step(.025);coarse.step(.025)}
      let hidden=0,diff=0
      map.forEach((group,i)=>{
        for(const key of ['x','y']){
          const value=group.reduce((s,[p,a])=>s+a*fine[key][p],0)
          for(const [p,a] of group)hidden+=(fine[key][p]-a*value)**2
          diff+=(value-coarse[key][i])**2
        }
      })
      return [100*hidden/fine.reference.norm,100*diff/fine.reference.norm]
    })
    if(error>1e-12)throw Error('Parent compression failed')
    return {...data,xlabel:'Model time',ylabel:'Squared error / initial norm (%)',
      stats:[['Compression error',sci(error)],['Peak detail',maxabs(data.series[0].values).toFixed(2)+'%'],['Peak discrepancy',maxabs(data.series[1].values).toFixed(2)+'%']],
      setup:'Start the same TetB contrast on a primary pair and a resolved pair. Project the refined state back onto normalized parent averages, keeping all four origins per cell.',
      finding:'The parent Hamiltonian is recovered at the initial derivative. As child detail accumulates, the projected and primary trajectories separate.',
      limit:'The discrepancy is a squared distance, so it can exceed 100%. Exact compression alone cannot close the evolution of parent amplitudes.'}
  }
  function coupling(){
    let err=0
    const data=rows(list(25,i=>i/8),['Resolved','Uniform','Primary'],kappa=>{
      const config={count:2,seed:'origin',kappa}
      const coarse=new Engine({...config,mode:'coarse'})
      const runs=[new Engine(config),new Engine({...config,interface:'uniform'}),coarse]
      for(const fine of runs.slice(0,2))err=Math.max(err,compression(fine,coarse))
      return runs.map(e=>{e.step(1);return 100*e.measure().cells[1]})
    })
    if(err>1e-12)throw Error('Projection scale check failed')
    return {...data,xlabel:'Intercell coupling κ',ylabel:'Receiving power at t = 1 (%)',
      stats:[['Rates tested',String(data.x.length)],['Compression error',sci(err)],['Resolved at κ = 1',data.series[0].values[8].toFixed(3)+'%']],
      setup:'Start a scalar origin pulse in a pair at port 0. Vary only the hopping between cells. Check all 72 × 72 entries of the compressed Hamiltonian for both refined laws at every rate.',
      finding:'The same projection identity holds across all these rates. Transmission at a fixed time distinguishes them.',
      limit:'A common scale factor on the whole Hamiltonian can also be absorbed into time. The projection identity alone specifies neither the relative rate nor an absolute clock.'}
  }

  // GFD64 mirror-odd sector. The basis consists of alternating sums over
  // permutations fixing face zero. The two chambers are opposite, O=0.
  function reduced(omega){
    const e=new Engine({seed:'opposite',g:1,omega})
    const perm=[[0,1,2,3],[0,2,3,1],[0,3,1,2],[0,1,3,2],[0,3,2,1],[0,2,1,3]]
    const groups=[],index=new Int8Array(64).fill(-1)
    for(let i=0;i<64;i++){
      if(index[i]>=0)continue
      const ids=perm.map(p=>16*p[i>>4]+4*p[i>>2&3]+p[i&3])
      if(new Set(ids).size!==6)continue
      for(const j of ids)index[j]=groups.length
      groups.push(ids)
    }
    if(groups.length!==7)throw Error('Unexpected alternating sector')
    const sign=groups.map(([i])=>e.local.nodes[i].chi)
    const mark=groups.findIndex(([i],j)=>i<16&&sign[j]!==0)
    const mate=groups.map(([i])=>{
      const pair=e.pairs.find(ab=>ab.includes(i))
      return pair?index[pair[0]^pair[1]^i]:-1
    })
    const h=groups.map(([i],a)=>groups.map((g,b)=>
      g.reduce((v,j,k)=>v+(k<3?1:-1)*(e.weight(i,j)-e.weight(i,j+64)),0)
      -(a===b?6+2*omega:0)))
    return {groups,h,mate,sign,mark}
  }
  function crossing(sector,ratio,depth,dt=.005){
    const {h,mate,sign,mark}=sector
    const eps=.001,phase=eps*ratio**depth
    const z=new Float64Array(14),work=z.slice(),k=list(4,()=>z.slice())
    for(let j=0;j<7;j++)z[j]=sign[j]/2
    z[mark+7]=z[mark]*Math.sin(phase);z[mark]*=Math.cos(phase)
    function rhs(y,out){
      for(let i=0;i<7;i++){
        let a=0,b=0
        for(let j=0;j<7;j++){a+=h[i][j]*y[j];b+=h[i][j]*y[7+j]}
        const m=mate[i]
        if(m>=0){
          const r=Math.sqrt((y[i]**2+y[7+i]**2+y[m]**2+y[7+m]**2)/2)
          if(!(r<1))throw Error('Clock exceeded capacity')
          a+=r/(1-r)*y[i];b+=r/(1-r)*y[7+i]
        }
        out[i]=b;out[7+i]=-a
      }
    }
    let prev=phase
    for(let step=0;step*dt<60;step++){
      rhs(z,k[0])
      for(let j=1;j<=3;j++){
        for(let i=0;i<14;i++)work[i]=z[i]+(j===3?dt:dt/2)*k[j-1][i]
        rhs(work,k[j])
      }
      for(let i=0;i<14;i++)z[i]+=dt/6*(k[0][i]+2*k[1][i]+2*k[2][i]+k[3][i])
      let a=0,b=0
      for(let i=0;i<7;i++)if(i!==mark){a+=sign[i]*z[i];b+=sign[i]*z[i+7]}
      const x=z[mark]*sign[mark],y=z[7+mark]*sign[mark]
      const angle=Math.atan2(y*a-x*b,x*a+y*b)
      if(angle>=eps)return dt*(step+(eps-prev)/(angle-prev))
      prev=angle
    }
    throw Error('Clock threshold not reached')
  }
  // Linearize in the rotating frame, x' = A y, y' = -B x.
  // At radius 1/2 the extra radial derivative is the contact difference
  // matrix. A contact whose partner shares its orbit has opposite sign.
  function growth(omega){
    const {h,mate,sign}=reduced(omega)
    const A=h.map((row,i)=>row.map((v,j)=>v+(i===j?Math.abs(sign[i]):0)))
    const B=A.map((row,i)=>row.map((v,j)=>v+(mate[i]<0?0:
      (i===j?1:0)+(mate[i]===j?sign[i]*sign[j]:0))))
    const BA=B.map(row=>list(7,j=>row.reduce((s,v,k)=>s+v*A[k][j],0)))
    // The GFD64 phase transfer has a single positive squared-rate root
    // for omega in {0,1}. Keep the neutral zero mode outside the bracket.
    function determinant(z){
      const a=BA.map((row,i)=>row.map((v,j)=>v+(i===j?z:0)))
      let d=1
      for(let i=0;i<7;i++){
        let p=i
        for(let j=i+1;j<7;j++)if(Math.abs(a[j][i])>Math.abs(a[p][i]))p=j
        if(p!==i){const t=a[p];a[p]=a[i];a[i]=t;d=-d}
        const pivot=a[i][i]
        if(pivot===0)return 0
        d*=pivot
        for(let j=i+1;j<7;j++){
          const q=a[j][i]/pivot
          for(let k=i+1;k<7;k++)a[j][k]-=q*a[i][k]
        }
      }
      return d
    }
    let lo=.01,hi=1
    if(!(determinant(lo)<0&&determinant(hi)>0))throw Error('Unbracketed phase growth rate')
    for(let i=0;i<55;i++){
      const m=(hi+lo)/2
      if(determinant(m)>0)hi=m
      else lo=m
    }
    return Math.sqrt(hi)
  }
  function timing(omega){
    const sector=reduced(omega),gamma=growth(omega)
    const series=[2,3].map(d=>{
      const times=list(8,i=>crossing(sector,1/d,i+4))
      return {name:'Kick × 1/'+d,values:times.slice(1).map((t,i)=>gamma*(t-times[i]))}
    })
    const ends=series.map(s=>s.values.at(-1))
    if(Math.max(...ends.map((y,i)=>Math.abs(y-Math.log(i+2))))>.005)throw Error('Clock signal did not converge')
    for(const d of [2,3])series.push({name:'ln '+d,values:Array(7).fill(Math.log(d))})
    return {x:list(7,i=>i+5),xlabel:'Preparation depth m',ylabel:'γ × crossing interval',series,
      stats:[['Growth γ',gamma.toFixed(5)],['Dyadic · m = 11',ends[0].toFixed(5)],['Ternary · m = 11',ends[1].toFixed(5)]],
      setup:'One prepared opposite signed cell, g = 1, ω = '+omega+'. Change the TIME phase kick to 0.001 qᵐ radians in separate trials. Record the first relative phase crossing of 0.001.',
      finding:'Halving the kick gives a scaled interval approaching ln 2. Dividing it by three gives ln 3 with the same field dynamics.',
      limit:'This uses the exact seven-mode symmetry reduction of a prepared unstable orbit. The preparation ratio is supplied externally. No autonomous tick is derived.'}
  }
  return {
    gauge:[
      {label:'Gauge change vs state change',run:()=>histories(false)},
      {label:'Reverse the imposed phase',run:()=>histories(true)},
      {label:'Energy slope and current',run:phaseSweep}
    ],
    closure:[
      {label:'Child detail and projection',run:leakage},
      {label:'Does closure select κ?',run:coupling},
      {label:'TIME clock · ω = 0',run:()=>timing(0)},
      {label:'TIME clock · ω = 1',run:()=>timing(1)}
    ],
    audit:{linked,reduced,crossing,growth,compression,embed}
  }
})()
if(typeof module!=='undefined')module.exports=Fields
