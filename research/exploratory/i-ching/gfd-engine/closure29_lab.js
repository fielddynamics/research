const ClosureLab29=(()=>{
  'use strict'
  const node=typeof module!=='undefined',c=node?require('./closure29'):Closure29
  const {Engine,S}=node?require('./engine'):GFD
  const sample=(n,f)=>Array.from({length:n},(_,i)=>f(i))
  const fmt=v=>v.toPrecision(5)
  function panel(label,x,xlabel,curves,ylabel,setup,finding,limit,r){
    const stats=r?[['Power',fmt(r.q)],['Common rate',fmt(r.mu)],['Shape speed',fmt(r.speed)]]:
      [['Chamber','64'],['Origin','3 + 1'],['Samples',String(x.length)]]
    return {label,x,xlabel,series:Object.entries(curves).map(([name,values])=>({name,values})),ylabel,setup,finding,limit,stats}
  }
  function current(snapshot){
    const e=Engine.from(snapshot),r=c.inspect(e)
    const limit='A small value is numerical evidence. A stationary solution can be unstable.'
    const desc='Every coordinate contributes its squared residual divided by total power. The sum equals the squared shape speed.'
    return {...panel('Current lab state',sample(e.length,i=>i),'Coordinate',{Residual:r.local},'Speed² contribution',
      'Read a copy of the active state with all configured contacts and interfaces. No time step is taken.',
      desc,limit,r),snapshot,closure:r}
  }
  const cases=[
    ['Return or stay fixed?',label=>{
      const e=c.mixed(),p=e.snapshot(),r=c.inspect(e),x=sample(97,i=>3*Math.PI*i/96)
      const rows=x.map((_,i)=>{
        if(i)e.step(3*Math.PI/96)
        const drift=Math.max(...e.x.map((v,j)=>Math.abs(v*v+e.y[j]**2-p.x[j]**2)))
        return [c.distance(e,p),drift]
      })
      return panel(label,x,'Model time',{Shape:rows.map(v=>v[0]),Powers:rows.map(v=>v[1])},'Change',
        'Combine signed and base patterns at equal power. Compare the sine of the angle to the initial complex line with the largest absolute power change.',
        'All powers stay fixed while the field reaches an orthogonal state and returns at 3π.',
        'The statistics describe the initial state. Returning once does not establish stationarity.',r)
    }],
    ['Find a common rate',label=>{
      const x=sample(121,i=>.1+i*.005),rows=x.map(a=>c.inspect(c.mixed(a)))
      return panel(label,x,'Signed amplitude',{Speed:rows.map(v=>v.speed),Mismatch:x.map(a=>Math.abs(1-a/(1-a))/2)},'Shape speed',
        'Scan two equal-power sectors at unit contact strength. The predicted speed is half their rate difference in magnitude.',
        'The measured and predicted curves coincide. At amplitude 0.5 both sectors rotate at rate 2.',
        'The scan changes total power. This selection applies to the stated two-sector family.')
    }],
    ['Reverse the circulation',label=>{
      const x=sample(41,i=>i/20-1)
      const states=x.map(v=>new Engine({seed:v<0?'reverseWhirl':'whirl',g:Math.abs(v)}))
      return panel(label,x,'Signed contact strength',{Current:states.map(e=>e.ring(0,1,0)),Speed:states.map(e=>c.inspect(e).speed)},'Model units',
        'The sign labels the winding. Apply a nonnegative strength equal to the horizontal magnitude to the same prepared linear vortex.',
        'At zero contact strength the shape is fixed and the loop carries current. A nonlinear shift can spoil that balance.',
        'The states are prepared independently. No nonlinear vortex is re-solved here.')
    }],
    ['Fit two linked cells',label=>{
      const x=sample(61,i=>.75+i/80)
      return panel(label,x,'Amplitude ratio',{Linked:x.map(a=>c.inspect(c.linked(a)).speed),Cut:x.map(a=>c.inspect(c.linked(a,0)).speed)},'Shape speed',
        'Keep power fixed in a two-site periodic pair. Compare four resolved links with the same links cut.',
        'The equal-amplitude isolated solution moves when connected. The linked branch closes at ratio 9/8.',
        'This is a periodic pair. The linked solution has a growing perturbation.')
    }],
    ['Separate three failures',label=>{
      const x=sample(61,i=>i/60),r=x.map(v=>c.inspect(c.signed(1,.25,.25*v)))
      return panel(label,x,'Chamber B / A',{Empty:r.map(a=>a.empty),Phase:r.map(a=>a.phase),Flow:r.map(a=>a.balance)},'Speed² contribution',
        'Launch real signed patterns at different amplitudes. Split the residual into power change, frequency mismatch and force on empty coordinates.',
        'All bond currents start at zero. When B is empty the force entering B still changes the shape.',
        'A term changes category when its coordinate reaches zero. Their sum stays continuous.')
    }],
    ['Read the residual tree',label=>{
      const e=new Engine({seed:'tile',g:.5}),x=sample(51,i=>i/50)
      const rows=x.map((_,i)=>{if(i)e.step(.02);return c.inspect(e)})
      return panel(label,x,'Model time',{Full:rows.map(r=>r.defect),Details:rows.map(r=>r.grades[1]+r.grades[2]+r.grades[3]),Rest:rows.map(r=>r.grades[0]+r.grades[4])},'Shape speed²',
        'Apply an orthogonal four-child read to the full residual inside each chamber. Rest contains the two common components and the Origin.',
        'The three detail levels and the remaining components account for all the squared error.',
        'The tree reads the residual of the native force. It does not insert a transformation into the evolution.')
    }],
    ['Count closed orientations',label=>{
      const x=sample(16,i=>i)
      return panel(label,x,'Wall sign mask',{Imbalance:x.map(mask=>Math.hypot(...[0,1,2].map(j=>S.reduce((s,v,i)=>s+v[j]*(mask>>i&1?-1:1),0))))},'Normal sum length',
        'Choose a sign for each of the four centered wall normals. Keep all supports at the same positive distance.',
        'Only masks 0 and 15 enclose a bounded tetrahedron. Their normals cancel.',
        'These signs specify the regular dual geometry. They supply no dynamical clock.')
    }],
    ['Test a circulating solution',label=>{
      const e=new Engine({seed:'whirl'}),p=e.snapshot(),r=c.inspect(e),x=sample(65,i=>i/8)
      const rows=x.map((_,i)=>{if(i)e.step(.125);return [e.ring(0,1,0),c.distance(e,p)]})
      return panel(label,x,'Model time',{Current:rows.map(a=>a[0]),Distance:rows.map(a=>a[1])},'Model units',
        'Evolve a linear rotating mode. Compare the twelve-edge TIME current with the angle sine to the starting ray.',
        'A stationary field shape supports persistent circulation.',
        'Statistics use the initial state. The current is a graph observable.',r)
    }]
  ]
  return {field29:cases.map(([label,run])=>({label,run:()=>run(label)})),current}
})()
if(typeof module!=='undefined')module.exports=ClosureLab29
