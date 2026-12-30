/* Reproduce the even-chamber folded cube from the native solver. */
const Folded=(()=>{
  'use strict'
  const {Engine,foldedLift,D}=typeof module==='undefined'?GFD:require('./engine')
  const {project,norm}=typeof module==='undefined'?Memory:require('./memory')
  const {pascal}=typeof module==='undefined'?Circulation:require('./circulation')
  const basis=D.map(j=>foldedLift(D.map(i=>Number(i===j))))
  function powers(e,cell=0){
    return basis.map(v=>{
      let re=0,im=0
      for(let i=0;i<128;i++){
        re+=v[i]*e.x[132*cell+i]
        im+=v[i]*e.y[132*cell+i]
      }
      return re*re+im*im
    })
  }
  const hidden=e=>powers(e).reduce((a,b)=>a+b,0)
  const parent=e=>norm(project(e))
  const peak=v=>Math.max(...v)
  const sci=x=>x.toExponential(2)
  function sample(engines,names,measure,dt=Math.PI/128,n=128){
    const x=[],series=names.map(name=>({name,values:[]}))
    for(let i=0;i<=n;i++){
      if(i)for(const e of engines)e.step(dt)
      x.push(i*dt)
      measure(i*dt).forEach((v,k)=>series[k].values.push(v))
    }
    return {x,series,xlabel:'Model time',ylabel:'Power'}
  }
  function axis(){
    const replay={seed:'axis',mode:'fine',count:1},e=new Engine(replay)
    let err=0
    const r=sample([e],['Marked pair','Each other pair','Cube prediction','Parent'],t=>{
      const p=powers(e),q=Math.sin(2*t)**2/4
      err=Math.max(err,...p.map((v,i)=>Math.abs(v-(i?q:1-3*q))))
      return [p[0],p[1],1-3*q,parent(e)]
    })
    return {...r,replay,stats:[['Mode count','4'],['Peak error',sci(err)],['Each at π/4',r.series[0].values[32].toFixed(4)]],
      setup:'One linear cell, equal chamber amplitudes. Lift the 000 / 111 axis with the signed records and their base correction. Read the four orthonormal coordinates and the 36 parent powers summed together.',
      finding:'All four coordinates reach equal power at π/4. The marked pair returns at π/2. Throughout the cycle the parents read zero. The prediction overlaps the marked trace.',
      limit:'The hidden sector has energies 1 and 5. The original mixed-current experiment uses 2 and 6. A common shift preserves internal powers and changes the phase relative to other fields.'}
  }
  function rotations(){
    const replay={seed:'helix',mode:'fine',count:1}
    const a=new Engine(replay),b=new Engine(replay)
    b.y.set(b.y.map(v=>-v))
    const r=sample([a,b],['TIME','Other face','TIME reversed'],()=>[a.ring(0,0,0),a.ring(0,0,1),b.ring(0,0,0)])
    return {...r,replay,ylabel:'Loop current',stats:[['TIME',r.series[0].values[0].toFixed(6)],['Other face',r.series[1].values[0].toFixed(6)],['Face sum','0']],
      setup:'Excite the two transverse directions in quadrature with phases 0°, 120° and 240° on the three unmarked axes. Conjugate the preparation for the reversal control. Replay uses the positive TIME current.',
      finding:'TIME carries √3/8 and each other face carries −√3/24 in each chamber. Conjugation reverses the currents at unchanged site powers.',
      limit:'The phase is prepared. The stationary loop sum measures circulation within a cell, separate from flux across a port.'}
  }
  function raw(which){
    const e=new Engine()
    e.x.fill(0);e.y.fill(0)
    for(const {tile,sign} of pascal()){
      const j=which==='channel'?(tile>>2)&3:tile>>4
      e.x[tile]=e.x[tile+64]=sign*[0,1,-1,0][j]/Math.sqrt(24)
    }
    e.reference=e.measure()
    return e
  }
  function register(){
    const a=raw('face'),b=raw('channel')
    const d=new Engine()
    d.x.set(foldedLift([0,Math.SQRT1_2,-Math.SQRT1_2,0]));d.y.fill(0)
    d.reference=d.measure()
    const r=sample([a,b,d],['By face','By channel','Completed'],()=>[parent(a),parent(b),parent(d)])
    return {...r,ylabel:'Parent power',stats:[['Hidden · face','1/12'],['Hidden · channel','3/4'],['Hidden · complete','1']],
      setup:'Apply the same unit contrast between labels 1 and 2 to the 24 signed Yang Hui records. Group by missing face, then by first digit. In the last run add the uniquely determined base correction and normalize.',
      finding:'All three start at zero parent power. Only the completed pattern stays invisible. The cards report the fraction of total power in the four-mode hidden sector.',
      limit:'The grid and its sign rule determine the support. The base correction follows from requiring a closed linear evolution with the stated generator.'}
  }
  function ports(){
    const replay={seed:'helix',mode:'fine',count:2,interface:'resolved',port:0}
    const a=new Engine(replay),b=new Engine({...replay,interface:'uniform'})
    const r=sample([a,b],['Receiver','Hidden there','Uniform port','Transfer cap'],()=>[a.measure().cells[1],powers(a,1).reduce((x,y)=>x+y,0),b.measure().cells[1],3/11],.25,200)
    const peaks=r.series.map(s=>peak(s.values))
    return {...r,replay,stats:[['Peak received',peaks[0].toFixed(5)],['Peak hidden',peaks[1].toFixed(5)],['Uniform',sci(peaks[2])]],
      setup:'Two cells with an empty receiver. Launch the oriented contrast on the source at port 0 and unit coupling. Compare resolved overlaps with averaging within the four-child groups.',
      finding:'The resolved port transfers power and the uniform port blocks it. A stationary source component traps 8/11 of the initial power, limiting transmission to 3/11 for this launch.',
      limit:'The projected receiver power counts only its chamber-even hidden cube. The cap is analytic. The other curves use the full two-cell solver.'}
  }
  function star(){
    const replay={seed:'helix',mode:'fine',count:5,interface:'resolved',kappa:.025}
    const a=new Engine(replay),sigma=Math.sqrt(713/10368)
    const dt=Math.PI/(2*replay.kappa*sigma*100)
    const r=sample([a],['Four ports','Marked port','Each other','Weak limit'],t=>{
      const p=a.measure().cells
      return [p[1]+p[2]+p[3]+p[4],p[1],p[2],Math.sin(replay.kappa*sigma*t)**2]
    },dt,100)
    return {...r,replay,stats:[['At predicted time',r.series[0].values.at(-1).toFixed(6)],['Coupling','0.025'],['Time',r.x.at(-1).toFixed(3)]],
      setup:'Four empty neighbors at port labels 0 to 3. Use the same circulating preparation as the pair. The reference is sin²(κσt) with σ² = 713/10368. Sample up to its first maximum. Replay opens the 3D state at time 1.',
      finding:'Opening all four ports releases the power trapped by one bond. Most enters the three unmarked neighbors in equal shares. The engine and weak-limit traces nearly overlap.',
      limit:'Approaching full transfer requires increasingly long times as coupling falls. This is a finite star with no further connections.'}
  }
  function vacancy(){
    const replay={mode:'fine',count:1,seed:'helix',g:1}
    const a=new Engine(replay),b=new Engine({...replay,g:0})
    const r=sample([a,b],['Outside cube','Parent','Linear control'],()=>[Math.max(0,1-hidden(a)),parent(a),Math.max(0,1-hidden(b))],.05,120)
    const peaks=r.series.map(s=>peak(s.values))
    return {...r,replay,stats:[['Peak outside',sci(peaks[0])],['Peak parent',sci(peaks[1])],['Linear error',sci(peaks[2])]],
      setup:'One cell, same unit circulation preparation with and without the optional contact term. Measure power outside the folded cube and total parent power.',
      finding:'The contact law drives the state outside the hidden cube before the parents show a substantial response. The linear control stays inside.',
      limit:'This closure test uses the optional vacancy law at g = 1. It does not establish spontaneous handedness.'}
  }
  return {foldedPowers:powers,folded:[
    {label:'Four hidden coordinates',run:axis},
    {label:'Circulation and reversal',run:rotations},
    {label:'Pascal signs and base correction',run:register},
    {label:'Transmission to an empty cell',run:ports},
    {label:'Nonlinear leakage',run:vacancy},
    {label:'Open all four ports',run:star}
  ]}
})()
if(typeof module!=='undefined')module.exports=Folded
