const Surface30=(()=>{
const {dot}=typeof module==='undefined'?GFD:require('./engine')
const minus = (p,q) => p.map((x,i)=>x-q[i])
const cross = ([a,b,c],[x,y,z]) => [b*z-c*y,c*x-a*z,a*y-b*x]
function loops(e){
  // One dual polygon per vertex of each triangulated closed surface.
  const rings=[]
  for(let s=0;s<2;s++){
    const stars=new Map()
    for(let i=64*s;i<64*(s+1);i++)for(const p of e.local.nodes[i].tri){
      if(!stars.has(p.join()))stars.set(p.join(),{p,tiles:[]})
      stars.get(p.join()).tiles.push(i)
    }
    for(const {p,tiles} of stars.values()){
      const ids=[tiles[0]]
      const v=i=>minus(e.local.nodes[i].pos,p)
      while(ids.length<=tiles.length){
        const i=ids.at(-1)
        const next=tiles.filter(j=>e.weight(i,j)<0 && dot(p,cross(v(i),v(j)))>0)
        if(next.length!==1)throw Error("Invalid polygon")
        if(next[0]===ids[0])break
        ids.push(next[0])
      }
      if(ids.length!==tiles.length)throw Error("Invalid polygon")
      if(new Set(ids).size!==ids.length)throw Error("Invalid polygon")
      rings.push({side:'AB'[s],p,ids})
    }
  }
  if(rings.length!==68)throw Error("Invalid polygon")
  return rings
}

function measure(e,{ids}){
  const {x,y}=e
  const j=ids.map((i,k)=>e.current(i,ids[(k+1)%ids.length]))
  const phases=ids.map((i,k)=>{
    const l=ids[(k+1)%ids.length]
    return Math.atan2(x[i]*y[l]-y[i]*x[l],x[i]*x[l]+y[i]*y[l])
  })
  const minPower=Math.min(...ids.map(i=>x[i]**2+y[i]**2))
  const cut=Math.PI-Math.max(...phases.map(Math.abs))
  const sum=v=>v.reduce((a,b)=>a+b,0)
  const winding=minPower>1e-9 && cut>1e-7 ? Math.round(sum(phases)/(2*Math.PI)) : null
  const through=Math.max(0,Math.min(...j),-Math.max(...j))
  return {circulation:sum(j),winding,through,minPower,cut,j}
}
return {loops,measure}
})()
if(typeof module!=='undefined')module.exports=Surface30
