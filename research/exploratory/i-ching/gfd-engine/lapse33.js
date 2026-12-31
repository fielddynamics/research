// Instantaneous relative phase speeds of two tangent probes on TIME face A.
// Each starts with equal phases on its two sites. Choose a quadrature on
// the contact tile so that the pair radius is unchanged to first order.
const Lapse33=(()=>{
  function read(e,cell=0){
    const b=cell*e.stride
    const q=i=>e.x[b+i]**2+e.y[b+i]**2
    const radius=Math.sqrt((q(6)+q(54))/2)
    return {radius,reference:1,sensitive:1-e.config.g*radius/(2*(1-radius))}
  }
  return {read}
})()
if(typeof module!=='undefined')module.exports=Lapse33
