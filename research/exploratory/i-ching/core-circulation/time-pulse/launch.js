// No prescribed rotation, no phase differences. All inputs have unit norm.
const {launch}=require('../../gfd-engine/core31')
const order=[0,5,1,3,2,4], runs={}
const face=Array.from({length:16},(_,k)=>k)
function run(name,indices,g=1,model='corner',step=.01,end=10){
 const e=launch('base',1,g,model)
 e.x.fill(0);e.y.fill(0)
 for(const i of indices)e.x[i]=1/Math.sqrt(indices.length)
 const initial=e.measure(),rows=[]
 let normError=0,energyError=0
 for(let n=0;n<=Math.round(end/step);n++){
    if(n)e.step(step)
    let z=e.measure()
    normError=Math.max(normError,Math.abs(z.norm-initial.norm))
    energyError=Math.max(energyError,Math.abs(z.energy-initial.energy))
    const sums=[1,2].map(s=>order.reduce((sum,i,k)=>sum+e.current(128+i,128+order[(k+s)%6]),0))
    const rates=[0,0]
    for(let j=128;j<134;j++)for(let l=e.H.ptr[j];l<e.H.ptr[j+1];l++){
        const i=e.H.j[l];if(i<128)rates[i>>6]+=e.current(i,j,e.H.v[l])
    }
    rows.push([n*step,...sums,...order.map(i=>e.x[128+i]),...order.map(i=>e.y[128+i]),...rates])
 }
 runs[name]={g,model,indices,sign:indices.length===1?e.local.nodes[indices[0]].chi:0,step,normError,energyError,rows}
}
for(let i=0;i<16;i++)run('A0'+Math.floor(i/4)+(i%4),[i])
run('uniform',face)
run('bothUniform',face.concat(face.map(i=>i+64)))
run('equalPair',[6,70])
run('equalMirror',[6,7])
run('sameSign',[6,11,13])
run('noBarrier',[6],0)
run('noCorner',[6],1,'oct')
run('refined',[6],1,'corner',.005)
run('late',[6],1,'corner',.025,80)
console.log(JSON.stringify(runs))
