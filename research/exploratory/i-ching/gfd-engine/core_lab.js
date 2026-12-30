/* Joint register, octahedral paths and measured chamber signals. */
const CoreLab=(()=>{
  'use strict'
  const {Engine,S}=typeof module==='undefined'?GFD:require('./engine')
  const {pascal}=typeof module==='undefined'?Circulation:require('./circulation')
  function routes(){
    const rows=pascal(),paths=[]
    const vertices=Array.from({length:8},()=>[0,0,0])
    ;[4,2,1].forEach((a,i)=>{
      vertices[a]=S[0].map((x,j)=>(x+S[i+1][j])/2)
      vertices[7-a]=vertices[a].map(x=>-x)
    })
    // Complementing either trigram preserves permutation parity.
    for(let i=0;i<64;i++){
      const [u,v]=[i>>3,i&7].map(a=>vertices[a].map(Math.abs))
      const cross=u.reduce((s,x,j)=>s+x*(v[(j+1)%3]-v[(j+2)%3]),0)
      if(rows[i].sign!==-cross)throw Error('Core incidence failed')
    }
    for(let mask=0;mask<64;mask++){
      const path=[1,2,3,4,5,6].filter(x=>mask>>(x-1)&1)
      if(path.length!==4||path.filter(x=>[1,2,4].includes(x)).length!==2)continue
      const edges=path.slice(1).map((b,i)=>rows[8*path[i]+b])
      if(!edges[0].sign||!edges.every(r=>r.sign===edges[0].sign))continue
      const taps=Array(8).fill(0)
      edges.forEach((r,i)=>{taps[path[i]-1]+=4>>i;taps[path[i+1]-1]-=4>>i})
      // Evaluate p(-1+i) in integer pairs.
      let x=0,y=0
      for(let i=7;i>=0;i--)[x,y]=[taps[i]-x-y,x-y]
      paths.push({path,edges,taps,far:[x,y]})
    }
    return paths
  }
  function selected(){
    const hits=routes().filter(r=>r.far.every(x=>!x))
    if(hits.length!==1)throw Error('Indeterminate path')
    return hits[0]
  }
  function contrast(e){
    let d=0
    for(let i=0;i<128;i++)d+=(i<64?1:-1)*(e.x[i]**2+e.y[i]**2)
    return d
  }
  function sample(e,d0){
    return Math.SQRT2*(2*(e.ring(0,0,0)-e.ring(0,1,0))+contrast(e)-d0)/d0
  }
  function detector(){
    const replay={mode:'fine',count:1,seed:'bbp'},taps=selected().taps
    const trials=[new Engine(replay),new Engine({...replay,g:1}),new Engine({...replay,count:2})]
    const d0=trials.map(contrast),x=[],series=['One cell','Contact g=1','Linked cell','Path target'].map(name=>({name,values:[]}))
    let error=0,shift=0
    for(let n=0;n<=16;n++){
      x.push(n)
      const target=taps[n%8]*2**((n%8)/2)
      series[3].values.push(target)
      trials.forEach((e,i)=>{
        if(n)e.step(Math.PI/4)
        const t=sample(e,d0[i])
        series[i].values.push(t)
        if(!i)error=Math.max(error,Math.abs(t-target))
        else shift=Math.max(shift,Math.abs(t-target))
      })
    }
    if(!(error<1e-8&&shift>.1))throw Error('Detector check failed')
    return {replay,x,xlabel:'Sample n · Δt = π/4',ylabel:'Unattenuated signal',series,
      stats:[['Path',selected().path.join(' → ')],['Max error',error.toExponential(1)],['Peak change',shift.toFixed(3)]],
      setup:'Prepare the three modes in cell 0. Read twice the TIME loop difference plus the change in chamber imbalance. Multiply by √2 divided by initial imbalance. Compare with the path weights scaled by √2 to the slot power, starting at power zero.',
      finding:'The isolated linear trace repeats every eight samples and overlaps the path target. Contact feedback and a resolved neighbor change the trace.',
      limit:'The launch, detector, π/4 sample interval and conversion to the BBP series are specified. The cell does not lose 15/16 of its power each turn.'}
  }
  function polarity(){
    const x=[0,1,2,3],h=1e-5
    const series=routes().map(({path,edges})=>{
      const e=new Engine()
      e.x.fill(0);e.y.fill(0)
      for(const r of edges)e.x[r.tile]=e.x[64+r.tile]=1/Math.sqrt(6)
      e.reference=e.measure()
      e.step(h)
      return {name:path.join(' → '),values:x.map(f=>e.ring(0,0,f)/h)}
    })
    return {x,xlabel:'Face · TIME = 0',ylabel:'Initial loop slope · chamber A',series,
      stats:[['Signed edges','24'],['Balanced paths','2'],['TIME slopes','−1 / +1']],
      setup:'From trigrams 1 to 6 choose four in increasing order, two from each tetrahedron. Require the same nonzero Pascal sign on each step. Place equal real amplitudes on the three records in both chambers. Measure J(0.00001) / 0.00001.',
      finding:'Two paths survive. Their TIME currents start in opposite directions even with equal excitation. Both paths leave face 1 initially quiet.',
      limit:'These are separate preparations. Reversing the orientation of the loop reverses both signs. The test gives no probability of selecting a path.'}
  }
  function seriesRead(){
    const x=Array.from({length:12},(_,i)=>i+1)
    const series=routes().map(({path,taps})=>{
      let sum=0
      return {name:path.join(' → '),values:x.map(k=>sum+=taps.reduce((q,b,j)=>q+b/(8*(k-1)+j+1),0)*16**(1-k))}
    })
    return {x,xlabel:'Completed blocks',ylabel:'Series partial sum',series,
      stats:[['Selected',selected().path.join('')],...series.map(s=>[s.name,s.values.at(-1).toFixed(9)])],
      setup:'Assign 4, 2, 1 units to the three directed steps. Accumulate outgoing minus incoming flow in each slot j. Sum each weight divided by 8k+j and scaled by 16⁻ᵏ from k = 0.',
      finding:'Only 1456 cancels at −1+i. Its series integrates to π. Moving the middle two slots changes the sum even though the net flow remains zero.',
      limit:'The binary order, assignment of flows and period-eight series rule are choices. The unmarked octahedron admits both paths.'}
  }
  return {routes,selected,contrast,sample,octa:[
    {label:'Three modes and eight samples',run:detector},
    {label:'Mirrored I Ching paths',run:polarity},
    {label:'From path flow to π',run:seriesRead}]}
})()
if(typeof module!=='undefined')module.exports=CoreLab
