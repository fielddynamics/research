/* Observables consume the state without changing it. Each benchmark has its own solver. */
const Diagnostics = (() => {
  'use strict'
  const api=typeof module==='undefined'?GFD:require('./engine')
  const {Engine,read64,walsh}=api
  const cycle=[0,2,3,1]
  const turn=Array.from({length:64},(_,i)=>16*cycle[i>>4]+4*cycle[i>>2&3]+cycle[i&3])
  // Haar / prefix detail energies after the simultaneous rotation average.
  function invariant(x,y,off=0){
    const project=v=>turn.map((j,i)=>(v[off+i]+v[off+j]+v[off+turn[j]])/3)
    return read64(project(x),project(y),0)
  }
  function traceRanks(){
    const z=new Float64Array(64),r=[0,0,0,0]
    for(let i=0;i<64;i++){
      const v=z.slice();v[i]=1
      invariant(v,z).forEach((a,j)=>r[j]+=a)
    }
    return r
  }
  // Analytic identities and a sampled regression point from GFD64 power.csv.
  const experiments=[
    {
      name:'Hadamard return',note:'15 sites · all 15 basis returns at π',cfg:{mode:'return',seed:'corner'},duration:Math.PI,tol:1e-10,
      run(e){
        let err=0
        for(let j=0;j<15;j++){
          e.time=0;e.x.fill(0);e.y.fill(0);e.x[j]=1
          e.step(Math.PI)
          for(let i=0;i<15;i++){
            let expected=0
            if(j===0)expected=+(i===0)
            else if(j<7)expected=+(i===(j<=3?j+3:j-3))
            else if(i>=7&&(i<11)===(j<11))expected=.5-(i===j)
            err=Math.max(err,Math.hypot(e.x[i]-expected,e.y[i]))
          }
        }
        return err
      }
    },
    {
      name:'Signed transfer',note:'TetB to TetA · unit transfer at π/4',cfg:{mode:'fine',seed:'transfer'},duration:Math.PI/4,tol:1e-10,
      run(e){
        e.step(this.duration)
        const m=e.measure()
        return Math.max(Math.abs(m.power[0]/6-1),Math.abs(m.power[1]/6),Math.abs(m.power[2]/6))
      }
    },
    {
      name:'Recursive read',note:'Rotational detail ranks 1, 4, 16 and Walsh inversion',cfg:{mode:'fine',seed:'tile'},duration:0,tol:1e-10,
      run(){
        let error=0
        for(let i=0;i<64;i++){
          const v=Array(64).fill(0);v[i]=1
          walsh(walsh(v)).forEach((x,k)=>error=Math.max(error,Math.abs(x-v[k])))
        }
        return Math.max(error,...traceRanks().map((a,i)=>Math.abs(a-[1,1,4,16][i])))
      }
    },
    {
      name:'Four-port transport',note:'Stage IX · outward flux vs. power lost by cell 0',cfg:{mode:'coarse',seed:'origin',count:5},duration:1,tol:1e-7,
      run(e){
        const delta=1e-5
        e.step(1-delta)
        const before=e.measure().cells[0]
        e.step(delta)
        const flux=e.measure().flux
        e.step(delta)
        const after=e.measure().cells[0]
        if(!flux.length||flux[0]<1e-6)throw Error('No outward transfer')
        return Math.max(Math.abs((before-after)/(2*delta)-flux.reduce((a,b)=>a+b,0)),...flux.map(q=>Math.abs(q-flux[0])))
      }
    },
    {
      name:'Signed excitation',note:'GFD64 · 8.24845% signed power at t = 18.93 with zero face-loop sums',
      cfg:{mode:'fine',seed:'pulse',omega:1,g:1},duration:18.93,tol:1e-7,
      run(e){
        for(let j=0;j<1893;j++)e.step(.01)
        const m=e.measure()
        let error=Math.abs(100*m.signed/m.norm-8.24845314)
        for(const side of [0,1])for(const f of [0,1,2,3])error=Math.max(error,Math.abs(e.ring(0,side,f)))
        return error
      }
    },
    {
      name:'TIME current',note:'Experimental · signed initial slopes for ±0.125 bias',cfg:{mode:'fine',seed:'pulse',omega:1,g:1,bias:.125},duration:.01,tol:1e-7,
      run(){
        const dt=.00001
        let err=0
        for(const bias of [-.125,0,.125]){
          const e=new Engine({...this.cfg,bias})
          const predicted=-4*bias*(1-1/(Math.sqrt(8)-1))*33/32
          e.step(dt)
          for(let i=0;i<4;i++)err=Math.max(err,Math.abs(e.ring(0,1,i)/dt-(i===0?predicted:0)))
        }
        return err
      }
    }
  ]
  experiments.push(
    {
      name:'Resolved transfer',note:'Two cells · opposite base children · receiving power starts at 17t²/81',
      cfg:{mode:'fine',count:2,seed:'bridge'},duration:1,tol:1e-7,trace:'pair',
      run(){
        let err=0
        const dt=1e-5
        for(const port of [0,1,2,3])for(const law of ['resolved','uniform']){
          const e=new Engine({...this.cfg,port,interface:law})
          e.step(dt)
          err=Math.max(err,Math.abs(e.measure().cells[1]/dt**2-(law==='resolved'?17/81:0)))
        }
        return err
      }
    },
    {
      name:'Signed channel',note:'Two cells · the resolved port carries a signed mode with zero parent averages',
      cfg:{mode:'fine',count:2,seed:'opposite'},duration:1,tol:1e-7,trace:'pair',
      run(e){
        const dt=1e-5
        e.step(dt)
        const baseline=new Engine({...this.cfg,interface:'uniform'})
        baseline.step(1)
        return Math.max(baseline.measure().cells[1],Math.abs(e.measure().cells[1]/dt**2-2/3))
      }
    },
    {
      name:'Received circulation',note:'Port 0 · unbiased TetB contrast · opposite loop onsets on faces 1 and 3',
      cfg:{mode:'fine',count:2,seed:'pulse'},duration:.6,tol:1e-7,trace:'receiverB',
      run(e){
        const dt=1e-4
        e.step(dt)
        return Math.max(...[0,62/243,0,-62/243].map((x,f)=>Math.abs(e.ring(1,1,f)/dt**5-x)))
      }
    },
    {
      name:'TIME phase reversal',note:'Port 1 · reverse ±90° phase · odd part of the received face 3 current',
      cfg:{mode:'fine',count:2,port:1,phase:90,seed:'pulse'},duration:.6,tol:1e-7,trace:'receiverB',
      run(e){
        const dt=1e-4,other=new Engine({...this.cfg,phase:-90})
        e.step(dt);other.step(dt)
        return Math.abs((e.ring(1,1,3)-other.ring(1,1,3))/(2*dt**6)-2/27)
      }
    }
  )
  function verify(bench){
    try{
      const error=bench.run(new Engine(bench.cfg))
      return {name:bench.name,error,tolerance:bench.tol,passed:Number.isFinite(error)&&error<=bench.tol}
    }catch(e){return {name:bench.name,error:null,passed:false,reason:e.message,tolerance:bench.tol}}
  }
  function withinLimits(m,r){
    return Number.isFinite(m.energy)&&Number.isFinite(m.norm)&&Math.abs(m.norm/r.norm-1)<=1e-5&&
      Math.abs(m.energy-r.energy)<=1e-4*Math.max(1,Math.abs(r.energy))
  }
  function observe(e,m){
    const loops=e.stride===132?[0,1,2,3].map(f=>e.ring(0,1,f)):null
    const receive=loops&&e.config.count>1?Array.from({length:8},(_,k)=>e.ring(1,k>>2,k%4)):null
    return {...m,loops,receive}
  }
  function record(e,m){
    return {...observe(e,m),x:e.x.slice(),y:e.y.slice()}
  }
  function header(e){
    const receiver=e.stride===132&&e.config.count>1?['A','B'].flatMap(ch=>['TIME',1,2,3].map(f=>'cell_1_'+ch+'_'+f+'_loop')):[]
    return ['time','norm','energy','power_A','power_B','power_core_origin','signed_power','max_pair_radius',
      'B_TIME_loop','B_loop_1','B_loop_2','B_loop_3',...e.cells.sites.map((_,i)=>'cell_'+i),...e.cells.bonds.map(([a,b])=>'flux_'+a+'_'+b),...receiver]
  }
  function row(p){
    return [p.time,p.norm,p.energy,...p.power,p.loops?p.signed:'',p.loops?p.maxR:'',...(p.loops||['','','','']),...p.cells,...p.flux,...(p.receive||[])]
  }
  function links(e){
    const rows=[['time','law','kappa','source','destination','port','source_tile','destination_tile','weight','hopping','phase_difference_rad','current']]
    for(const [a,b,port] of e.cells.bonds){
      const ids=(s,cell)=>e.local.ports[s][port].flat().map(j=>cell*e.stride+j)
      const left=ids(0,a),right=ids(1,b),w=e.portWeights(port)
      const label=i=>e.local.nodes[i%e.stride].label.replace(' · ','')
      left.forEach((i,r)=>right.forEach((j,c)=>{
        const u=e.x[i]*e.x[j]+e.y[i]*e.y[j],v=e.x[i]*e.y[j]-e.y[i]*e.x[j]
        rows.push([e.time,e.stride===36?'primary':e.config.interface,e.config.kappa,a,b,port,
          label(i),label(j),w[r][c],e.weight(i,j),u||v?Math.atan2(v,u):'',e.current(i,j)])
      }))
    }
    return rows
  }
  return {links,invariant,traceRanks,experiments,verify,withinLimits,observe,record,header,row}
})()
if(typeof module!=='undefined')module.exports=Diagnostics
