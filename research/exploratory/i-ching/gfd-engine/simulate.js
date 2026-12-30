#!/usr/bin/env node
'use strict'
// Reproducible fixed-time sampling independent of the browser frame rate.
const {Engine}=require('./engine')
const Diagnostics=require('./diagnostics')
const fs=require('node:fs')
function main(file,output,...extra){
  if(extra.length)throw Error('Too many arguments. See --help.')
  if(file==='--help'){
    console.log('node simulate.js [experiment.json | snapshot.json] [final-state.json] > trace.csv\nnode simulate.js --check')
    return
  }
  if(file==='--check'){
    const results=Diagnostics.experiments.map(Diagnostics.verify)
    console.log(JSON.stringify(results,null,2))
    if(results.some(r=>!r.passed))process.exitCode=1
    return
  }
  const input=file?JSON.parse(fs.readFileSync(file,'utf8')):{}
  if(!input||typeof input!=='object'||Array.isArray(input))throw Error('Expected an experiment or saved state')
  const job=Object.hasOwn(input,'version')?{snapshot:input}:input
  if(Object.keys(job).some(k=>!['config','snapshot','samples','interval'].includes(k))||
     ('snapshot' in job&&'config' in job))throw Error('Specify config or snapshot, with optional samples and interval')
  const {samples=240,interval=1/60,config={},snapshot}=job
  if(!Number.isInteger(samples)||samples<1||samples>1000000||!Number.isFinite(interval)||interval<=0||interval>100)
    throw Error('Choose 1 to 1,000,000 samples and a positive interval ≤100')
  const e='snapshot' in job?Engine.from(snapshot):new Engine(config)
  if(output&&fs.existsSync(output))throw Error('Refusing to overwrite '+output)
  console.log(Diagnostics.header(e).join(','))
  for(let i=0;i<=samples;i++){
    if(i)e.step(interval)
    const m=e.measure()
    if(!Diagnostics.withinLimits(m,e.reference))throw Error('Solver drift limit exceeded at time '+e.time)
    console.log(Diagnostics.row(Diagnostics.observe(e,m)).join(','))
  }
  if(output)fs.writeFileSync(output,JSON.stringify(e.snapshot()),{flag:'wx'})
}
try{main(...process.argv.slice(2))}catch(error){
  console.error('Simulation stopped. '+error.message)
  process.exitCode=1
}
