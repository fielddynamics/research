// Open diamond of resolved six-axis cells. Preserve the ordering of the 5/17 cell scenes.
const Cluster35=(()=>{
  'use strict'
  const node=typeof module!=='undefined'
  const {ball}=node?require('./range_study'):RangeStudy
  const sector=node?require('./sectors34'):Sectors34
  function start({depth=1,mode='zero',tile=6,g=1,model='corner',amp=.75,active=7}={}){
    if(!Number.isInteger(depth)||depth<1||depth>7||!Number.isInteger(active)||active<0||active>7)throw Error('Invalid cluster')
    const e=sector.start({mode,tile,count:1,g,model,amp})
    e.cells=ball(depth)
    e.config.count=e.cells.sites.length
    e.length=e.config.count*e.stride
    for(const key of ['x','y']){
      const a=new Float64Array(e.length)
      a.set(e[key])
      e[key]=a
    }
    e.pairs=[]
    e.build()
    // Only remove reciprocal axial hopping in the selected three neighbors.
    const {ptr,j,v}=e.H
    for(let cell=2;cell<=4;cell++)if(!(active&(1<<(cell-2)))){
      const base=cell*134+128
      for(let i=base;i<base+6;i++)for(let k=ptr[i];k<ptr[i+1];k++){
        if(j[k]>=base&&j[k]<base+6&&i!==j[k])v[k]=0
      }
    }
    e.reference=e.measure()
    e.initial=e.snapshot()
    return e
  }
  return {start}
})()
if(typeof module!=='undefined')module.exports=Cluster35
