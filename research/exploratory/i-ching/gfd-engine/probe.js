/* Directional response in the open Hadamard cluster. See PROBE.md. */
const Probe=(()=>{
  'use strict'
  const api=typeof module==='undefined'?GFD:require('./engine')
  const {Engine}=api
  function prepare(config,source,amplitude,probe,quadrature){
    const e=new Engine(config)
    const scalar=e.stride-4
    e.x.fill(0);e.y.fill(0)
    e.x[source*e.stride+scalar]=amplitude
    if(quadrature)e.y[scalar]=probe
    else e.x[scalar]=probe
    e.reference=e.measure()
    e.initial=e.snapshot()
    return e
  }
  // Velocity and second time derivative of the complex field. Each pair
  // has a real potential, with derivative obtained from its radial speed.
  function field(e){
    const {x,y,length:n,config:{g}}=e
    const [vx,vy,ax,ay]=Array.from({length:4},()=>new Float64Array(n))
    e.multiply(y,x,vx,vy)
    for(let i=0;i<n;i++)vy[i]*=-1
    if(g)for(const [i,j] of e.pairs){
      const r=Math.sqrt((x[i]**2+y[i]**2+x[j]**2+y[j]**2)/2)
      const v=g*r/(1-r)
      vx[i]+=v*y[i];vy[i]-=v*x[i];vx[j]+=v*y[j];vy[j]-=v*x[j]
    }
    e.multiply(vy,vx,ax,ay)
    for(let i=0;i<n;i++)ay[i]*=-1
    if(g)for(const [i,j] of e.pairs){
      const r=Math.sqrt((x[i]**2+y[i]**2+x[j]**2+y[j]**2)/2)
      if(!r)continue // the entire derivative of r*z is zero at z=0
      const v=g*r/(1-r)
      const dv=g*(x[i]*vx[i]+y[i]*vy[i]+x[j]*vx[j]+y[j]*vy[j])/(2*r*(1-r)**2)
      for(const k of [i,j]){
        ax[k]+=v*vy[k]+dv*y[k]
        ay[k]-=v*vx[k]+dv*x[k]
      }
    }
    return [x,y,vx,vy,ax,ay]
  }
  function combine(plus,minus,scale){
    return plus.map((a,j)=>a.map((v,i)=>(v-(minus?minus[j][i]:0))*scale))
  }
  // The differential response is not generally norm preserving. Differentiate
  // its normalized first moment twice, retaining the derivatives of the norm.
  function centroid([x,y,vx,vy,ax,ay],lever,stride){
    let n=0,dn=0,ddn=0,m=0,dm=0,ddm=0
    for(let i=0;i<x.length;i++){
      const r=lever[Math.floor(i/stride)]
      const w=x[i]**2+y[i]**2,dw=2*(x[i]*vx[i]+y[i]*vy[i])
      const ddw=2*(vx[i]**2+vy[i]**2+x[i]*ax[i]+y[i]*ay[i])
      n+=w;dn+=dw;ddn+=ddw
      m+=r*w;dm+=r*dw;ddm+=r*ddw
    }
    const position=m/n,velocity=(dm-position*dn)/n
    const acceleration=(ddm-position*ddn-2*velocity*dn)/n
    return {position,velocity,acceleration,norm:n}
  }
  function trace({count=17,source=1,g=1,kappa=1,amplitude=1,quadrature=false,eps=1e-5,
                  duration=1,steps=40,substeps=1}={}){
    if(![2,5,17].includes(count)||!Number.isInteger(source)||source<1||source>=count||
       !Number.isFinite(amplitude)||amplitude<=0||amplitude>1||typeof quadrature!=='boolean'||
       !Number.isFinite(eps)||eps<1e-8||eps>.1||!Number.isFinite(duration)||duration<=0||duration>4||
       !Number.isInteger(steps)||steps<1||steps>1000||!Number.isInteger(substeps)||substeps<1||substeps>100)
      throw Error('Invalid source or probe settings')
    const cfg={mode:'fine',seed:'origin',count,interface:'resolved',g,kappa,omega:0}
    const launch=(a,b)=>prepare(cfg,source,a,b,quadrature)
    // The no-source negative branch is exactly the negative of the positive
    // one by global phase symmetry. No power subtraction is used for D.
    const plus=launch(amplitude,eps),minus=launch(amplitude,-eps),free=launch(0,eps)
    const sites=plus.cells.sites,axis=sites[source],distance=Math.hypot(...axis)
    const lever=sites.map(v=>api.dot(v,axis)/distance)
    const rows=[]
    let normDrift=0,energyDrift=0,maxRadius=0
    for(let j=0;j<=steps;j++){
      for(const e of [plus,minus,free]){
        if(j)for(let i=0;i<substeps;i++)e.step(duration/(steps*substeps))
        const m=e.measure()
        normDrift=Math.max(normDrift,Math.abs(m.norm/e.reference.norm-1))
        energyDrift=Math.max(energyDrift,Math.abs(m.energy-e.reference.energy)/Math.max(1,Math.abs(e.reference.energy)))
        maxRadius=Math.max(maxRadius,m.maxR)
      }
      const a=field(plus),b=field(minus)
      const D=combine(a,b,.5/eps),B=combine(field(free),null,1/eps)
      const d=centroid(D,lever,plus.stride),base=centroid(B,lever,plus.stride)
      let norm2=0
      for(let i=0;i<plus.length;i++)norm2+=(D[0][i]-B[0][i])**2+(D[1][i]-B[1][i])**2
      rows.push({time:j*duration/steps,shift:d.position-base.position,
        velocity:d.velocity-base.velocity,accel:d.acceleration-base.acceleration,
        responseNorm:d.norm,fieldChange:Math.sqrt(norm2),
        // Contrast in whole-field centroids includes coherent interference.
        mixed:(centroid(a,lever,plus.stride).position-centroid(b,lever,plus.stride).position)/2})
    }
    if(!(normDrift<1e-7&&energyDrift<1e-7&&maxRadius<1)||
      rows.some(r=>!Object.values(r).every(Number.isFinite)))throw Error('Source–probe accuracy check failed')
    return {rows,distance,normDrift,energyDrift,maxRadius}
  }
  const f=v=>v===0?'0':v.toExponential(3)
  const peak=(data,key)=>Math.max(...data.rows.map(r=>Math.abs(r[key])))
  const curve=(data,key,name,scale=1)=>({name,values:data.rows.map(r=>r[key]*scale)})
  const setup='17 open cells, unit scalar source and a ±10⁻⁵ scalar probe at the central origin. Unit resolved coupling, depth term off.'
  const limit='Positive points toward the initial source. This centroid measures a change in the probe field. It has no mechanical mass calibration.'
  function experiment(label,fn){
    return {label,run:()=>({xlabel:'Model time',...fn()})}
  }
  const gravity=[
    experiment('Linear control',()=>{
      const data=trace({g:0,quadrature:true})
      return {
        x:data.rows.map(r=>r.time),ylabel:'Centroid shift × 10⁶',
        series:[curve(data,'mixed','Mixed field',1e6),curve(data,'shift','Isolated probe',1e6)],
        stats:[['Peak mixed shift',f(peak(data,'mixed'))],['Peak probe shift',f(peak(data,'shift'))],['Peak field error',f(peak(data,'fieldChange'))]],
        finding:'Changing the probe sign moves the combined intensity through interference. Subtracting complex fields first removes the source exactly in the linear model, up to roundoff.',
        setup:setup+' Source at √3. Probe phase 90°. Vacancy g = 0.',
        limit:'Mixed shift is half the difference of the two total centroids. The isolated shift compares the probe response with its source-free evolution.'
      }
    }),
    ...[1,5].map(source=>experiment(source===1?'Near source · √3':'Outer source · √8',()=>{
      const a=trace({source}),b=trace({source,quadrature:true})
      return {
        x:a.rows.map(r=>r.time),ylabel:'Probe shift × 10⁶',
        series:[curve(a,'shift','In phase',1e6),curve(b,'shift','Quarter turn',1e6)],
        stats:[['Accel at 1 · 0°',f(a.rows.at(-1).accel)],['Accel at 1 · 90°',f(b.rows.at(-1).accel)],['Peak radius',Math.max(a.maxRadius,b.maxRadius).toFixed(4)]],
        finding:source===1?'The two displacement curves end on the same side. Their accelerations at time 1 have opposite signs, so the response depends on probe phase.':'The outer displacement changes sign during the run. The probe response depends on relative phase and on the open boundary.',
        setup:setup+' Vacancy g = 1. Source at '+(source===1?'√3':'√8')+'.',
        limit
      }
    })),
    experiment('Distance scaling',()=>{
      const a=trace(),b=trace({source:5})
      const s=a.distance**2/b.distance**2
      return {
        x:a.rows.map(r=>r.time),ylabel:'Axial acceleration × 10³',
        series:[curve(a,'accel','Near',1e3),curve(b,'accel','Outer',1e3),curve(a,'accel','Near × 3/8',1e3*s)],
        stats:[['Near at 1',f(a.rows.at(-1).accel)],['Outer at 1',f(b.rows.at(-1).accel)],['Scaled near',f(s*a.rows.at(-1).accel)]],
        finding:'The outer response disagrees with a simple instantaneous inverse-square rescaling of the nearer trace. The source is a freely spreading pulse.',
        setup:setup+' In phase, vacancy g = 1. Compare √3 and √8.',
        limit:'Two shells differ in coordination and boundary exposure. This centroid acceleration cannot establish a universal force law.'
      }
    })
  ]
  return {gravity,trace,field,combine,centroid}
})()
if(typeof module!=='undefined')module.exports=Probe
