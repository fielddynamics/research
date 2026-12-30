/* Matched-drive susceptibility at the bottom of the periodic linear band.
   The source is on site 0. Density forcing is an explicit alternative. */
const GravityPole=(()=>{
  'use strict'
  const node=typeof module!=='undefined'
  const {Engine,dot}=node?require('./engine'):GFD
  const mass=node?require('./mass'):Mass
  function measure(law='resolved'){
    const lattice=mass.periodic(law),q=mass.ground(lattice),curvature=mass.curvature(lattice,q)
    const u=q.u.slice(0,132)
    let contrast
    const rows=['origin','tile102','transfer','whirl','reverseWhirl'].map(seed=>{
      const e=new Engine({seed}),norm=e.reference.norm
      const rho=e.x.map((x,i)=>(x*x+e.y[i]**2)/norm)
      if(seed==='transfer'){
        const other=rho.map((_,i)=>i<128?rho[i^64]:0)
        contrast={A:dot(u,other),B:dot(u,rho)}
      }
      return {seed,amplitude:(dot(u,e.x)**2+dot(u,e.y)**2)/(curvature*norm),
        density:dot(u,rho)**2/curvature}
    })
    return {energy:q.E,curvature,rows,contrast}
  }
  return {measure}
})()
if(typeof module!=='undefined')module.exports=GravityPole
