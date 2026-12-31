// Gate coordinates are (c,u,k), while the engine stores (f,c,u).
const Register36=(()=>{
  'use strict'
  const node=typeof module!=='undefined'
  const sector=node?require('./sectors34'):Sectors34
  const swap=x=>[0,2,1,3][x]
  const perm=(a,b,c)=>16*(a^b^c)+4*a+b
  const words=Array.from({length:64},(_,i)=>[i>>2&3,i&3,(i>>4)^(i>>2&3)^(i&3)])
  function map(i,key){
    const [a,b,c]=words[i]
    switch(key){
      case 'C':return i^63
      case 'Z':return perm(swap(c),swap(b),swap(a))
      case 'E':return perm(swap(a),swap(b),swap(c))
      case 'S':return perm(b,c,a)
      case 'R':return sector.R(i)
      default:throw Error('Unknown register map')
    }
  }
  const mul=(a,b)=>a&&b?1+(a+b-2)%3:0
  const traces=[0,0,1,1]
  const gates=[]
  for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let c=0;c<4;c++){
    if((c||b||a)!==1)continue
    const binary=Math.max(a,b,c)===1
    const block=binary?(a^b^c?4:3):(a^b^c?12:2)
    const dot=words.map(([i,j,k])=>mul(a,swap(i))^mul(b,swap(j))^mul(c,swap(k)))
    const v=dot.map(x=>x===0?3:-1)
    const signs=[1,2,3].map(t=>1-2*traces[mul(t,mul(3,a^b^c))])
    gates.push({q:[a,b,c],block,v,signs})
  }
  const pair=gates.filter(q=>q.block===2)
  function launch(name,g){
    const e=sector.start({mode:'zero',tile:6,count:5,g})
    if(name==='triple')return e
    if(!['signed','symmetric'].includes(name))throw Error('Unknown Pascal launch')
    e.x.fill(0)
    for(let i=0;i<64;i++)e.x[i]=.75*(pair[0].v[i]+(name==='signed'?-1:1)*pair[1].v[i])/Math.sqrt(384)
    e.reference=e.measure()
    e.initial=e.snapshot()
    return e
  }
  // Translate a whole resolved cell, including its six oriented axial sites.
  const masks=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]]
  const translated=masks.map((s,d)=>Array.from({length:134},(_,i)=>i<128?i^(21*d):
    s[(i-128)%3]===1?i:128+(i-128+3)%6))
  function measure(e,index){
    const base=134*index
    const [fixed,plus,minus]=sector.powers(e,sector.cell,base)
    const total=fixed+plus+minus
    let common=0
    for(let j=0;j<134;j++){
      let x=0,y=0
      for(const perm of translated){
        x+=e.x[base+perm[j]]
        y+=e.y[base+perm[j]]
      }
      common+=(x*x+y*y)/16
    }
    return {total,active:total-common,rot:plus+minus,loops:sector.loopCount(e,index)}
  }
  function scan(name='signed',g=1){
    const e=launch(name,g),rows=[]
    let err=0,drift=0
    for(let n=1;n<=400;n++){
      e.step(.02)
      const cells=[1,2,3,4].map(i=>measure(e,i))
      const a=cells[0],b=cells[1]
      for(let i=1;i<=3;i++){
        const r=cells[i]
        err=Math.max(err,Math.abs(r.total-a.total),Math.abs(r.active-a.active),
                     Math.abs(r.rot-8*a.active/9),a.rot)
      }
      const m=e.measure()
      drift=Math.max(drift,Math.abs(e.reference.norm-m.norm),Math.abs(e.reference.energy-m.energy))
      rows.push({time:n*.02,port0:a.total,nontrivial0:a.active,rot0:a.rot,loops0:a.loops,
                 port1:b.total,nontrivial1:b.active,rot1:b.rot,loops1:b.loops})
    }
    return {rows,err,drift}
  }
  return {words,map,gates,scan,launch,translated}
})()
if(typeof module!=='undefined')module.exports=Register36
