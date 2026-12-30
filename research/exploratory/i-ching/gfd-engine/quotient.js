/* Isolated linear cell. Parent-dark states and the eight oriented face currents. */
const Quotient=(()=>{
  'use strict'
  const {Engine,dot,loop,basis5}=typeof module==='undefined'?GFD:require('./engine')
  const {pascal}=typeof module==='undefined'?Circulation:require('./circulation')
  const {project}=typeof module==='undefined'?Memory:require('./memory')
  const list=(n,f)=>Array.from({length:n},(_,i)=>f(i))
  const error=(a,b)=>Math.max(...a.map((v,i)=>Math.abs(v-b[i])))
  const raw=e=>list(8,l=>e.ring(0,l>>2,l&3))
  const state=(x,y)=>({x,y})
  const vector=f=>Float64Array.from({length:132},(_,i)=>f(i))

  // Form each matrix directly from the oriented edge list. Its bilinear
  // contraction in the two real quadratures gives the loop current.
  function restrict(e,V){
    return list(8,l=>{
      const ids=loop.map(i=>64*(l>>2)+(i^(21*(l&3))))
      const edges=ids.map((i,h)=>{
        const j=ids[(h+1)%ids.length]
        return [i,j,-2*e.weight(i,j)]
      })
      return V.map(x=>V.map(y=>edges.reduce((s,[i,j,w])=>s+w*(x[i]*y[j]-y[i]*x[j]),0)))
    })
  }

  function model(){
    const e=new Engine()
    // Derive both signs from the six-line register independently of engine.chi.
    const chi=new Float64Array(64)
    for(const row of pascal())chi[row.tile]=row.sign
    const opposite=vector(i=>i<128?(i<64?1:-1)*chi[i%64]:0)
    const equal=vector(i=>i<128?chi[i%64]:0)
    const bright=vector(i=>{
      const {f,c,u}=e.local.nodes[i]
      return i<128&&f===c?(i<64?1:-1)*(u===f?-1:1):0
    })
    const space=basis5()
    const column=j=>vector(i=>space.reduce((s,u)=>s+u[i]*u[j],0))
    const x=column(70),y=column(67) // B012 and B003
    const unit=opposite.map(v=>v/Math.sqrt(48))
    const basis=[]
    // Put the B003 column first for the four-coordinate negative control.
    for(const v of [y,...space]){
      const z=v.slice()
      for(let pass=0;pass<2;pass++)for(const u of [unit,...basis]){
        const a=dot(z,u)
        for(let i=0;i<132;i++)z[i]-=a*u[i]
      }
      const n=Math.sqrt(dot(z,z))
      if(n>1e-10)basis.push(z.map(q=>q/n))
    }
    if(basis.length!==5)throw Error('Unexpected energy-5 quotient dimension')
    const matrices=restrict(e,basis)
    const encode=z=>state(basis.map(u=>dot(u,z.x)),basis.map(u=>dot(u,z.y)))
    const read=q=>matrices.map(M=>M.reduce((s,row,i)=>s+q.x[i]*dot(row,q.y),0))
    return {basis,matrices,encode,read,space,opposite,equal,bright,x,y}
  }

  function stationary(){
    const m=model(),e=new Engine()
    const x=list(73,k=>5*k-180)
    const series=['Full cell','Five coordinates','Drop B003 direction'].map(name=>({name,values:[]}))
    let err=0,drift=0,loss=0
    for(const deg of x){
      const a=deg*Math.PI/180
      const scale=Math.sqrt(2*(dot(m.x,m.x)+dot(m.y,m.y)+2*Math.cos(a)*dot(m.x,m.y)))
      for(let i=0;i<132;i++){
        e.x[i]=(m.x[i]+Math.cos(a)*m.y[i])/scale+m.equal[i]/Math.sqrt(192)
        e.y[i]=Math.sin(a)*m.y[i]/scale+m.opposite[i]/Math.sqrt(192)
      }
      if(Math.abs(e.measure().norm-1)>1e-11)throw Error('Dark preparation normalization failed')
      const q=m.encode(e),J=m.read(q),full=raw(e)
      err=Math.max(err,error(J,full))
      q.x[0]=q.y[0]=0
      const cut=m.read(q)
      loss=Math.max(loss,error(cut,full))
      series[0].values.push(full[4]);series[1].values.push(J[4]);series[2].values.push(cut[4])
      e.time=0
      e.step(.71)
      drift=Math.max(drift,error(raw(e),full))
    }
    if(!(err<1e-11&&drift<1e-11&&loss>1e-3))throw Error('Dark current projection failed')
    return {x,xlabel:'Relative phase (degrees)',ylabel:'TetB TIME current',series,
      stats:[['Complex coordinates','7 → 5'],['Eight-loop error',err.toExponential(1)],['Four-mode error',loss.toFixed(4)]],
      setup:'Vary the phase between projected B012 and B003 in a linear cell. Give this pair half the power and split the rest between signed Pascal patterns at energies 5 and 1. Check all eight loops.',
      finding:'All eight currents agree after removing two signed directions. Removing the B003 direction as well loses the phase response.',
      limit:'Five is minimal for a complex-linear encoding of arbitrary fields invisible to every parent at all times. This result covers only those fields in isolation.'}
  }

  function witness(m,sign=1,energy=5){
    if(![1,-1].includes(sign)||![1,5].includes(energy))throw Error('Expected ±1 sign and energy 1 or 5')
    const e=new Engine(),s=energy===5?m.opposite:m.equal
    for(let i=0;i<132;i++)e.x[i]=m.bright[i]/8+sign*s[i]/Math.sqrt(96)
    e.y.fill(0)
    e.reference=e.measure()
    e.initial=e.snapshot()
    return e
  }
  function mixed(){
    const m=model(),a=witness(m),b=witness(m,-1)
    const series=['Positive Pascal sign','Negative Pascal sign','Omit signed line'].map(name=>({name,values:[]}))
    const dt=Math.PI/60,x=list(121,i=>i*dt)
    let err=0,parents=0,density=0
    x.forEach((t,k)=>{
      if(k){a.step(dt);b.step(dt)}
      const u=project(a),v=project(b)
      parents=Math.max(parents,error(u.x,v.x),error(u.y,v.y))
      for(let i=0;i<132;i++)density=Math.max(density,Math.abs(
        a.x[i]**2+a.y[i]**2-b.x[i]**2-b.y[i]**2))
      const plus=raw(a),minus=raw(b),pred=Math.sqrt(3/32)*Math.sin(t)
      for(let l=0;l<8;l++)err=Math.max(err,Math.abs(plus[l]-pred),Math.abs(minus[l]+pred))
      // A lone energy-6 real mode carries zero current. Recompute the
      // retained dark current as well, to test projection leakage.
      const truncated=m.read(m.encode(a))
      series[0].values.push(plus[4]);series[1].values.push(minus[4]);series[2].values.push(truncated[4])
    })
    if(!(Math.max(err,parents,density)<1e-11))throw Error('Mixed-energy witness failed')
    return {x,xlabel:'Model time',ylabel:'TetB TIME current',series,
      stats:[['Peak separation',(2*Math.max(...series[0].values)).toFixed(5)],['Parent difference',parents.toExponential(1)],['Site power gap',density.toExponential(1)]],
      setup:'Mix equal powers of a parent-visible energy-6 mode and the opposite signed Pascal mode at 5. Reverse only the Pascal sign. Both inputs are real and all eight loop currents start at zero.',
      finding:'The complete parent histories and every site power agree. Interference sends all eight loop currents in opposite directions, with a peak separation of √(3/8).',
      limit:'The five retained amplitudes vanish for both inputs. Predicting currents with a visible partner requires the omitted phase information.'}
  }
  return {quotient:[
    {label:'Five coordinates for eight currents',run:stationary},
    {label:'When the Pascal sign returns',run:mixed}
  ],quotientAudit:{model,restrict,witness,raw}}
})()
if(typeof module!=='undefined')module.exports=Quotient
