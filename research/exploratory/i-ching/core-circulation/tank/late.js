const fs=require('fs'),path=require('path')
const {launch}=require(path.resolve('core31')), {powers}=require(path.resolve('sectors34'))
function follow(tag,r=.4,u=.00005,v=.00005,T=1000,n=1){
 const e=launch(6,1,1,'corner'),{x,y}=e
 for(let i=0;i<128;i++)x[i]=r*e.local.nodes[i].chi
 x[6]+=u+v;x[70]+=u-v
 const scale=Math.sqrt(48)*r/Math.hypot(...x)
 for(let i=0;i<128;i++)x[i]*=scale
 const start=e.measure(),fd=fs.openSync(path.join(__dirname,tag+'.csv'),'w')
 fs.writeSync(fd,'t,oddNorm,rotPower,core,Ain,Bout,waist,direct,jmin,jmax,powerA,scalar\n')
 let drift=0
 const cut=(l,h,u,v)=>{
   let sum=0
   for(let a=l;a<h;a++)for(let k=e.H.ptr[a];k<e.H.ptr[a+1];k++){
     const b=e.H.j[k]
     if(b>=u&&b<v)sum+=e.current(a,b,e.H.v[k])
   }
   return sum
 }
 for(let k=0;k<=20*T;k++){
   if(k)for(let j=0;j<n;j++)e.step(.05/n)
   let delta=0,core=0,pa=0
   for(let i=0;i<67;i++){
     let a=i<64?i:i+64,b=a+(i<64?64:3)
     delta+=((x[a]-x[b])**2+(y[a]-y[b])**2)/2
     if(i<64)pa+=x[a]**2+y[a]**2
     else core+=x[a]**2+y[a]**2+x[b]**2+y[b]**2
   }
   const [,p,m]=powers(e)
   let jmin=Infinity,jmax=-Infinity
   for(let b of [128,131])for(let j=0;j<3;j++){
     const f=e.current(b+j,b+(j+1)%3)
     jmin=Math.min(jmin,f);jmax=Math.max(jmax,f)
   }
   const a=cut(0,64,128,134),b=cut(128,134,64,128),w=cut(131,134,128,131),d=cut(0,64,64,128)
   let scalar=0
   for(let j=128;j<131;j++)for(let i=131;i<134;i++)scalar+=2*(x[i]*y[j]-y[i]*x[j])/3
   fs.writeSync(fd,[k*0.05,Math.sqrt(delta),p+m,core,a,b,w,d,jmin,jmax,pa,scalar].join(',')+'\n')
   if(k%20===0){const obs=e.measure();drift=Math.max(drift,Math.abs(obs.norm-start.norm),Math.abs(obs.energy-start.energy))}
 }
 fs.closeSync(fd)
 console.log({tag,drift})
 if(drift>1e-7)throw Error('excessive drift')
}
if(require.main===module)follow(...process.argv.slice(2).map((v,i)=>i?Number(v):v))
module.exports={follow}
