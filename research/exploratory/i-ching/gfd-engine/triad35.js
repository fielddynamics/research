// Resolved clockwise and counterclockwise routes under the joint rotation.
const Triad35=(()=>{
'use strict'
const node=typeof module!=='undefined'
const s=node?require('./sectors34'):Sectors34
const {faces}=node?require('./time33'):Time33
const {start}=node?require('./cluster35'):Cluster35
const {read}=node?require('./lapse33'):Lapse33
const cell=i=>Math.floor(i/134)
function arcs(e,cut){
  const list=Array.from({length:e.length},()=>[])
  const {ptr,j,v}=e.H
  for(let a=0;a<e.length;a++)for(let k=ptr[a];k<ptr[a+1];k++){
    const b=j[k]
    if(e.current(a,b,v[k])>cut)list[a].push(b)
  }
  return list
}
// Find a path beginning with one directed edge of a wound face, crossing
// out through the center and into a second neighbor. Rotate to close it.
function path(list,a,b,rot){
  const end=rot[a],target=cell(end)
  const prev=new Int32Array(list.length).fill(-1),q=[b]
  prev[b]=a;prev[a]=a
  for(const i of q){
    if(i===end)break
    for(const j of list[i]){
      if(prev[j]>=0)continue
      if(cell(j)!==cell(i)&&!(cell(i)===2&&cell(j)===0||cell(i)===0&&cell(j)===target))continue
      prev[j]=i
      q.push(j)
    }
  }
  if(prev[end]<0)return null
  const seg=[]
  for(let i=end;i!==a;i=prev[i])seg.push(prev[i])
  seg.reverse()
  const loop=[...seg,...seg.map(i=>rot[i]),...seg.map(i=>rot[rot[i]])]
  if(new Set(loop).size!==loop.length)return null
  if(!loop.every((i,k)=>list[i].includes(loop[(k+1)%loop.length])))return null
  return loop
}
function witness(list,rots){
  for(const face of faces){
    const f=face.map(i=>i+396)
    if(!list[f[0]].includes(f[1]))f.reverse()
    if(!f.every((i,k)=>list[i].includes(f[(k+1)%3])))continue
    for(const rot of rots)for(let i=0;i<3;i++){
      const loop=path(list,f[i],f[(i+1)%3],rot)
      if(loop)return loop
    }
  }
}
function rotations(e){
  const rot=[]
  for(const o of s.globalOrbits(e))o.forEach((i,k)=>rot[i]=o[(k+1)%o.length])
  return [rot,rot.map(i=>rot[i])]
}
// Relabel the reflected launch before breaking ties in breadth-first search.
// Permutation (2 3) reflects y and z. Return paths in actual site IDs.
function reflect(i){
  const n=cell(i),k=i%134,p=[0,1,3,2]
  return 134*(n<3?n:7-n)+(k>=128?128+[0,2,1,3,5,4][k-128]:
      (k&64)+16*p[k>>4&3]+4*p[k>>2&3]+p[k&3])
}
function scan(config={}){
  const e=start({...config,depth:1}),rots=rotations(e),rows=[],paths=[]
  let hits=0,both=0,peak=0
  for(let n=0;n<=400;n++){
    if(n)e.step(.02)
    const [a,b,c]=[2,3,4].map(i=>s.loopCount(e,i))
    let list=a&&b&&c?arcs(e,1e-8):null
    const mirror=config.tile===9
    if(list&&mirror)list=list.map((_,i)=>list[reflect(i)].map(reflect).sort((x,y)=>x-y))
    const [u,v]=list?rots.map(r=>witness(list,[r])):[]
    if(mirror){
      for(const route of [u,v])if(route)for(let k=0;k<route.length;k++)route[k]=reflect(route[k])
    }
    const loop=u||v||[]
    paths.push(loop)
    const min=loop.length?Math.min(...loop.map((i,j)=>e.current(i,loop[(j+1)%loop.length]))):0
    if(loop.length&&min<=1e-8)throw Error("Missing directed edge")
    const {sensitive,reference}=read(e)
    rows.push({time:n*.02,a,b,c,forward:+!!(mirror?v:u),reverse:+!!(mirror?u:v),edges:loop.length,min,sensitive,reference})
    if(loop.length)hits++
    if(u&&v)both++
    if(min>rows[peak].min)peak=n
  }
  return {rows,paths,hits,both,peak}
}
return {arcs,witness,rotations,scan}
})()
if(typeof module!=='undefined')module.exports=Triad35
