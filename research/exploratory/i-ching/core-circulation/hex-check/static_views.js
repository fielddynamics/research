// Render the same draw() calls as vector primitives for script-free viewers.
const fs=require('fs'), path=require('path')
const template=fs.readFileSync(path.join(__dirname,'view.template'),'utf8')
const GFD=require('../../gfd-engine/engine')
const Core31=require('../../gfd-engine/core31')
const launchState=JSON.parse(fs.readFileSync(0,'utf8'))
const n=x=>+x.toFixed(3)
let points=[],svg=[],transform='',cx,cy,fw,fh
const canvas={clientWidth:432,clientHeight:426,width:432,height:426,getContext(){return ctx}}
const ctx={
 setTransform(){},clearRect(){svg=[]},globalAlpha:1,beginPath(){points=[]},
 moveTo(x,y){points.push(n(x)+','+n(y))},lineTo(x,y){this.moveTo(x,y)},closePath(){},
 translate(x,y){transform='translate('+n(x)+' '+n(y)+')'},rotate(a){transform+=' rotate('+n(180*a/Math.PI)+')'},
 save(){},restore(){transform=''},
 roundRect(x,y,w,h){points='<rect x="'+n(x)+'" y="'+n(y)+'" width="'+n(w)+'" height="'+n(h)+'" rx="6"'},
 arc(x,y,r){points='<circle cx="'+n(x)+'" cy="'+n(y)+'" r="'+n(r)+'"'},
 emit(fill,stroke){
   let tag=typeof points==='string'?points:'<'+(fill==='none'?'polyline':'polygon')+' points="'+points.join(' ')+'"'
   let props=' fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+n(this.lineWidth||1)+'" opacity="'+n(this.globalAlpha)+'"'
   if(transform)props+=' transform="'+transform+'"'
   if(tag.startsWith('<circle')&&this.shadowBlur>5) svg.push(tag+props+' filter="url(#halo'+this.slot+')"/>')
   svg.push(tag+props+'/>')
 },
 fill(){this.emit(this.fillStyle,'none')},stroke(){this.emit('none',this.strokeStyle)},
 measureText(s){return {width:s.length*6.75}},
 fillText(t,x,y){svg.push('<text x="'+n(x)+'" y="'+n(y+3.9)+'" font-family="Arial,sans-serif" text-anchor="middle" font-size="11.5" font-weight="bold" fill="'+this.fillStyle+'">'+t+'</text>')}
}
function fit(c){ctx.clearRect();return [ctx,432,426]}
const pi=Math.PI,tau=2*pi
const devicePixelRatio=1
const $=id=>id==='art'?canvas:{checked:id==='spiral'?guide:true}
let guide=false,yaw=.32,elev=.28,frame=0,turn=0
const e=Core31.launch('base',1,1,'corner')
e.x.set(launchState[0]);e.y.set(launchState[1])
for(let k=0;k<12;k++)e.step(.025)
const definitions=template.slice(template.indexOf('const teal='),template.indexOf('const names='))
const drawing=template.slice(template.indexOf('const blend='),template.indexOf('for(const key in seeds)'))
const code=definitions+'\n'+drawing+`
const tiles=e.local.nodes.slice(0,128).map(n=>n.pos)
const powers=Array.from(e.x,(x,i)=>x*x+e.y[i]**2)
const currents=[1,2].flatMap(s=>order.map((j,i)=>e.current(128+j,128+order[(i+s)%6])))
const samples=[{currents,powers}]
const out=[]
for(let slot=0;slot<3;slot++){
 ctx.slot=slot;guide=slot===2;yaw=slot===1?0:.32;elev=slot===1?Math.PI/2:.28
 draw()
 out.push('<svg class="panel p'+slot+'" viewBox="0 0 432 426" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Stellated octahedron and measured core currents"><defs><filter id="halo'+slot+'" x="-150%" y="-150%" width="400%" height="400%"><feGaussianBlur stdDeviation="3"/></filter></defs>'+svg.join('')+'</svg>')
}
process.stdout.write(out.join('\\n'))
`
eval(code)
