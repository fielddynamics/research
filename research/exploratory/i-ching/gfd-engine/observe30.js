const Observe30=(()=>{
  'use strict'
  const node=typeof module!=='undefined'
  const {Engine,S,val}=node?require('./engine'):GFD
  const closure=node?require('./closure29'):Closure29
  const surface=node?require('./surface30'):Surface30
  const cache=new WeakMap()
  function launch(seed='base',count=1,g=1){
    const tile=Number.isInteger(seed)
    if(tile&&(seed<0||seed>127))throw Error('Invalid tile')
    const fixed=seed==='base'||seed==='off'
    const e=new Engine({seed:tile||fixed?'tile':seed,count,g})
    if(tile||fixed){
      e.x.fill(0);e.y.fill(0)
      if(tile)e.x[seed]=.75
      else e.x[seed==='off'?1:0]=Math.sqrt(6)
      e.reference=e.measure();e.initial=e.snapshot()
    }
    return e
  }
  const spin=(x,y)=>[0,1,2].map(i=>{
    const a=(i+1)%3,b=(i+2)%3
    return 2*(x[a]*y[b]-x[b]*y[a])
  })
  function quartet(e,k){
    const v=a=>[0,1,2].map(d=>(S[0][d]*a[k]+S[1][d]*a[k+1]+S[2][d]*a[k+2]+S[3][d]*a[k+3])/2)
    return spin(v(e.x),v(e.y))
  }
  function read(e,projection){
    if((e.stride!==132&&!(e.stride===134&&projection))||e.config.omega)throw Error('Use resolved cells with zero depth penalty')
    const {x,y}=e,m=e.measure(),r=closure.inspect(e)
    if(!cache.has(e))cache.set(e,surface.loops(e))
    let positive=0,negative=0,focus
    for(const poly of cache.get(e)){
      const a=surface.measure(e,poly)
      if(a.through>1e-8&&a.winding!==null){
        if(a.winding>0)positive++
        if(a.winding<0)negative++
      }
      if(poly.side==='A'&&poly.p.join()==='-1,-0.5,0.5')focus=a
    }
    const flows=[0,0],time=[0,0]
    for(let j=128;j<e.stride;j++){
      for(let k=e.H.ptr[j];k<e.H.ptr[j+1];k++){
        const i=e.H.j[k],n=e.local.nodes[i]
        if(!n||n.side<0)continue
        const current=e.current(i,j,e.H.v[k])
        flows[n.side]+=current
        if(n.f===0)time[n.side]+=current
      }
    }
    const [ox,oy]=projection||[x.slice(128,132),y.slice(128,132)]
    const origin=spin(ox.slice(1),oy.slice(1))
    const scalar=val(ox,oy,0),vector=[1,2,3].reduce((s,j)=>s+val(ox,oy,j),0)
    let pol=0,polTime=0
    for(let i=0;i<128;i+=4){
      const a=Math.hypot(...quartet(e,i))
      pol+=a
      if(i%64<16)polTime+=a
    }
    return {t:e.time,power:m.norm,energy:m.energy,shapeSpeed:r.speed,polarization:pol,timePolarization:polTime,
      positive,negative,winding:focus.winding,minFlow:focus.through,loopA:e.ring(0,0,0),loopB:e.ring(0,1,0),
      AtoOrigin:flows[0],OriginToB:-flows[1],timeAtoOrigin:time[0],originToTimeB:-time[1],scalar,vector,
      originSpin:Math.hypot(...origin),originX:origin[0],originY:origin[1],originZ:origin[2],outside:m.norm-m.cells[0]}
  }
  function* watch(e,steps=400,dt=.025){
    if(!Number.isSafeInteger(steps)||steps<0||!Number.isFinite(dt)||dt<=0)throw Error('Invalid sampling window')
    yield read(e)
    for(let j=0;j<steps;j++){e.step(dt);yield read(e)}
  }
  return {launch,read,watch,spin,quartet}
})()
if(typeof module!=='undefined'){
  module.exports=Observe30
  if(require.main===module){
    const [arg='base',steps='400',dt='.025',count='1',g='1']=process.argv.slice(2)
    const e=Observe30.launch(/^\d+$/.test(arg)?Number(arg):arg,+count,+g)
    for(const row of Observe30.watch(e,+steps,+dt)){
      if(row.t===0)console.log(Object.keys(row).join(','))
      console.log(Object.values(row).join(','))
    }
  }
}
