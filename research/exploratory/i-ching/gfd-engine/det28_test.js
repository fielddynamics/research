'use strict'
const engine=require('./det28'),d=require('./det28_data'),assert=require('node:assert/strict')
let err=0
function check(x,y){
  err=Math.max(err,Math.abs(x-y))
  assert(Math.abs(x-y)<2e-12,x+' vs '+y)
}
for(let i=-1;i<21;i++){
  const r=engine.pin(i),ref=i<0?d.base:d.pins[i]
  for(const k of ['remote','projected','origin','current'])check(r[k],ref[k])
}
for(const r of d.rows.filter((_,i)=>i%10===0)){
  const triples=engine.returns(r.t)
  for(const k of ['free','watched','bypass']){
    check(triples.reduce((a,b)=>a+b[k],0)/21,r[k+'Power'])
  }
}
console.log('PASS all 21 pins, unpinned reference and 8 return times. Maximum absolute error',err)
