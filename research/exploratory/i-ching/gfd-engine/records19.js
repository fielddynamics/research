/* Native packet preparation, single and distributed bounded-error reads. */
const Records19=(()=>{
  'use strict'
  const node=typeof module!=='undefined'
  const {Engine}=node?require('./engine'):GFD
  const d=node?require('./records19_data'):RecordData19
  function seed(word){
    if(!Number.isInteger(word)||word<0||word>7)throw Error('Invalid three-bit word')
    const e=new Engine({count:17,g:1,seed:'transfer'})
    for(let j=0;j<64;j++)if((word>>e.local.nodes[j].c)&1)e.x[64+j]*=-1
    const m=e.measure()
    if(Math.abs(m.norm-6)>1e-10||Math.abs(m.energy-e.reference.energy)>1e-10)throw Error('Unmatched preparation')
    e.initial=e.snapshot()
    return e
  }
  const labels={children:'Source children',parents:'Source parents',faces:'Source faces',centers:'Central reads',nearChild:'Port 0 children',near:'Port 0 parents',second:'Port 1 parents',joint:'Both parent ports',far:'Two hops · parents',farChild:'Two hops · children'}
  function read(e,k){
    const site=({near:1,nearChild:1,second:2,far:5,farChild:5})[k]||0
    const m=k==='children'||k.endsWith('Child')?1:k==='faces'?16:4
    const out=[]
    for(let i=0;i<128;i+=m){
      if(k==='centers'&&e.local.nodes[i].f!==e.local.nodes[i].c)continue
      let x=0,y=0
      for(let j=132*site+i;j<132*site+i+m;j++){x+=e.x[j];y+=e.y[j]}
      out.push(x/Math.sqrt(6*m),y/Math.sqrt(6*m))
    }
    return out
  }
  function distance(a,b){
    let x=0,y=0
    for(let j=0;j<a.length;j+=2){
      x+=a[j]*b[j]+a[j+1]*b[j+1]
      y+=a[j+1]*b[j]-a[j]*b[j+1]
    }
    const r=Math.hypot(x,y)
    x=r?x/r:1;y=r?y/r:0
    let total=0
    for(let j=0;j<a.length;j+=2)
      total+=(a[j]-x*b[j]+y*b[j+1])**2+(a[j+1]-x*b[j+1]-y*b[j])**2
    return Math.sqrt(total)
  }
  function samples(word,count=12){
    const e=seed(word),out=[]
    for(let i=0;i<=count;i++){
      if(i)e.step(.025)
      const q={}
      for(const k of Object.keys(d.distances))q[k]=read(e,k)
      out.push(q)
    }
    return out
  }
  function live(){
    const a=samples(0),b=samples(1)
    return ['parents','faces','near','second'].map(k=>a.map((q,i)=>distance(q[k],b[i][k])))
  }
  function curve(k,bits=3,mask=0,triple=false){
    const code=Array.from({length:1<<bits},(_,i)=>i^mask)
    const ix=d.pairs.map(([a,b],j)=>code.includes(a)&&code.includes(b)?j:-1).filter(i=>i>=0)
    function value(i,j){
      return k==='joint'?Math.max(d.distances.near[i][j],d.distances.second[i][j]):d.distances[k][i][j]
    }
    return d.t.map((_,i)=>triple&&i<12?null:Math.min(...ix.map(j=>triple?Math.max(value(i,j),value(i-6,j),value(i-12,j)):value(i,j))))
  }
  function first(y,eps=.01){
    const i=y.findIndex(q=>q!==null&&q>2*eps)
    return i<0?null:d.t[i]
  }
  return {seed,read,distance,samples,live,curve,first,labels}
})()
if(typeof module!=='undefined')module.exports=Records19
