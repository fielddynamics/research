'use strict'
const assert=require('node:assert/strict'),p=require('./square22')
const full=process.argv.includes('--full')
const d=require('./square22_data')
let worst=0,n=0
for(const [mode,words] of [['native',full?[...Array(16).keys()]:[1]],['offset',full?[5,7]:[]],['linear',full?[1,6]:[]]]){
  const a=d[mode]
  for(const w of words){
    const e=p.launch(w,mode==='offset'?Math.PI/2:0,2,mode==='linear'?0:1)
    for(let k=0;k<=(full?240:165);k++){
      if(k)e.step(.05)
      const q=p.read(e)
      q.flow.forEach((v,j)=>{worst=Math.max(worst,Math.abs(v-a.flow[k][w][j]))})
      assert.equal(q.turn,a.turns[k][w])
      if(mode==='native'&&k===165)assert.equal(q.turn,-d.onset.sign[w]||0)
      n++
    }
    console.log(mode,w,'worst error',worst)
  }
}
assert(worst<1e-9)
console.log('PASS square native edges and orientation',n,'states')
