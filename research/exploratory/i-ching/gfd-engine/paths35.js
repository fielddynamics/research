// At graph distance three, a pair of neighbors has two four-hop routes avoiding the center.
const Paths35=(()=>{
  'use strict'
  function paths(e){
    if(e.cells.sites.length<41)return []
    const {sites,bonds}=e.cells
    const axis=sites.slice(1,5)
    const ring=[1,3,2]
    const find=p=>sites.findIndex(q=>p.every((v,i)=>q[i]===v))
    const index=new Map()
    bonds.forEach(([a,b],i)=>{index.set(a+','+b,i+1);index.set(b+','+a,-i-1)})
    return [3,5,6,7].map(bits=>{
      const cells=[]
      ring.forEach((a,j)=>{
        const b=ring[(j+1)%3],k=bits&(1<<j)?6-a-b:0
        const u=axis[a].map((v,i)=>v-axis[k][i]),v=axis[b].map((v,i)=>v-axis[k][i])
        cells.push(a+1,find(u),find(u.map((x,i)=>x+axis[b][i])),find(v))
      })
      const edges=cells.map((x,i)=>index.get(x+','+cells[(i+1)%cells.length]))
      if(new Set(cells).size!==12||!edges.every(Boolean))throw Error('Invalid circuit')
      return {bits,cells,edges}
    })
  }
  function read(path,flux){
    const j=path.edges.map(k=>Math.sign(k)*flux[Math.abs(k)-1])
    const a=Math.min(...j),b=Math.max(...j)
    return {mean:j.reduce((s,v)=>s+v,0)/j.length,through:a>0?a:b<0?b:0}
  }
  // Mutual reachability gives a closed directed walk, possibly repeating a site.
  function connected(e,flux,threshold=1e-10){
    const adj=e.cells.sites.map(()=>[])
    e.cells.bonds.forEach(([a,b],i)=>{
      if(flux[i]>threshold)adj[a].push(b)
      if(flux[i]<-threshold)adj[b].push(a)
    })
    for(const [a,b] of [[2,4],[4,3],[3,2]]){
      const seen=new Set([a])
      for(const i of seen){
        for(const j of adj[i])seen.add(j)
        if(seen.has(b))break
      }
      if(!seen.has(b))return false
    }
    return true
  }
  return {paths,read,connected}
})()
if(typeof module!=='undefined')module.exports=Paths35
