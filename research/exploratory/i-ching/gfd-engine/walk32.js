// A schedule selects an address or samples an edge. It never enters the Hamiltonian.
const Walk32=(()=>{
  'use strict'
  const node=typeof module!=='undefined',c=node?require('./core31'):Core31
  const o=node?require('./observe31'):Observe31
  const labels=[4,2,1,3,5,6]
  const weights=o.bonds.map(([i,j])=>(i-j+6)%3===1?1:-1)
  function record(a,b){
    const w=[2,1,0].map(k=>2*(a>>k&1)+(b>>k&1))
    const [c,u,k]=w,f=c^u^k
    const i=labels.indexOf(a),j=labels.indexOf(b)
    const bond=o.bonds.findIndex(([l,r])=>l===Math.min(i,j)&&r===Math.max(i,j))
    return {a,b,word:w.join(''),tile:16*f+4*c+u,bond,sign:bond<0?0:weights[bond]*(i<j?1:-1)}
  }
  const atlas=Array.from({length:64},(_,i)=>record(i>>3,i&7))
  function rank(seen){
    const root=[0,1,2,3,4,5]
    let missing=0
    for(const [k,[i,j]] of o.bonds.entries())if(!seen.has(k)){
      const a=root[i],b=root[j]
      if(a===b)missing++
      else for(let l=0;l<6;l++)if(root[l]===b)root[l]=a
    }
    return 7-missing
  }
  function walk(ds){
    const seen=new Set(),bonds=new Set(),vertices=new Set([3])
    let directions=0,a=3
    return Array.from(ds,(digit,i)=>{
      const d=Number(digit),b=(a+d)%8,id=8*a+b,r=atlas[id],fresh=!seen.has(id)
      if(r.sign){bonds.add(r.bond);directions+=Number(fresh)}
      seen.add(id);vertices.add(b);a=b
      return {...r,id,d,fresh,step:i+1,vertices:vertices.size,rank:rank(bonds),bonds:bonds.size,directions,addresses:seen.size}
    })
  }
  // Traverse every octahedral bond once, reverse that circuit, then finish the other 40 records.
  function circuit(shell){
    const edges=atlas.filter(r=>shell?r.sign&&r.a<r.b:!r.sign)
    const stack=[3],rev=[]
    while(stack.length){
      const v=stack.at(-1),j=edges.findIndex(r=>r.a===v||shell&&r.b===v)
      if(j<0)rev.push(stack.pop())
      else{const [r]=edges.splice(j,1);stack.push(v===r.a?r.b:r.a)}
    }
    if(edges.length)throw Error('Disconnected')
    return rev.reverse()
  }
  function shortest(){
    const f=circuit(true),v=[...f,...f.slice(0,-1).reverse(),...circuit(false).slice(1)]
    return v.slice(1).map((b,i)=>(b-v[i]+8)%8).join('')
  }
  function currents(e){
    return o.bonds.map(([i,j])=>e.current(128+i,128+j))
  }
  function signed(J){return weights.reduce((s,k,i)=>s+k*J[i],0)}
  function experiment(tile,model='corner',g=1,t=.5){
    const e=c.launch(tile,1,g,model)
    e.step(t)
    const j=currents(e)
    return {current:signed(j),cycle:Math.hypot(...o.split(j).cycle)}
  }
  function sample(ds,dt=.01){
    const e=c.launch(6,1,1,'corner'),frozen=c.launch(6,1,1,'corner')
    frozen.step(.5)
    const reference=currents(frozen),held=Array(12).fill(0),live=held.slice()
    return walk(ds).map(r=>{
      e.step(dt)
      const j=currents(e)
      if(r.bond>=0){held[r.bond]=reference[r.bond];live[r.bond]=j[r.bond]}
      return {...r,time:e.time,frozen:signed(reference),frozenRead:signed(held),
        current:signed(j),latestRead:signed(live)}
    })
  }
  return {atlas,walk,weights,rank,shortest,currents,signed,experiment,sample}
})()
if(typeof module!=='undefined')module.exports=Walk32
