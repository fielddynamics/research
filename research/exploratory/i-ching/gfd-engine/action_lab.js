const ActionLab=(()=>{
  'use strict'
  const a=typeof module==='undefined'?Action:require('./action')
  const range=(n,f)=>Array.from({length:n},(_,j)=>f(j))
  const series=(name,data,key)=>({name,values:data.map(r=>r[key])})
  function exchange(){
    const mode=a.recover(),r=a.trip(0,128,mode),data=r.trace
    return {x:data.map(m=>m.t),xlabel:'Model time',ylabel:'Power fraction or action rate',
      replay:{seed:'transfer',mode:'fine',count:1},
      series:[series('Chamber A',data,'a'),series('Chamber B',data,'b'),series('Action rate',data,'L')],
      stats:[['Length',r.length.toFixed(9)],['Action',r.action.toFixed(6)],['Pascal match',mode.agreement+' / 24']],
      setup:'Solve the linear shortest exchange conditions on 64 launch amplitudes. The successive ranks are '+mode.ranks.join(', ')+'. Propagate the remaining direction and locate both current reversals. Integrate speed after removing global phase.',
      finding:'The unique shortest launch matches the signed Pascal pattern. The length is π. Every linear solution has zero on-shell action.',
      limit:'One isolated linear cell. Complete exchange and return to the starting ray are required. Replay uses the equivalent signed preparation up to global phase.'}
  }
  function energy(){
    const regs=[0,1,2].map(g=>a.relax(g))
    return {x:range(regs[0].trace.length,i=>3*i),xlabel:'Descent step',ylabel:'Energy',
      series:regs.map(({trace},j)=>series('g = '+j,trace,'energy')),
      stats:regs.map(({last},i)=>['Minimum · g = '+i,last.energy.toFixed(6)]),
      setup:'Normalize all 128 tile amplitudes and the scalar origin uniformly at total power 6. Subtract 1/16 of the energy gradient in complex coordinates and renormalize at every step.',
      finding:'The energy minimum has equal chambers and no signed component. A global phase evolves while all chamber powers remain constant.',
      limit:'This is a numerical minimization separate from physical time evolution. An independent spectral and convexity proof covers the isolated cell for contact strength 0 through 2 at this power.'}
  }
  function efficiency(){
    const sample=a.family(),data=range(99,i=>sample((i+1)/100)),m=data.reduce((q,r)=>q.perSquared<r.perSquared?q:r)
    return {x:data.map(q=>q.p),xlabel:'Odd mode power fraction',ylabel:'Path length or normalized cost',
      series:[series('Length',data,'length'),series('Per swing',data,'perSwing'),series('Per swing²',data,'perSquared')],
      stats:[['Best per swing²',m.perSquared.toFixed(8)],['Odd fraction',m.p.toFixed(2)],['Power swing',m.swing.toFixed(4)]],
      setup:'Mix even and odd eigenmodes of the recovered signed pattern. Measure the swing D in chamber A power fraction over a cycle. Compare path length L, L/D and L/D².',
      finding:'Length alone approaches zero near a stationary ray. L/D ties throughout this family. L/D² selects complete exchange.',
      limit:'The denominators encode a choice of efficiency. Zero swing is excluded. The global proof applies to periodic rays in one linear cell.'}
  }
  function bend(){
    const mode=a.recover(),data=range(9,i=>a.trip(i/4,128,mode))
    return {x:data.map(r=>r.g),xlabel:'Contact strength g',ylabel:'Length or action',
      series:[series('Ray length',data,'length'),series('Action',data,'action')],
      stats:[['Length · g = 0',data[0].length.toFixed(8)],['Length · g = 1',data[4].length.toFixed(8)],['Action · g = 1',data[4].action.toFixed(6)]],
      setup:'Keep the launch and power fixed, vary contact strength and remeasure the turning times. Integrate ray speed and the canonical action independently.',
      finding:'The orbit still transfers. The path bends away from the shortest arc and the two integrals separate.',
      limit:'These are trajectories of the same profile. They do not establish the nonlinear optimum.'}
  }
  return {action:[{label:'Shortest exchange',run:exchange},{label:'Energy minimum',run:energy},
    {label:'Cost per swing',run:efficiency},{label:'Nonlinear contact',run:bend}]}
})()
if(typeof module!=='undefined')module.exports=ActionLab
