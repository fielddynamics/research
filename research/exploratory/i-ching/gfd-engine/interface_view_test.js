/* Run with node interface_view_test.js. No browser or canvas package needed. */
'use strict'
const assert=require('node:assert/strict')
const {Engine}=require('./engine')
const matrix=require('./interface_view')
const noop=()=>{}
const context=new Proxy({createLinearGradient:()=>({addColorStop:noop})},{get:(obj,key)=>obj[key]??noop})
let width=1024,height=555
const canvas={getContext:()=>context,getBoundingClientRect:()=>({width,height})}
function points(){
  // Discover bounds entirely via the public pointer API.
  let left,top
  outer:for(let y=0;y<height;y+=8)for(let x=0;x<width;x+=8)if(matrix.pick(x,y)){
    left=x;top=y;break outer
  }
  assert(Number.isFinite(left))
  while(matrix.pick(left-1,top))left--
  while(matrix.pick(left,top-1))top--
  let size=0
  while(matrix.pick(left+size,top))size++
  assert.equal(matrix.pick(left,top+size),null)
  return {left,top,size}
}
for(const options of [
  {mode:'fine',interface:'resolved',count:17},
  {mode:'fine',interface:'uniform',count:5},
  {mode:'fine',interface:'resolved',count:2,kappa:0},
  {mode:'coarse',count:5}
]){
  const e=new Engine(options)
  // Exercise all signs, including nontrivial flux on the second shell.
  for(let i=0;i<e.length;i++){
    e.x[i]=Math.cos(i*.51)/Math.sqrt(e.length)
    e.y[i]=Math.sin(i*.51)/Math.sqrt(e.length)
  }
  const flux=e.measure().flux
  for(const [index,[a,b,port]] of e.cells.bonds.entries()){
    const rows=e.local.ports[0][port].flat(),cols=e.local.ports[1][port].flat()
    const W=e.portWeights(port)
    for(const key of ['weight','current']){
      width=key==='weight'?1024:320;height=key==='weight'?555:440
      matrix.draw(canvas,e,{},index,key)
      const {left,top,size}=points(),step=size/rows.length
      let total=0
      rows.forEach((r,y)=>cols.forEach((c,x)=>{
        const {i,j,current,weight,phase}=matrix.pick(left+(x+.5)*step,top+(y+.5)*step)
        assert.equal(i,a*e.stride+r)
        assert.equal(j,b*e.stride+c)
        assert.equal(weight,W[y][x])
        assert(current===e.current(i,j))
        assert(Math.abs(Math.sin(phase)-Math.sin(.51*(j-i)))<1e-12)
        total+=current
      }))
      assert(Math.abs(total-flux[index])<1e-14)
    }
  }
}
const e=new Engine({count:2,seed:'origin'})
matrix.draw(canvas,e,{},0,'weight')
const {left,top}=points()
assert.equal(matrix.pick(left,top).phase,null)
matrix.draw(canvas,e,{},1,'weight')
assert.equal(matrix.pick(left,top),null)
console.log('Interface matrices, picking, phases and signed flux passed')
