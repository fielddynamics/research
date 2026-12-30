/* Degenerate circulation and an independent Pascal/I Ching construction of χ. */
const Circulation=(()=>{
  'use strict'
  const {Engine,dot,basis5,hiddenPair:pair}=typeof module==='undefined'?GFD:require('./engine')
  const {norm,project}=typeof module==='undefined'?Memory:require('./memory')
  function launch(e,p,phase=1){
    e.x.fill(0);e.y.fill(0)
    const scale=Math.sqrt(dot(p.x,p.x)+phase**2*dot(p.y,p.y))
    e.x.set(p.x.map(v=>v/scale));e.y.set(p.y.map(v=>phase*v/scale))
    e.reference=e.measure()
    return e
  }
  function circulationRun(linked){
    const p=pair(),x=[],dt=.1
    const config=linked?[{count:2},{count:2,interface:'uniform'},{}]:[{},{},{}]
    const trials=config.map((cfg,i)=>launch(new Engine(cfg),p,linked?1:[1,-1,0][i]))
    const names=linked?['Resolved pair','Uniform pair','Isolated']:['+ quarter turn','− quarter turn','Real column']
    const series=names.map(name=>({name,values:[]}))
    let drift=0,visible=0,received=0
    for(let k=0;k<=120;k++){
      x.push(k*dt)
      trials.forEach((e,i)=>{
        if(k)e.step(dt)
        const j=e.ring(0,1,0)
        series[i].values.push(j)
        if(!linked||i!==0)drift=Math.max(drift,Math.abs(j-(linked ? .1 : [.1,-.1,0][i])))
        if(i===0){
          visible=Math.max(visible,norm(project(e)))
          if(linked)received=Math.max(received,e.measure().cells[1])
        }
      })
    }
    if(!(drift<1e-10&&(linked?received>1e-6:visible<1e-20)))throw Error('Circulation check failed')
    return {x,xlabel:'Model time',ylabel:'TetB TIME loop current · cell 0',series,
      stats:linked?[['Peak received',(100*received).toFixed(3)+'%'],['Peak parent power',(100*visible).toFixed(3)+'%'],['Control error',drift.toExponential(2)]]:
        [['Constant current','± 1/10'],['Parent power',visible.toExponential(1)],['Current error',drift.toExponential(2)]],
      setup:'Project B012 and B003 onto the isolated energy-5 eigenspace. Combine in quadrature and normalize. Unit hopping, g = ω = 0. '+(linked?'Attach an empty neighbor on port 0.':'Reverse the phase or keep only the first real column.'),
      finding:linked?'The resolved port transmits a pattern that uniform averaging blocks. Coupling to the second cell changes the original current.':'A stationary density carries persistent current even though all parent amplitudes vanish. Conjugation reverses the sign. A real mode gives zero.',
      limit:'The phase orientation is prepared. This is an oriented sum of twelve internal edge currents. It is neither a net outward flux nor evidence of spontaneous handedness.'}
  }
  function pascal(){
    const triangle=[[1]]
    for(let i=1;i<=7;i++){
      const row=triangle[i-1]
      triangle.push(Array.from({length:i+1},(_,j)=>(row[j-1]||0)+(row[j]||0)))
    }
    const rows=[]
    for(let a=0;a<8;a++)for(let b=0;b<8;b++){
      const word=[2,1,0].map(i=>2*(a>>i&1)+(b>>i&1))
      const [c,u,k]=word,f=c^u^k
      const hits=[a,7-a].reduce((s,i)=>s+[b,7-b].reduce((r,j)=>r+(triangle[i][j]&1),0),0)
      const exponents=[0,0,0,0]
      word.forEach((d,j)=>exponents[d]+=4>>j)
      let left=7,weight=1
      for(const e of exponents){weight*=triangle[left][e];left-=e}
      let sign=hits===1?1:0
      const order=[...word,f]
      for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)if(order[i]>order[j])sign*=-1
      const bits=(a*8+b).toString(2).padStart(6,'0')
      rows.push({bits,word:word.join(''),tile:16*f+4*c+u,hits,weight,sign})
    }
    return rows
  }
  function atlas(){
    const rows=pascal(),x=[0,1,2,3,4,5,6]
    const series=['All addresses','One odd hit','Two hits','Three hits'].map((name,i)=>({name,
      values:x.map(k=>rows.filter(r=>(!i||r.hits===i)&&r.bits.split('1').length-1===k).length)}))
    const e=new Engine({seed:'opposite'})
    if(rows.some(r=>r.sign!==2*e.x[r.tile]||(r.weight===105)!==(r.hits===1)))throw Error('Atlas mismatch')
    return {x,xlabel:'Solid lines',ylabel:'Number of addresses',series,
      stats:[['Trigram pairs','8 × 8'],['Max coefficient','105'],['Signed addresses','24']],
      setup:'Read each six-line pattern bottom first. Pair lower and upper bits to make three base-four digits. Count odd entries at the four reflected locations of the Chinese Pascal triangle through row 7.',
      finding:'All addresses reproduce row 6. The 24 with one odd hit also maximize the multinomial coefficient. Alternating their signs gives a state with zero parent amplitudes.',
      limit:'The triangle identifies support. Permutation parity supplies the signs. The row counts alone determine no field Hamiltonian or clock.',atlas:rows}
  }
  return {basis5,pair,launch,pascal,circulation:[
    {label:'Hidden stationary current',run:()=>circulationRun(false)},
    {label:'Opening the second cube',run:()=>circulationRun(true)}],
    register:[{label:'Six lines and the Yang Hui triangle',run:atlas}]}
})()
if(typeof module!=='undefined')module.exports=Circulation
