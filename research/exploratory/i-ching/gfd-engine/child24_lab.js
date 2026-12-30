const ChildLab24=(()=>{
  'use strict'
  const node=typeof module!=='undefined',d=node?require('./child24_data'):ChildData24,p=node?require('./child24'):Child24
  const {resolved:r,uniform:u,mirror:m,star:s,tree:b,words:w,t}=d
  const power='Fraction of launch power',flow='Current / launch power'
  function panel(label,values,ylabel,setup,finding,limit,recursive=false){
    return {label,x:t,xlabel:'Model time',series:Object.entries(values).map(([name,values])=>({name,values})),ylabel,setup,finding,limit,
      stats:[['Cell','132 states'],['Power',recursive?'6':'0.526818'],['Samples','241']]}
  }
  const both=q=>q.same.map((v,i)=>v+q.reverse[i])
  return {dressing:[
    {label:'Prepare a vortex',run(){
      const e=p.launch(),f=p.launch('uniform')
      const rows=t.map(v=>{
        if(v){e.step(.05);f.step(.05)}
        return [p.read(e).current,p.read(f).current]
      })
      return panel(this.label,{Resolved:rows.map(v=>v[0]),Uniform:rows.map(v=>v[1])},flow,
        'Launch two isolated cells separately with identical power and the same rotation sector. Follow the sum of four square currents.',
        'Unequal children support a constant loop. The uniform archive preparation oscillates.',
        'The preparations differ in energy. Neither launch derives a preferred winding.')
    }},
    panel('Reverse the winding',{Original:r.current,Conjugate:m.current},flow,
      'Conjugate all amplitudes before launch. Keep the Hamiltonian fixed.',
      'The second stationary mode carries the opposite current at equal power and energy.','The equations permit both signs.'),
    panel('Unequal children',{Resolved:r.detail,Uniform:u.detail},power,
      'Subtract the complex mean in every group of four children. Sum the remaining power.',
      'The stationary vortex holds 35.10% in child contrasts. Initially uniform children quickly separate.','The four Origin components are excluded from the contrast.'),
    panel('Can uniform children settle?',{Resolved:r.same,Uniform:u.same},power,
      'Project both runs onto the rotating profile. Squared overlap ignores a common phase.',
      'The uniform launch stays close to 43.5% overlap. Conserved energy rules out convergence to that full state in isolation.','Other solutions can carry the same loop.'),
    panel('Open the interfaces',{'1 cell':r.same,'5 cells':s.same,'17 cells':b.same},power,
      'Launch the resolved vortex in the center. Leave every neighbor empty.',
      'The central match falls and partially returns. The original profile is disturbed by coupling.','Open finite clusters allow reflections.'),
    panel('Power left at the center',{Total:b.root,Matched:b.same,Contrasts:b.detail},power,
      'Connect two layers of neighbors and measure three properties of the central cell.',
      'The matched power can fall faster than total power. The central profile also changes.','The matched and contrast projections overlap.'),
    panel('Launch four signed leaves',{'0001':both(w[1]),'0111':both(w[7]),'0101':both(w[5]),'0000':both(w[0])},power,
      'Use the alternating Pascal shell on four leaves. Sum the central projections onto both orthogonal windings.',
      'An even input can produce paired overlap with zero net current.','This tests one axis and a fixed profile at the reference power.',true),
    panel('Read the two windings',{'0001':w[1].current,'0010':w[2].current,'0101':w[5].current},flow,
      'Read the same square under two reflected inputs and one even input.',
      'Reflection reverses the current. The largest paired overlap need not carry a current.','These internal currents do not measure acceleration.',true)
  ]}
})()
if(typeof module!=='undefined')module.exports=ChildLab24
