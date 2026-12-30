/* Common experiment definitions, validation and export for the browser and CLI. */
const Experiments=(()=>{
  'use strict'
  const node=typeof module!=='undefined'
  const cases=Object.assign({},...(node?['mass','spectral','probe','fields','memory','circulation','inertia','autonomy','feedback','reduction','effective','quotient','folded','core_lab','native_lab','action_lab','selection_lab','source_lab','range_lab','collective_lab','geometry16_lab','persistent_lab','clock18_lab','records19_lab','hold20_lab','tree21_lab','square22_lab','child24_lab','core25_lab','transmission27_lab','det28_lab','closure29_lab'].map(f=>require('./'+f)):[Mass,Spectral,Probe,Fields,Memory,Circulation,Inertia,Autonomy,Feedback,Reduction,Effective,Quotient,Folded,CoreLab,NativeLab,ActionLab,SelectionLab,SourceLab,RangeLab,CollectiveLab,Geometry16Lab,PersistentLab,Clock18Lab,RecordLab19,HoldLab20,TreeLab21,SquareLab22,ChildLab24,CoreLab25,TransmissionLab27,DetLab28,ClosureLab29]))
  const source=(id,task)=>task.run?'solver':id==='determinant'?'det28_data.py':id==='transmission'?'transmission27_data.py':id==='hourglass'?'core25_data.py':id==='dressing'?'child24_data.py':id==='square'?'square22_data.py':id==='relay'?'tree21_data.py':id==='retention'?'hold20_data.py':id==='records'?'records19.py':id==='timing'?'clock18_data.py':id==='persistent'?'persistent_data.py':id==='geometry'?'geometry16_data.py':id==='collective'?'collective_data.py':id==='inertia'?'inertia.py':'spectral.py'
  const tracks={
    field29:['Field closure','Is this field stationary up to one shared phase?','CLOSURE29.md'],
    determinant:['Determinant','Does field closure measure the full frame?','DET28.md'],
    transmission:['Transmission','Does native transfer give Paper 07’s gravitational coupling?','TRANSMISSION27.md'],
    hourglass:['Hourglass core','Can a core current sustain a source and accelerate probes alike?','CORE25.md'],
    dressing:['Recursive children','Can a resolved child oscillator generate gravity?','CHILD24.md'],
    square:['Core circulation','Which four currents carry the answer?','SQUARE22.md'],
    relay:['Recursive relay','Can two records compose without clearing?','RELAY21.md'],
    retention:['Record retention','What does a receiver keep when the exterior is cleared?','HOLD20.md'],
    records:['Record transfer','Does a larger message slow every outside clock?','RECORDS19.md'],
    timing:['Closure clocks','Does closure time act like a gravitational clock?','CLOCKS18.md'],
    persistent:['Persistent closure','Can persistent structure source gravity?','PERSISTENT.md'],
    geometry:['External geometry','Does the acoustic metric also govern gravity?','GEOMETRY.md'],
    collective:['Collective closure','Does field closure produce a gravitational source?','COLLECTIVE.md'],
    range:['Spatial response','Does a moving probe feel a universal attraction?','RANGE.md'],
    source:['Closure source','Does a closed field generate a scalar source?','SOURCE.md'],
    selection:['Flow & gravity','Which signals emerge from the native field?','SELECTION.md'],
    action:['Optimal closure','Does the native action select a moving field?','ACTION.md'],
    native:['Native dynamics','What does one cell generate without a supplied π sequence?','NATIVE.md'],
    octa:['Octahedral core','Can the I Ching paths and the engine give the same BBP weights?','CORE_TEAM.md'],
    folded:['Folded cube','Where do the other two cube directions live?','FOLDED.md'],
    effective:['Minimal field','Can parent history and hidden modes recover every loop?','EFFECTIVE.md'],
    realization:['Model comparison','How many amplitudes does each measurement require?','RANKS.md'],
    quotient:['Pascal currents','When can the signed Pascal modes be removed?','QUOTIENT.md'],
    memory:['Child memory','Can parent history predict the receiving cube?','MEMORY.md'],
    inertia:['Inertia','How does child motion change the band mass?','INERTIA.md'],
    circulation:['Persistent current','Can hidden children sustain a current?','CIRCULATION.md'],
    autonomy:['TIME selection','Can unforced dynamics distinguish TIME?','AUTONOMY.md'],
    feedback:['Source response','How much of the probe signal depends on child motion?','FEEDBACK.md'],
    register:['I Ching & Pascal','How do six lines encode the signed child pattern?','CIRCULATION.md'],
    mass:['Effective mass','Can the dynamics populate the lowest band?','MASS.md'],
    light:['Light propagation','Does a crossing split linearly in every direction?','SPECTRAL.md'],
    spin:['Spin & topology','Does a geometric phase imply spin ½?','SPECTRAL.md'],
    gravity:['Gravity probe','Does a source deflect a weak probe?','PROBE.md'],
    gauge:['Electromagnetism','Which phase changes affect a loop current?','FIELDS.md'],
    closure:['Recursive closure','Do the child tiles fix a coupling or a clock?','FIELDS.md']
  }
  function get(id,index){
    if(!Object.hasOwn(tracks,id)||!Number.isInteger(index)||!cases[id][index])throw Error('Unknown experiment')
    return cases[id][index]
  }
  function list(){
    return Object.keys(tracks).flatMap(id=>cases[id].map(({label,run},index)=>({id,index,label,source:source(id,{run})})))
  }
  function run(id,index,snapshot){
    if(id==='field29'&&index===-1)return {...cases.current(snapshot),id,index,source:'solver'}
    if(id==='realization'&&index===-1){
      const result=cases.compare(snapshot)
      return {...result,id,index,label:'Current lab state',source:'solver'}
    }
    const task=get(id,index),result=task.run?task.run():task
    const {x,series,stats}=result
    if(!Array.isArray(x)||x.length<2||x.some((v,i)=>!Number.isFinite(v)||(i&&v<=x[i-1]))||
       !series?.length||series.some(s=>!s.name||s.values.length!==x.length||s.values.some(v=>!Number.isFinite(v)))||
       stats?.length!==3||stats.some(row=>row.length!==2||row.some(q=>typeof q!=='string'||!q))||
       ['xlabel','ylabel','finding','setup','limit'].some(k=>!result[k]))
      throw Error('Incomplete experiment result for '+id+' '+index)
    return {...result,id,index,label:task.label,source:source(id,task)}
  }
  function csv(r){
    const quote=s=>'"'+String(s).replaceAll('"','""')+'"'
    return [[r.xlabel,...r.series.map(s=>s.name+' ('+r.ylabel+')')].map(quote).join(','),
      ...r.x.map((x,i)=>[x,...r.series.map(s=>s.values[i])].join(','))].join('\n')+'\n'
  }
  return {tracks,get,list,run,csv}
})()
if(typeof module!=='undefined'){
  module.exports=Experiments
  if(require.main===module){
    const [id,n='0',flag,...rest]=process.argv.slice(2)
    try{
      if(!id||id==='--list')console.log(JSON.stringify(Experiments.list(),null,2))
      else if(id==='--check'){
        for(const {id,index} of Experiments.list()){
          const r=Experiments.run(id,index)
          console.log('PASS',id,index,r.label,r.x.length,'samples',r.source)
        }
      }else{
        if(rest.length||flag&&flag!=='--csv')throw Error('Use node experiments.js TRACK INDEX [--csv]')
        const result=Experiments.run(id,Number(n))
        if(flag)process.stdout.write(Experiments.csv(result))
        else console.log(JSON.stringify(result,null,2))
      }
    }catch(err){console.error(err.message);process.exitCode=1}
  }
}
