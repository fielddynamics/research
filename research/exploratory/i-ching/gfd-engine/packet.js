/* Study 14. A travelling perturbation on the resolved 17-site cluster. */
const Packet=(()=>{
  'use strict'
  const {Engine,dot}=typeof module==='undefined'?GFD:require('./engine')
  const mass=typeof module==='undefined'?Mass:require('./mass')
  const {field,combine,centroid}=typeof module==='undefined'?Probe:require('./probe')
  let gamma
  function launch(e,phase,direction,link=null){
    const u=gamma??=mass.ground(mass.periodic()).u
    const x=new Float64Array(e.length),y=x.slice()
    if(link!==null){
      if(!Array.isArray(link)||link.length!==2||link.some(i=>!Number.isInteger(i)||i<0||i>=128))throw Error('Invalid tile pair')
      const a=132+link[0],b=660+link[1]
      if(Math.abs(e.weight(a,b)+2/3)>1e-10)throw Error('Choose a matched port link')
      x[a]=Math.cos(phase)*Math.SQRT1_2; y[a]=Math.sin(phase)*Math.SQRT1_2
      x[b]=direction*y[a]; y[b]=-direction*x[a]
      return {x,y}
    }
    // Cell 1 is on the second sublattice, cell 5 on the first.
    for(const i of [1,5]){
      const a=i===1?132:0,local=u.subarray(a,a+132)
      const c=1/Math.sqrt(2*dot(local,local)),phi=phase-(i===5?direction*Math.PI/2:0)
      for(let j=0;j<132;j++){
        x[132*i+j]=c*Math.cos(phi)*local[j]
        y[132*i+j]=c*Math.sin(phi)*local[j]
      }
    }
    return {x,y}
  }
  function run({link=null,g=1,eps=1e-5,phase=0,direction=1,duration=1,steps=20,scale=1,makeEngine=opts=>new Engine(opts)}={}){
    if(!Number.isFinite(phase)||![1,-1].includes(direction)||!(eps>=1e-8&&eps<=.01&&duration>=.1&&duration<=5&&scale>=0&&scale<=1.5&&Number.isInteger(steps)&&steps>=4&&steps<=500))throw Error('Invalid packet')
    const pair=[1,-1,0].map(()=>makeEngine({count:17,g,seed:'transfer'}))
    const sites=pair[0].cells.sites,axis=sites.map(a=>dot(a,sites[5])/Math.sqrt(8))
    const w=launch(pair[0],phase,direction,link)
    // Oddness makes the negative vacuum run redundant. Match finite probe powers.
    for(let k=0;k<pair.length;k++){
      const e=pair[k]
      for(let i=0;i<e.length;i++){
        e.x[i]=(k===2?0:scale*e.x[i])+(k===1?-eps:eps)*w.x[i]
        e.y[i]=(k===1?-eps:eps)*w.y[i]
      }
    }
    const result=[],h=duration/steps
    for(let j=0;j<=steps;j++){
      if(j)for(const e of pair)e.step(h)
      const a=centroid(combine(field(pair[0]),field(pair[1]),.5/eps),axis,132)
      const b=centroid(combine(field(pair[2]),null,1/eps),axis,132)
      result.push({t:j*h,source:a.position,vacuum:b.position,delta:a.position-b.position,norm:a.norm,
        acceleration:a.acceleration-b.acceleration,velocity:a.velocity-b.velocity,
        sourceVelocity:a.velocity,vacuumVelocity:b.velocity})
    }
    return result
  }
  return {run,launch}
})()
if(typeof module!=='undefined')module.exports=Packet
