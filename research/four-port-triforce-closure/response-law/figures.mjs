// Run with Node 18+ after response.py. No external packages.
import {readFileSync,writeFileSync,mkdirSync} from 'node:fs'
import assert from 'node:assert/strict'
mkdirSync('figures',{recursive:true})
const freq=readFileSync('gains.csv','utf8').trim().split('\n').slice(1).map(r=>[...r.split(',')[1]].map(Number))
const fan=freq.flatMap((v,i)=>new Set(v.filter(Boolean)).size===1?[i]:[])
assert.deepEqual(fan,[0,1,2,7,14,15,20])
const plus=[7,14],minus=[9,15,18],support=plus.concat(minus)
const teal='#5ce7d6',red='#ff947e',gold='#ffd076',white='#f3f7ff',muted='#b6c7da',bg='#0c1726',panel='#16273a',line='#354d67'
let svg=''
function text(x,y,t,size=24,color=white,weight=400,anchor='start'){
 svg+='<text x="'+x+'" y="'+y+'" font-size="'+size+'" fill="'+color+'" font-weight="'+weight+'" text-anchor="'+anchor+'">'+t+'</text>\n'
}
function mid(x,y,t,size,color,weight){text(x,y,t,size,color,weight,'middle')}
function rect(x,y,w,h,fill,r=10){svg+='<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+r+'" fill="'+fill+'"/>\n'}
function dot(x,y,r,fill,stroke='none',width=2){svg+='<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+width+'"/>\n'}
function poly(points,fill,stroke,width=2){svg+='<polygon points="'+points.map(p=>p.join(',')).join(' ')+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+width+'"/>\n'}
function begin(n,title,sub){
 svg='<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="810" viewBox="0 0 1440 810" font-family="DejaVu Sans, sans-serif"><title>'+title+'</title><desc>'+sub+'</desc>\n'
 rect(0,0,1440,810,bg,0)
 text(54,49,'GRAVITY FIELD DYNAMICS     /     FOUR-PORT CLOSURE                                      FIGURE  0'+n,18,teal,700)
 text(52,109,title,44,white,700);text(54,151,sub,23,muted)
 rect(54,175,1332,2,line,0)
}
function end(name){writeFileSync('figures/'+name+'.svg',svg+'</svg>\n')}
function polar(i,n,r,cx=390,cy=490){
 const a=2*Math.PI*i/n
 return [cx+r*Math.sin(a),cy-r*Math.cos(a)].map(x=>Number(x.toFixed(3)))
}
const mul=(a,b)=>a*b?1+(a+b-2)%3:0
const groups=[[],...support.map(()=>[])]
for(let i=0;i<64;i++){
 const x=[i>>4,(i>>2)&3,i&3]
 const hits=support.flatMap((j,k)=>x.reduce((s,t,l)=>s^mul(t,freq[j][l]),0)===0?[k+1]:[])
 assert.ok([1,5].includes(hits.length))
 const group=hits.length===5?0:hits[0]
 assert.equal(group===1||group===2,(x[0]===x[1])!==(x[0]===x[2]))
 groups[group].push(x.join(''))
}
assert.deepEqual(groups.map(g=>g.length),[4,12,12,12,12,12])
begin(1,'The five planes partition 64 addresses','Each plane contains the same four addresses and twelve more that belong to that plane alone.')
const headers=['CORE','+  PLANE 7','+  PLANE 14','−  PLANE 9','−  PLANE 15','−  PLANE 18']
groups.forEach((g,i)=>{
 const x=54+222*i,c=i===0?gold:i<3?teal:muted
 rect(x,212,204,328,panel);rect(x,212,204,5,c,2)
 mid(x+102,258,headers[i],19,c,700)
 g.forEach((addr,j)=>mid(x+58+88*(j%2),306+40*Math.floor(j/2),addr,23,white))
 if(i===0){mid(x+102,438,'Shared by',20,gold);mid(x+102,467,'all five planes',20,gold)}
})
;['4 core','24 differences','36 other averages'].forEach((label,i)=>mid([156,489,1044][i],586,label,25,[gold,teal,muted][i],700))
mid(720,658,'64  =  24 torsion addresses  +  (4 + 36) symmetric addresses',31,white,700)
mid(720,732,'8m  =  3 + h₇ + h₁₄ − h₉ − h₁₅ − h₁₈',32,teal,700)
end('01-planes')
begin(2,'One signed line generates all 21 contrasts','Station numbers follow the Chapter 6 Singer shift L. Each clockwise step adds one modulo 21.')
dot(390,490,237,'none',line,3)
poly([...support].sort((a,b)=>a-b).map(i=>polar(i,21,237)),'#182e40','#537995',2)
for(let i=0;i<21;i++){
 const [x,y]=polar(i,21,237),c=plus.includes(i)?teal:minus.includes(i)?red:muted
 if(fan.includes(i))dot(x,y,22,bg,gold,3)
 dot(x,y,support.includes(i)?16:9,c)
 if(support.includes(i))mid(x,y+7,plus.includes(i)?'+':'−',21,bg,700)
 mid(...[polar(i,21,278)[0],polar(i,21,278)[1]+8],i,23,c,700)
}
rect(289,440,202,94,bg);mid(390,478,'21 shifts',32,white,700);mid(390,516,'rank 21',25,teal)
text(772,249,'SIGNED SUPPORT',19,muted,700)
text(772,298,'+   7, 14',30,teal,700);text(772,343,'−   9, 15, 18',30,red,700)
text(772,412,'GOLD RINGS   /   FANO SUBPLANE',19,gold,700)
text(772,452,fan.join(', '),26,white,700)
text(772,496,'The line intersects it at 7, 14 and 15.',23,muted)
rect(750,553,621,169,panel)
text(777,599,'Every pair of distinct shifts shares',23)
text(777,632,'exactly one station.',23)
text(777,686,'det B = −2¹⁹',31,teal,700)
end('02-singer')
begin(3,'Returning the uncovered tips preserves the mean','The overlap uses planar areas. Each uncovered portion returns to its own lateral tile in phase.')
const tri=offset=>[0,1,2].map(i=>polar(i+offset,3,258,374,475))
poly(tri(.5),'#793d46',red,3);poly(tri(0),'#155465',teal,3)
poly(Array.from({length:6},(_,i)=>polar(i+.5,6,258/Math.sqrt(3),374,475)),'#51452e',gold,3)
for(let i=0;i<3;i++){
 const a=tri(0)[i],b=tri(0)[(i+1)%3]
 const [x,y]=a.map((v,j)=>(v+b[j])/2)
 dot(x,y,3,teal)
}
poly([0,1,2].map(i=>polar(i+.5,3,129,374,475)),'none',teal,2)
for(let i=0;i<3;i++){
 const [x,y]=polar(i,3,187,374,475)
 svg+='<path transform="translate('+x+' '+y+') rotate('+120*i+')" d="M-16 17 V-3 A16 16 0 0 1 16 -3 V20 M7 10 L16 20 L25 10" fill="none" stroke="'+gold+'" stroke-width="5"/>'
}
mid(374,470,'2/3',34,gold,700);mid(374,498,'shared area',17,white)
mid(374,766,'4/9 of each lateral tile lies outside the hexagon.',20,muted)
text(735,232,'CLOSED BOND    /    CENTRAL TILE FIRST',19,muted,700)
text(755,349,'F  =  1/9  ×',29,white,700)
const F=[[6,1,1,1],[1,4,2,2],[1,2,4,2],[1,2,2,4]]
F.forEach((row,i)=>{
 assert.equal(row.reduce((a,b)=>a+b),9)
 row.forEach((n,j)=>{rect(986+j*71,252+i*46,66,42,i===j&&i>0?'#584925':panel,4);mid(1019+j*71,281+i*46,n,23,i===j&&i>0?gold:white,700)})
})
;['Uniform mean','Central contrast','Circulation  (×2)'].forEach((label,i)=>{
 const y=487+i*60
 text(735,y,label,21);rect(976,y-15,300,14,line,7);rect(976,y-15,300*[1,5/9,2/9][i],14,[white,teal,red][i],7);text(1297,y,['1','5/9','2/9'][i],22)
})
rect(715,658,664,95,panel);mid(1047,693,'CENTRAL / CIRCULATING INTENSITY',17,muted,700);mid(1047,734,'(5/9)² ÷ (2/9)²  =  25/4  =  6.25',27,teal,700)
end('03-reflection')
begin(4,'Two reflections reverse the four middle contrasts','The table counts joint dimensions. The signs show how each depth responds to the two reflections.')
const cols=[380,548,715,859,1007,1120,1280]
;['Bright','2 circulating','3 circulating','Total','R₁','R₂','R₁ R₂'].forEach((h,i)=>mid(cols[i],241,h,20,muted,700))
const rows=[[1,0,0,1,'+','+','+'],[2,2,0,4,'−','+','−'],[4,10,2,16,'−','−','+'],[7,12,2,21,'','','']]
rows.forEach((row,i)=>{
 const y=260+68*i
 rect(54,y,1332,62,i===1?'#482d38':panel,5)
 const c=i===1?red:i===3?gold:white
 text(80,y+40,['Face  D₁','Channel  D₂','Subchannel  D₃','Total'][i],23,c,700)
 row.forEach((n,j)=>mid(cols[j],y+41,n,26,c,700))
})
mid(720,586,'U = R₁ R₂ = D₁ − D₂ + D₃       •       E = (I + U)/2 = D₁ + D₃',30,white,700)
mid(720,647,'tr E = 17   •   tr U = 13   •   tr(EG) / tr(UG) = 17/13',30,teal,700)
mid(720,708,'The Green function G here uses a diagonal transmission and one 21-station cycle away from a pole.',22,muted)
mid(720,747,'The signed three-level bond with mixing gives 1.300909 instead. Direct junction power gives 17/21.',22,muted)
end('04-reflections')
