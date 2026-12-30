// Compare the live Taylor solver and a pivoted determinant with the spectral reference.
'use strict'
const {read}=require('./transmission27'),d=require('./transmission27_data'),assert=require('node:assert/strict')
function volume(m){
  let result=0
  const power=([x,y])=>x*x+y*y
  for(let j=0;j<m.length;j++){
    let p=j
    for(let i=j+1;i<m.length;i++)if(power(m[i][j])>power(m[p][j]))p=i
    const tmp=m[j];m[j]=m[p];m[p]=tmp
    const [a,b]=m[j][j],den=power(m[j][j])
    assert(den>0)
    result+=Math.log10(den)
    for(let i=j+1;i<m.length;i++){
      const [x,y]=m[i][j],u=(x*a+y*b)/den,v=(y*a-x*b)/den
      for(let k=j+1;k<m.length;k++){
        const [r,s]=m[j][k]
        m[i][k][0]-=u*r-v*s
        m[i][k][1]-=v*r+u*s
      }
    }
  }
  return result
}
let maxPower=0,maxLog=0
for(const r of d.rows){
  const {columns,matrix}=read(r.t)
  for(let i=0;i<21;i++)for(let j=0;j<21;j++){
    maxPower=Math.max(maxPower,Math.abs(matrix[i][j]-r.matrix[i][j]))
    for(let k=0;k<2;k++)assert(Math.abs(columns[i][j][k]-columns[j][i][k])<1e-12)
  }
  maxLog=Math.max(maxLog,Math.abs(volume(columns)-r.logVolume))
}
for(const peak of d.peaks){
  const {matrix,columns}=read(peak.t)
  assert(Math.abs(volume(columns)-peak.logVolume)<1e-8)
  if(peak.label==='mean')assert(Math.abs(matrix.flat().reduce((s,x)=>s+x,0)/21-peak.gain)<1e-12)
}
for(const r of d.matches){
  const measured=volume(read(r.t).columns)
  assert(Math.abs(measured-Math.log10(d.goal/r.factor))<1e-8)
}
for(const r of d.weak)assert(Math.abs(volume(read(1,r.kappa).columns)-r.volume)<1e-7)
assert(maxPower<1e-12 && maxLog<1e-7)
console.log('PASS',d.rows.length,'matrices, max power error',maxPower,'max log10 volume error',maxLog)
