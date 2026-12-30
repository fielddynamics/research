/* CPU projection of the actual tile vertices. No remote assets or GPU required. */
const Scene = (()=>{
const {tips,core,walsh,avg,plus,times,dot,val}=GFD
const palette=['#52e3f5','#ffac53','#be9bff'],white='#ecf8ff'
// Avoid assigning a visible angle to roundoff at a zero of the amplitude.
const phaseFloor=.001
const tint=(color,a)=>color+Math.round(255*Math.min(1,Math.max(0,a))).toString(16).padStart(2,'0')
function surface(canvas){
  const {width:w,height:h}=canvas.getBoundingClientRect(),d=Math.min(2,devicePixelRatio||1)
  const a=Math.round(w*d),b=Math.round(h*d)
  if(canvas.width!==a||canvas.height!==b){canvas.width=a;canvas.height=b}
  const ctx=canvas.getContext('2d');ctx.setTransform(d,0,0,d,0,0);ctx.clearRect(0,0,w,h)
  return [ctx,w,h]
}
function path(g,pts,color,width=1,fill=null){
  g.beginPath();g.moveTo(...pts[0])
  for(let i=1;i<pts.length;i++)g.lineTo(...pts[i])
  if(fill){g.closePath();g.fillStyle=fill;g.fill()}
  if(color){g.lineWidth=width;g.strokeStyle=color;g.stroke()}
}
function disk(g,p,r,color){
  g.fillStyle=color;g.beginPath();g.arc(p[0],p[1],r,0,Math.PI*2);g.fill()
}
function text(g,p,s,color='#a4b8d0',size=12,align='left'){
  g.fillStyle=color;g.textAlign=align;g.font=size+'px system-ui';g.fillText(s,p[0],p[1])
}
const sprites=new Map()
function glow(g,p,r,color,a=1){
  if(!sprites.has(color)){
    const cv=document.createElement('canvas');cv.width=cv.height=128
    const ctx=cv.getContext('2d'),gradient=ctx.createRadialGradient(64,64,0,64,64,64)
    for(const [at,v] of [[0,1],[.1,.75],[.24,.36],[.5,.1],[1,0]])gradient.addColorStop(at,tint(color,v))
    ctx.fillStyle=gradient;ctx.fillRect(0,0,128,128);sprites.set(color,cv)
  }
  g.globalAlpha=a;g.drawImage(sprites.get(color),p[0]-r,p[1]-r,r*2,r*2);g.globalAlpha=1
}
function lineGlow(g,p,q,color,width=1){
  path(g,[p,q],tint(color,.065),width*6);path(g,[p,q],tint(color,.18),width*2.3)
  path(g,[p,q],color,width)
}
const cubeEdges=[],tetEdges=[],coreEdges=[]
for(let i=0;i<8;i++)for(let j=0;j<i;j++){
  if(dot(tips[i],tips[j])===1)cubeEdges.push([i,j])
  if((i<4)===(j<4))tetEdges.push([i,j])
  if(i<6&&dot(core[i],core[j])===0)coreEdges.push([i,j])
}
const stars=Array.from({length:600},(_,i)=>[Math.abs(Math.sin(i*12.92)*516.123)%1,Math.abs(Math.sin(i*21.941)*19.49)%1,.12+.16*(i%5)])
// Interpolate camera depth where the orthographic picking ray meets a tile.
// Edge-on triangles have no pickable interior.
function depthAt(x,y,[a,b,c]){
  const ux=b[0]-a[0],uy=b[1]-a[1],vx=c[0]-a[0],vy=c[1]-a[1]
  const det=ux*vy-uy*vx
  if(Math.abs(det)<1e-8)return -Infinity
  const s=((x-a[0])*vy-(y-a[1])*vx)/det,t=((y-a[1])*ux-(x-a[0])*uy)/det
  return s>=0&&t>=0&&s+t<=1?a[2]+s*(b[2]-a[2])+t*(c[2]-a[2]):-Infinity
}
function hand(g,p,x,y,r){
  const a=Math.atan2(y,x),end=[p[0]+r*Math.cos(a),p[1]-r*Math.sin(a)]
  path(g,[p,end],'#05101b',3.8)
  path(g,[p,end],white,1.6)
  disk(g,p,1.5,white)
}
function arrow(g,a,b,current,norm,bond=false){
  const v=current/norm
  if(Math.abs(v)<(bond?1e-7:.001))return
  if(v<0)[a,b]=[b,a]
  const dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy)
  if(d<7)return
  const strength=Math.min(1,4*Math.sqrt(Math.abs(v)))
  const r=Math.min(d*.24,bond?7:3.1+strength*2)
  const pt=(u,w)=>[(a[0]+b[0])*.5+(u*dx-w*dy)*r/d,(a[1]+b[1])*.5+(u*dy+w*dx)*r/d]
  const color=bond?white:tint(white,.54+.45*strength)
  path(g,[a,b],color,bond?1.8:.7+strength)
  path(g,[pt(-.6,-.72),pt(1,0),pt(-.6,.72)],'#0b1624',.9,color)
}
// The eight sign triples are the outward normals of the true intersection.
const facets=tips.map(v=>v.map((sign,i)=>i+(sign<0?3:0)))
function drawCore(g,ks,turn,dim,compact){
  const faces=facets.map((ids,i)=>({ids,z:turn(tips[i])[2]/Math.sqrt(3)}))
  const near=new Set()
  for(const {ids,z} of faces.sort((a,b)=>a.z-b.z)){
    path(g,ids.map(i=>ks[i]),null,0,tint(palette[2],dim*(z>0?.12+.18*z:.045)))
    if(z>0)for(const i of ids)for(const j of ids)near.add(i*6+j)
  }
  for(const [i,j] of coreEdges){
    const fore=near.has(i*6+j)
    path(g,[ks[i],ks[j]],tint(fore?'#d9c3ff':palette[2],dim*(fore?.94:.4)),compact?.8:fore?1.45:.95)
  }
  for(const p of ks)disk(g,p,compact?1.3:2.6,tint('#e1ceff',dim))
}
function label(g,p,s,col){
  g.font='bold 12px system-ui';g.textAlign='left';g.strokeStyle='#08121f';g.lineWidth=3.5
  g.strokeText(s,p[0],p[1]);g.fillStyle=col;g.fillText(s,p[0],p[1])
}
class Viewer{
  constructor(canvas){
    this.canvas=canvas;this.view='orbit'
    this.layers={cube:true,mesh:true,separate:false,current:false,phase:false,time:false,labels:false,a:true,b:true,core:true}
    this.sweeps=3;this.cell=0;this.probe=-1;this.hover=-1;this.spin=false;this.reset()
  }
  reset(count=this.count||1){
    this.count=count
    const angles={1:[.26,.47],2:[.385,.305],5:[.2,.14],17:[.14,.49]}
    ;[this.yaw,this.pitch]=angles[count]
    this.zoom=1
  }
  pick(x,y){
    let best=Infinity,result=-1,z=-Infinity
    for(const [i,p,r] of this.hits||[]){
      const dx=x-p[0],dy=y-p[1]
      if(this.view!=='orbit'){
        if(dx>=-r&&dx<r&&dy>=-r&&dy<r)return i
      }else{
        const d=dx*dx+dy*dy
        if(r>0&&d<=r*r&&(d<best||d===best&&p[2]>z)){result=i;best=d;z=p[2]}
      }
    }
    // A drawn point takes priority. Else choose the nearest intersected surface.
    if(result<0&&this.view==='orbit')for(const [i,tri] of this.tiles||[]){
      const depth=depthAt(x,y,tri)
      if(depth>z){result=i;z=depth}
    }
    return result
  }
  draw(e,m){
    const [g,w,h]=surface(this.canvas)
    g.lineCap='round';g.lineJoin='round';this.hits=[];this.tiles=[];this.spectrum=[]
    if(w<100||h<200)return
    if(this.view!=='orbit')return this.flat(g,w,h,e,m)
    for(const [x,y,z] of stars)disk(g,[w*x,h*y],z,'#9ec8eb38')
    const sites=e.cells.sites,n=e.stride,L=e.local,count=sites.length
    const mobile=w<690,center=avg(sites)
    const ca=Math.cos(this.yaw),sa=Math.sin(this.yaw),cb=Math.cos(this.pitch),sb=Math.sin(this.pitch)
    const turn=([x,y,z])=>[ca*x+sa*z,-cb*y+sb*(ca*z-sa*x),sb*y+cb*(ca*z-sa*x)]
    const origins=sites.map(site=>times(plus(site,times(center,-1)),this.layers.separate?2.35:1))
    const all=origins.flatMap(o=>tips.map(v=>turn(plus(o,v))))
    const top=mobile?116:78,bottom=mobile?43:50,avail=h-top-bottom
    const maxX=Math.max(...all.map(p=>Math.abs(p[0]))),maxY=Math.max(...all.map(p=>Math.abs(p[1])))
    const scale=this.zoom*.46*Math.min((w-(mobile?62:100))/maxX,avail/maxY)
    const cx=w/2-(mobile?9:0),cy=top+avail*.5
    const proj=v=>{const [x,y,z]=turn(v);return [cx+x*scale,cy+y*scale,z]}
    const compact=count>5||scale<52
    // At low magnification local hands and arrows would obscure whole cells.
    const dense=scale<(n===132?75:n===36?42:25)
    const localId=index=>{
      if(Math.floor(index/n)!==this.cell)return -1
      return n===15?index%n:Math.min(index%n,n-4)
    }
    const active=localId(this.hover)>=0?localId(this.hover):localId(this.probe)

    const radius=Math.min(w*.43,avail*.67)
    // A faint camera reticle and a world-space floor grid provide depth references.
    g.lineWidth=.8
    for(let i=0;i<120;i++){
      const t=i*Math.PI/60
      const at=r=>[cx+r*Math.cos(t),cy+r*Math.sin(t)]
      path(g,[at(radius),at(radius+(i%5?3:7))],i%5?'#7197b226':'#7197b24d',.8)
    }
    const gridStep=scale*(compact?1:.5),gridW=15
    g.save();g.translate(cx,cy+scale*cb*(1-Math.min(...origins.map(o=>o[1]))));g.scale(gridStep,gridStep*(sb<0?-1:1)*Math.max(.025,Math.abs(sb)))
    g.rotate(-this.yaw)
    const fade=g.createRadialGradient(0,0,0,0,0,gridW)
    fade.addColorStop(0,'#5c9abb36');fade.addColorStop(.5,'#5c9abb1a');fade.addColorStop(1,'#5c9abb00')
    g.lineWidth=.7/gridStep;g.strokeStyle=fade;g.beginPath()
    for(let i=-gridW;i<=gridW;i++){g.moveTo(i,-gridW);g.lineTo(i,gridW);g.moveTo(-gridW,i);g.lineTo(gridW,i)}
    g.stroke();g.restore()
    const show=s=>s===-1?this.layers.core:s===0?this.layers.a:this.layers.b
    const order=origins.map((o,i)=>[i,proj(o)])
    const markers=[],labels=[],centers=[]
    // Ghost neighbouring cells so the selected chamber stays readable at shared vertices.
    order.sort(([a,p],[b,q])=>(a===this.cell)-(b===this.cell)||p[2]-q[2])
    for(const [cell,origin] of order){
      const focus=cell===this.cell||count===1,dim=focus?1:count===2?.74:this.layers.separate?.55:count>5?.22:.34
      const P=v=>proj(plus(origins[cell],v)),vs=tips.map(P),ks=core.map(P),off=cell*n
      const pp=L.nodes.map(({pos})=>P(pos)),intensity=i=>Math.min(1,Math.sqrt(val(e.x,e.y,i+off)/m.norm)*3.6)
      if(this.layers.cube){
        for(const [i,j] of cubeEdges){
          const a=vs[i],b=vs[j],fore=(a[2]+b[2])/2>origin[2]
          if(!fore)g.setLineDash([4,5])
          path(g,[a,b],tint('#98b2d1',(fore?.62:.33)*dim),fore?1:.8)
          g.setLineDash([])
        }
      }

      // Translucent back-to-front triangles, shaded by live local power.
      if(n!==15){
        const ids=Array.from({length:n-4},(_,i)=>i).sort((a,b)=>pp[a][2]-pp[b][2])
        for(const i of ids){
          const q=L.nodes[i]
          if(!show(q.side))continue
          const col=palette[q.side],v=intensity(i),on=this.probe===off+i||this.hover===off+i
          const pts=q.tri.map(P)
          this.tiles.push([off+i,pts])
          const front=vs[4*q.side+q.f][2]<origin[2]
          const alpha=dim*(front?1:.55)
          const signal=this.layers.time&&q.f===0
          const fill=on?'#ffffff9a':tint(signal?'#c79aff':col,Math.min(.75,alpha*((signal?.20:.055)+v*.63)))
          path(g,pts,on?white:this.layers.mesh&&(focus||this.layers.separate&&!compact)?tint(signal?'#ceafff':col,alpha*(.28+v*.45)):null,on?1.6:.68,fill)
        }
      }
      if(this.layers.core)drawCore(g,ks,turn,dim,compact)
      // Tip-to-tip skeleton and its six true octahedral intersections.
      for(const [i,j] of tetEdges.slice().sort(([i,j],[k,l])=>vs[i][2]+vs[j][2]-vs[k][2]-vs[l][2])){
        const side=i>>2
        if(!show(side))continue
        const color=palette[side],a=vs[i],b=vs[j]
        if(focus&&a[2]+b[2]>2*origin[2]-.45)lineGlow(g,a,b,color,compact?1:1.65)
        else path(g,[a,b],tint(color,dim*.68),compact?.95:1.15)
      }
      if(this.layers.time&&focus)for(let s=0;s<2;s++)if(show(s)){
        const t=vs.slice(4*s+1,4*s+4)
        g.setLineDash([6,6]);path(g,[...t,t[0]],'#e9d8ff',1.7);g.setLineDash([])
      }
      if(focus&&(this.layers.current||n===15)){
        // Use actual matrix entries, including depth couplings. Coincident origin
        // coordinates are one marker, so sum signed flows on each such link.
        const {ptr,j,v}=e.H,originIndex=n===15?n:n-4
        for(let i=0;i<originIndex;i++){
          if(!show(L.nodes[i].side))continue
          let net=0
          for(let k=ptr[off+i];k<ptr[off+i+1];k++){
            const to=j[k]-off
            if(to<=i||to>=n||!show(L.nodes[to].side))continue
            if(n===15)path(g,[pp[i],pp[to]],'#879eb145',.8)
            if(!this.layers.current||dense&&active!==i&&active!==Math.min(to,originIndex))continue
            const flux=e.current(off+i,j[k],v[k])
            if(n!==15&&to>=originIndex)net+=flux
            else arrow(g,pp[i],pp[to],flux,m.norm)
          }
          if(net)arrow(g,pp[i],pp[originIndex],net,m.norm)
        }
      }
      for(let i=0;i<8;i++){
        const side=i>>2
        if(!show(side))continue
        const p=vs[i],col=palette[side]
        if(focus)glow(g,p,compact?8:17,col,.72)
        disk(g,p,compact?1.8:3.6,tint(col,dim));disk(g,p,compact?.8:1.4,tint(white,dim))
        if(focus&&this.layers.labels)labels.push([[p[0]+7,p[1]-6],'AB'[side]+i%4,col])
      }
      for(let i=0;i<n;i++){
        const q=L.nodes[i],p=pp[i],v=intensity(i),idx=i+off
        if(!show(q.side))continue
        const col=palette[q.side<0?2:q.side]
        if(q.kind==='Origin'&&n!==15&&i!==n-4)continue
        const o=q.kind==='Origin',amp=o&&n!==15?Math.min(1,Math.sqrt([0,1,2,3].reduce((z,a)=>z+val(e.x,e.y,idx+a),0)/m.norm)*3.6):v
        const group=o&&n!==15,probe=group&&this.probe>=idx&&this.probe<idx+4?this.probe:idx
        const on=idx===this.hover||probe===this.probe
        const visible=o||amp>.01||n===15||this.layers.mesh&&!compact&&focus
        this.hits.push([idx,p,o||n===15?(compact?6:10):visible?(compact?2.5:4+amp*2):0])
        if(amp>.03||o){
          const r=Math.min(scale*.26,compact?4:9)+Math.min(scale*.4,compact?14:29)*amp
          glow(g,p,o?r*1.5:r,col,Math.min(1,.33+amp))
        }
        if(visible){
          disk(g,p,(compact?.65:1)+(o?3:0)+(compact?2:3.4)*amp,tint(col,.5+amp))
          if(amp>.16||o)disk(g,p,(o?2:.75)+amp*1.85,white)
        }
        if(this.layers.phase&&focus&&(!dense||active===i)&&(!group||probe===this.probe)&&intensity(probe-off)>3.6*phaseFloor){
          markers.push([p,e.x[probe],e.y[probe],Math.max(4,Math.min(scale*.085,11))])
        }
        if(on)markers.push([p])
        if(o&&count>1){
          centers.push([p,focus])
          labels.push([[p[0]+6,p[1]-6],String(cell),focus?palette[0]:white])
        }
      }
    }
    for(let i=0;i<e.cells.bonds.length;i++){
      const [a,b]=e.cells.bonds[i],p=proj(origins[a]),q=proj(origins[b])
      path(g,[p,q],'#08101dcc',3.6)
      path(g,[p,q],'#d3e4f5b0',1.25)
      if(this.layers.current||count===2&&this.layers.section)arrow(g,p,q,m.flux[i],m.norm,true)
    }
    // The two physical section triangles lie in the same transverse plane.
    // A separated drawing has no common section.
    if(this.layers.section&&!this.layers.separate&&count>1){
      const [a,b,port]=e.cells.bonds[this.bondIndex||0]
      const center=avg([origins[a],origins[b]])
      const directions=tips.slice(0,4).filter((_,i)=>i!==port)
      for(const sign of [1,-1]){
        const T=directions.map(v=>proj(plus(center,times(plus(times(v,3),tips[port]),sign/8))))
        const order=n===132&&e.config.interface==='resolved'?4:2
        path(g,[...T,T[0]],'#e9f3ffcc',1.25,sign===1?'#5ce3ff24':'#ffb65322')
        for(let i=0;i<3;i++)for(let k=1;k<order;k++){
          const segment=[1,2].map(d=>plus(times(T[i],k/order),times(T[(i+d)%3],1-k/order)))
          path(g,segment,'#e9f3ff88',.66)
        }
      }
    }
    for(const [p,focus] of centers){
      disk(g,p,4,'#07111c')
      disk(g,p,2.8,focus?palette[0]:palette[2])
      disk(g,p,1.3,white)
    }
    for(const [p,x,y,r] of markers){
      if(r)hand(g,p,x,y,r)
      else{g.strokeStyle=white;g.lineWidth=1.2;g.beginPath();g.arc(p[0],p[1],9,0,Math.PI*2);g.stroke()}
    }
    for(const entry of labels)label(g,...entry)
    const keyY=h-(mobile?48:58)
    if(this.layers.phase)text(g,[w-18,keyY],'Phase   → +Re   ↑ +Im',white,11,'right')
    if(dense&&(this.layers.phase||this.layers.current)){
      text(g,[w-18,keyY-(this.layers.phase?16:0)],'Zoom in or select a site for detail',white,11,'right')
    }
    if(w>=690){
      const base=[54,h-92],colors=['#ff9376','#89d5ac','#81aff7']
      ;[[1,0,0],[0,1,0],[0,0,1]].forEach((a,i)=>{
        const b=turn(a),pt=r=>[base[0]+r*b[0],base[1]+r*b[1]]
        path(g,[base,pt(22)],colors[i],1.4)
        const p=pt(31);p[1]+=4;text(g,p,'XYZ'[i],colors[i],10,'center')
      })
    }
  }
  flat(g,w,h,e,m){
    const count=e.stride===132?64:16,cols=Math.sqrt(count),cell=this.cell
    const spectrum=this.view==='walsh',mobile=w<690,phase=this.layers.phase
    const top=mobile?145:112,margin=mobile?13:24
    // Leave the bottom row clear of the cumulative Walsh controls.
    const bottom=(spectrum?85:62)+(phase?18:0)
    const size=Math.min((w-2*margin-18)/2,h-top-bottom)
    if(size<40)return
    const box=size/cols,left=(w-2*size-18)/2,y0=top+(h-top-size-bottom)/2
    for(let side=0;side<2;side++){
      const base=cell*e.stride+side*count,x0=left+side*(size+18)
      const col=palette[side]
      text(g,[x0,y0-11],'Tet'+'AB'[side]+(size<150?'':spectrum?'  /  Walsh':'  /  Tiles'),col,mobile?12:14)
      let a=e.x.slice(base,base+count),b=e.y.slice(base,base+count)
      if(spectrum){
        const depth=Math.min(count===64?3:2,this.sweeps)
        a=walsh(a,depth);b=walsh(b,depth)
      }
      const power=(dot(a,a)+dot(b,b))/m.norm
      text(g,[x0+size,y0-11],(100*power).toFixed(2)+'%',col,mobile?11:13,'right')
      for(let i=0;i<count;i++){
        const q=e.local.nodes[side*count+i]
        const ix=count===64?4*(q.f%2)+q.u:q.c,iy=count===64?4*(q.f>>1)+q.c:q.f
        const x=x0+ix*box,y=y0+iy*box,mid=[x+box/2,y+box/2]
        const amplitude=Math.sqrt(val(a,b,i)/m.norm)
        const occupied=Math.sqrt(amplitude),inset=box>27?1.5:.9
        g.fillStyle=tint(col,.065+.9*occupied);g.fillRect(x+inset,y+inset,box-inset*2,box-inset*2)
        if(phase&&amplitude>phaseFloor){
          const p=box>=37?[mid[0],mid[1]-box*.13]:mid
          hand(g,p,a[i],b[i],Math.min(box*.26,15))
        }
        if((!phase&&box>=19)||(phase&&box>=37)){
          const fontSize=Math.min(phase?11:13,Math.max(8,box*.32))
          text(g,[mid[0],phase?y+box-5:mid[1]+fontSize*.34],q.label.slice(4),occupied>.44?'#061324':'#e0ebf5',fontSize,'center')
        }
        if(spectrum)this.spectrum[base+i]=[a[i],b[i]]
        if(this.hover===base+i||!spectrum&&this.probe===base+i){
          g.strokeStyle=white;g.lineWidth=1.5;g.strokeRect(x+1,y+1,box-2,box-2)
        }
        this.hits.push([base+i,mid,box/2])
      }
      if(count===16&&!spectrum){
        g.strokeStyle='#d4b0ff';g.lineWidth=1.4;g.strokeRect(x0,y0,size,box)
      }else if(count===64){
        for(let f=0;f<4;f++){
          g.strokeStyle=f===0&&!spectrum?'#d4b0ff':'#586576';g.lineWidth=f===0&&!spectrum?1.5:.8
          g.strokeRect(x0+(f%2)*4*box,y0+(f>>1)*4*box,4*box,4*box)
        }
      }
    }
    const caption=spectrum?'Walsh modes':'Face · channel'+(count===64?' · subchannel':'')
    text(g,[w/2,y0+size+21],caption+'    /    Cell '+cell,'#b7c8df',12,'center')
    if(phase)text(g,[w/2,y0+size+39],'Phase   → +Re   ↑ +Im',white,11,'center')
  }
}
return {Viewer,walsh}
})()
