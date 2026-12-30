// Send each real contrast through the four-port periodic solver.
const Transmission27=(()=>{
  'use strict'
  const node=typeof module!=='undefined',mass=node?require('./mass'):Mass
  const {q}=node?require('./transmission27_data'):TransmissionData27
  function read(t,kappa=1){
    const e=mass.periodic('resolved',kappa,0)
    const columns=q.map(col=>{
      e.x.fill(0);e.y.fill(0);e.time=0
      e.x.set(col,64)
      e.step(t)
      return q.map(row=>{
        let x=0,y=0
        for(let i=0;i<64;i++){
          x+=row[i]*e.x[132+i]
          y+=row[i]*e.y[132+i]
        }
        return [x,y]
      })
    })
    const matrix=q.map((_,i)=>columns.map(col=>col[i][0]**2+col[i][1]**2))
    return {columns,matrix}
  }
  return {read}
})()
if(typeof module!=='undefined')module.exports=Transmission27
