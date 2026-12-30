/* Canvas-independent hit testing, layer and register checks. Run with node renderer_test.js. */
'use strict'
const assert=require('node:assert/strict')
const fs=require('node:fs')
const vm=require('node:vm')
const GFD=require('./engine')
const noop=()=>{}
const ctx=new Proxy({createRadialGradient:()=>({addColorStop:noop})},{get:(obj,k)=>obj[k]??noop})
const canvas={getContext:()=>ctx,getBoundingClientRect:()=>({width:950,height:566})}
const {Viewer}=vm.runInNewContext(fs.readFileSync(__dirname+'/render.js','utf8')+'\nScene',{
  GFD,devicePixelRatio:1,document:{createElement:()=>canvas}
})
const view=new Viewer(canvas)
// A tilted foreground surface changes depth across the same intersection.
const t=[[0,0,0],[60,0,0],[0,60,0]]
view.tiles=[[0,t],[1,[[0,0,-1],[60,0,1],[0,60,-1]]],[2,[[0,0,9],[0,20,9],[0,40,9]]]]
assert.equal(view.pick(5,5),0)
assert.equal(view.pick(45,5),1)
assert.equal(view.pick(55,55),-1)
view.hits=[[3,[5,5,-2],3]]
assert.equal(view.pick(5,5),3)
assert.equal(view.pick(9,5),0)

for(const mode of ['coarse','fine','return']){
  const e=new GFD.Engine({mode,seed:'origin',count:mode==='fine'?17:1})
  e.step(.08)
  const m=e.measure(),n=e.stride
  view.reset(e.config.count)
  view.view='orbit'
  view.layers.phase=view.layers.current=true
  view.draw(e,m)
  assert.equal(view.tiles.length,n===15?0:(n-4)*e.config.count)
  assert.equal(view.hits.length,(n===15?15:n-3)*e.config.count)
  for(const [id,p] of view.hits)if(n===15||id%n===n-4)assert.equal(view.pick(...p),id)
  if(n===15)continue
  view.layers.b=false
  view.draw(e,m)
  assert(view.tiles.every(([i])=>e.local.nodes[i%n].side===0))
  view.layers.b=true
  view.cell=e.config.count-1
  for(const kind of ['face','walsh']){
    view.view=kind
    view.draw(e,m)
    const [,[x,y],half]=view.hits[0]
    assert.equal(view.pick(x-half-1,y),-1)
    for(const [id,p] of view.hits)assert.equal(view.pick(...p),id)
    assert.equal(view.hits.length,n-4)
    if(kind==='walsh'){
      const sum=view.spectrum.reduce((s,v)=>s+GFD.dot(v,v),0)
      let expected=0
      for(const [i] of view.hits)expected+=GFD.val(e.x,e.y,i)
      assert(Math.abs(sum-expected)<1e-12)
    }
  }
  view.cell=0
}
// Two occupied sites with a relative quarter turn give exactly one arrow.
// Reverse the imaginary part and both the arrow and phase hand must flip.
const pair=new GFD.Engine({mode:'return',seed:'origin'})
const strokes=[]
let path
ctx.beginPath=()=>{path=[]}
ctx.moveTo=ctx.lineTo=(x,y)=>path.push([x,y])
ctx.stroke=()=>strokes.push([ctx.strokeStyle,path])
for(const sign of [1,-1]){
  pair.y[1]=sign
  strokes.length=0
  view.draw(pair,pair.measure())
  const start=view.hits[0][1],end=view.hits[1][1]
  const head=strokes.filter(([color])=>color==='#0b1624')
  assert.equal(head.length,1)
  const tip=head[0][1][1]
  assert(sign*(tip[0]-(start[0]+end[0])/2)>0)
  const hands=strokes.filter(([color])=>color==='#05101b')
  assert.equal(hands.length,2)
  assert(sign*(end[1]-hands[1][1][1][1])>0)
}
console.log('Renderer checks passed')
