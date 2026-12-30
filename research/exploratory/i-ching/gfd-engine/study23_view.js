;(()=>{
  'use strict'
  const $=id=>document.getElementById(id),d=Study23,o=d.osc,m=d.mixed,F=d.field
  const exp=x=>x.toExponential(3),row=(label,x)=>'<tr><td>'+label+'</td><td>'+x+'</td></tr>'
  const ctx=$('maps').getContext('2d')
  function globe(cx,third){
    const r=157,img=ctx.createImageData(2*r,2*r)
    for(let i=0;i<2*r;i++)for(let j=0;j<2*r;j++){
      const u=(i-r+.5)/r,v=(r-j-.5)/r,w2=1-u*u-v*v
      if(w2<0)continue
      const w=Math.sqrt(w2),X=.8*u+.6*w,Y=.8*w-.6*u,Z=v
      const value=(Y*Y-Z*Z)*(third?X*3*Math.sqrt(3)/2:1)
      const a=(.65+.35*w)*Math.sqrt(Math.abs(value)),col=value>0?[118,226,193]:[255,166,94]
      const offset=4*(i+j*2*r)
      for(let k=0;k<3;k++)img.data[offset+k]=(1-a)*[19,54,68][k]+a*col[k]
      img.data[offset+3]=255
    }
    ctx.putImageData(img,cx-r,16)
    ctx.strokeStyle='#8bb5b5';ctx.beginPath();ctx.arc(cx,173,r,0,2*Math.PI);ctx.stroke()
    ctx.fillStyle='#eaf4e9';ctx.textAlign='center';ctx.font='26px monospace';ctx.fillText(third?'X(Y² − Z²)':'Y² − Z²',cx,380)
  }
  globe(237,false);globe(723,true)
  function snapshot(){
    const j=+$('time').value,q=m.rows[j],p=o.rows[j]
    $('second').textContent=exp(q.d2);$('third').textContent=exp(q.d3);$('prod').textContent=exp(q.product)
    $('match').innerHTML=row('AQUAL dipole coefficient',exp(q.at2))+row('Engine parity dipole',exp(q.axial))+row('Flywheel current fit · 0001',(100*p.fit1).toFixed(2)+'%')
    $('test').textContent=(q.at2*q.axial>0?'Same sign':'Opposite signs')+' at this time. The fit gives the fraction of squared central current in the flywheel matrix subspace.'
  }
  const desc={
    fixed:'Holding the enclosed source fixed allows the mean potential to move. The additional net flux is exactly zero.',
    monopole:'Holding both boundary potentials fixed lets the supplied flux change. This is a change in boundary loading.',
    dipole:'Proof 29 applies a dipole to both boundaries. The induced quadrupole peaks near radius 1.56.',
    induced1:'The degree-two and degree-three perturbations interact. This coefficient multiplies their two input amplitudes.',
    cubic:'Averaging the quadrupole response over the three axis choices leaves a scalar and the degree-four pattern of the stellated octahedron.'
  }
  function curve(){
    const key=$('mode').value,i=+$('radius').value,v=F[key]||m[key],a=Math.min(...v),b=Math.max(...v),X=i=>70+745*i/700,Y=x=>155-132*(x-a)/(b-a)
    let s=''
    for(const y of [a,(a+b)/2,b]){
      s+='<path d="M70 '+Y(y)+'H815" stroke="#cadace"/><text x="60" y="'+(Y(y)+4)+'" text-anchor="end">'+(Math.abs(y)<1e-10?'0':y.toFixed(4))+'</text>'
    }
    for(let j=0;j<8;j++)s+='<text x="'+X(j*100)+'" y="181" text-anchor="middle">'+(j+1)+'</text>'
    $('curve').innerHTML='<g fill="#345459" font-size="14">'+s+'</g><polyline points="'+v.map((y,j)=>X(j)+','+Y(y)).join(' ')+'" fill="none" stroke="#087569" stroke-width="3"/><path d="M'+X(i)+' 10V155" stroke="#9b662c"/><circle cx="'+X(i)+'" cy="'+Y(v[i])+'" r="6" fill="#b45628"/>'
    $('read').textContent='r = '+F.radius[i].toFixed(2)+' · coefficient '+v[i].toFixed(7)
    $('flux').textContent=key==='monopole'?'Flux change +'+F.flux.toFixed(7)+' ε²':key==='fixed'?'Flux change 0':''
    $('desc').textContent=desc[key]
  }
  $('drive').innerHTML=o.lower.map((q,j)=>'<option value="'+j+'">'+q.r+'</option>').join('')
  function vote(){
    const i=+$('drive').value,q=o.lower[i],v=d.votes[i],x=q.r,b=2*x/(1+2*x+Math.sqrt(1+4*x))
    $('vote').innerHTML=row('Interior at local drive',b.toFixed(6))+row('Transduced interior',(b/(1-b+b*b)).toFixed(6))+row('Flywheel gain / 2',q.mu.toFixed(6))+row('Effective drive with feedback',v.effective.toFixed(6))+row('TetA with feedback',v.partition.toFixed(6))
  }
  $('speeds').innerHTML='<tr><th>Branch at μ = ½</th><th>Core power</th><th>Child speed</th></tr>'+[o.lower[3],o.upper].map((q,j)=>'<tr><td>'+(j?'Upper':'Lower')+'</td><td>'+(100*q.core).toFixed(3)+'%</td><td>'+q.detail.toFixed(4)+'</td></tr>').join('')
  $('floor').textContent=d.floor.toFixed(5)
  $('reset').onclick=()=>{$('time').value=0;$('drive').value=3;$('mode').value='fixed';$('radius').value=100;snapshot();vote();curve()}
  $('time').onchange=snapshot;$('drive').onchange=vote;$('mode').onchange=$('radius').oninput=curve
  $('reset').click()
})()
