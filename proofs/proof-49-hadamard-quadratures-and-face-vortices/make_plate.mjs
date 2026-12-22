/** Proof 49. Print rendering of the Eight-Vortices.html still, Stage VII.
 * node make_plate.mjs > circulation.svg
 * The display uses the simulator's camera, local bases, arrow arcs, seed,
 * separation and radial profile. Rings encode direction only.
 */
import assert from 'node:assert/strict'
const dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0)
const mul=(a,t)=>a.map(x=>x*t)
const add=(a,b)=>a.map((x,i)=>x+b[i])
const unit=a=>mul(a,1/Math.hypot(...a))
const cross=([a,b,c],[x,y,z])=>[b*z-c*y,c*x-a*z,a*y-b*x]
const parity=([a,b,c])=>a*b*c
const flip=(s,i)=>s.map((x,j)=>j===i?-x:x)
const A=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]]
const tips=A.concat(A.map(s=>mul(s,-1)))
const index=s=>tips.findIndex(t=>dot(t,s)===3)
const Y=s=>1+index(s), X=(s,i)=>9+3*index(s)+i
const H=Array.from({length:33},()=>Array(33).fill(0))
const psi=[[0,0]]
let bonds=0
function link(i,j,t=1){
  assert(i!==j && H[i][j]===0)
  H[i][j]=H[j][i]=-t
  bonds++
}
for(const s of tips){
  const p=parity(s), y=Y(s)
  psi[y]=mul(s.slice(0,2),-4*p/15)
  H[y][y]=-9.9
  link(0,y)
  for(let i=0;i<3;i++){
    const q=flip(s,i),x=X(s,i)
    psi[x]=mul(add(mul(s,1/3),mul(q,-1)),p).slice(0,2)
    link(x,X(s,(i+1)%3))
    link(x,y,2)
    link(x,Y(q))
    if(s[i]>0){link(x,X(q,i),.5);link(y,Y(q))}
  }
}
assert.equal(bonds,104)
const norm=psi.reduce((a,z)=>a+dot(z,z),0)
for(let i=0;i<H.length;i++)for(let k=0;k<2;k++)
  assert(Math.abs(dot(H[i],psi.map(z=>z[k]))-1.1*psi[i][k])<1e-12)
function read(ids){
  const J=ids.map((j,i)=>{
    const k=ids[(i+1)%ids.length]
    return 2*H[k][j]*(psi[k][0]*psi[j][1]-psi[k][1]*psi[j][0])/norm
  })
  assert(J.every(x=>x*J[0]>0 && Math.abs(x-J[0])<1e-12))
  return J[0]
}
const W=373,Ht=412,mid=[W/2,Ht/2],tau=2*Math.PI
const view=unit([3,-8,2.3]),right=unit(cross([0,0,1],view)),up=cross(view,right)
const separation=.63,distance=5/9+.88*separation,radius=.42+.24*separation
const scale=W/(2*(1.74*distance+.35))
const proj=p=>[dot(p,right)*scale,-dot(p,up)*scale]
const project=p=>add(mid,proj(p))
const loops=tips.map((s,k)=>{
  const start=[0,0,1,2][k%4]
  const e1=unit(s.map((v,i)=>v*(i===start?-2:1)))
  const ids=parity(s)>0?[0,1,2]:[0,2,1]
  const J=read(ids.map(i=>X(s,i)))
  assert.equal(Math.sign(J),s[2])
  return {p:mul(s,distance),e1,e2:cross(unit(s),e1),J,r:radius,tone:k>>2,label:(k<4?'A':'B')+(k%4+1)}
})
for(const z of [1,-1]){
  const e1=unit([-1,z,0])
  const J=read([[1,1],[-1,1],[-1,-1],[1,-1]].map(([a,b])=>Y([a,b,z])))
  assert(J<0)
  loops.push({p:[0,0,z/3],e1,e2:cross([0,0,1],e1),J,r:.659,tone:2})
}
const inks=[['#ffb50b','#de8000','#964100'],['#ff447f','#d61a59','#991543'],['#0ecbe4','#048faa','#03617f']]
const fixed=x=>+x.toFixed(4), pt=a=>a.map(fixed).join(' ')
const out=[],emit=x=>out.push(x)
const line=(a,b,col,w,opacity)=>emit('<path d="M'+pt(a)+' L'+pt(b)+'" stroke="'+col+'" stroke-width="'+w+'" opacity="'+opacity+'"/>')
emit('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1119" height="1236" viewBox="0 0 373 412">')
emit('<title>Triforce flywheel · Eight-Vortices</title><desc>Stationary Stage VII state. Eight displaced tip glyphs and two cyan circulation symbols. The blue lines outline the octahedron.</desc>')
emit('<rect width="373" height="412" fill="white"/><defs>')
let seed=1234
const rand=()=> (seed=Math.imul(1664525,seed)+1013904223>>>0)/4294967296
const polar=(r,a)=>[r*Math.cos(a),r*Math.sin(a)]
function arc(r,a,b){
  return 'M'+pt(polar(r,a))+'A'+r+' '+r+' 0 0 1 '+pt(polar(r,b))
}
function texture(tone){
  const [light,color,dark]=inks[tone]
  emit('<radialGradient id="g'+tone+'">')
  for(const [at,alpha] of [[0,0],[.125,0],[.158,.24],[.23,.50],[.41,.25],[.72,.115],[1,0]])
    emit('<stop offset="'+at+'" stop-color="'+light+'" stop-opacity="'+alpha+'"/>')
  emit('</radialGradient><g id="t'+tone+'"><circle r="1" fill="url(#g'+tone+')"/>')
  const bins=new Map()
  for(let i=0;i<7600;i++){
    const r=.159+rand()**1.36*.8
    let a=tau*(i%3)/3+4.8*r+(.20+.64*rand())*(rand()+rand()-1)
    if(i%4===0)a=tau*rand()
    const w=.003+rand()*.007, alpha=(.29+.71*rand())*(1-r)**.68, length=.007+rand()**4*.16
    const key=[i%19===0?'white':i%5===0?dark:i%3===0?light:color,
      .004+.002*Math.round(w*500),Math.ceil(alpha*8)/8].join(' ')
    if(!bins.has(key)) bins.set(key,[])
    const d=bins.get(key)
    d.push(arc(fixed(r),a,a+length))
  }
  for(const [key,parts] of bins){
    const [c,w,alpha]=key.split(' ')
    emit('<path d="'+parts.join('')+'" stroke="'+c+'" fill="none" stroke-linecap="round" stroke-width="'+w+'" stroke-opacity="'+alpha+'"/>')
  }
  emit('<path d="'+arc(.78,-.42,-.08)+'" stroke="'+dark+'" stroke-width=".015" fill="none"/><circle cx=".78" r=".035" fill="'+dark+'"/></g>')
}
inks.forEach((_,i)=>texture(i))
emit('</defs>')
for(const l of loops.slice(0,8))line(mid,project(l.p),'#6f93ab',.66,.53)
const axes=[[1,0,0],[0,1,0],[0,0,1],[-1,0,0],[0,-1,0],[0,0,-1]]
for(let i=0;i<6;i++)for(let j=0;j<i;j++)if(!dot(axes[i],axes[j]))
  line(project(axes[i]),project(axes[j]),'#236382',.89,.79)
for(const {p,e1,e2,tone,r,J,label} of loops.sort((a,b)=>dot(a.p,view)-dot(b.p,view))){
  const xy=project(p),sense=Math.sign(J)
  const matrix=[...proj(mul(e1,r)),...proj(mul(e2,r)),...xy]
  const [light,color,dark]=inks[tone]
  const area=label?Math.sqrt(3)/18:4/9
  const theta=2.50*J*(label?3:4)/(2*area)
  emit('<g transform="matrix('+pt(matrix)+')"><title>'+(label??'Core')+' · '+J.toFixed(6)+'</title>')
  emit('<use xlink:href="#t'+tone+'" transform="rotate('+fixed(theta*360/tau)+')"/>')
  emit('<g transform="scale(1 '+sense+')"><path d="'+arc(.93,-.86,.64)+'" stroke="'+color+'" stroke-width=".021" fill="none"/>')
  emit('<path d="M.852 -.052L.93 .134L1.008 -.052Z" fill="'+dark+'" transform="rotate('+fixed(.64*360/tau)+')"/></g></g>')
  if(label){
    const [x,y]=add(xy,mul(unit(proj(p)),radius*scale))
    emit('<text x="'+fixed(Math.min(W-14,Math.max(14,x)))+'" y="'+fixed(y)+'" font-family="DejaVu Sans Mono" font-size="10" font-weight="bold" fill="'+dark+'" text-anchor="middle">'+label+'</text>')
  }
}
emit('</svg>')
console.log(out.join('\n'))
