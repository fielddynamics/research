"""Optional silent MP4 of the measured TIME loops. Requires Playwright and ffmpeg."""
import base64
import os
from pathlib import Path
import subprocess
from playwright.sync_api import sync_playwright

# Advance the viewer's native solver deterministically on a video clock.
script = """
  let video=document.createElement('canvas')
  video.width=1280;video.height=720
  const c=video.getContext('2d')
  function print(t,x,y,font,color='#f6f8f5'){
    c.fillStyle=color;c.font=font;c.fillText(t,x,y)
  }
  window.renderTick=i=>{
    const n=i<120?0:i<216?1:2,local=i-[0,120,216][n]
    const title=['Persistent vortex','Reversed vortex','A single real pulse'][n]
    const time=n===2?7.4+local/480:local/48
    if(!local)select(['whirl','reverseWhirl','tile102'][n])
    if(!local)seek(time)
    else e.step(time-e.time)
    travel=i/24;draw()
    c.fillStyle='#091722';c.fillRect(0,0,1280,720)
    print('GFD   /   12      ·      TIME FACE      /      TET B',52,55,'600 20px monospace',cyan)
    print('0'+(n+1)+'   /   03',1090,55,'600 20px monospace',cyan)
    c.fillStyle='#305059';c.fillRect(52,77,1176,2)
    c.drawImage($('face'),0,95,705,576)
    const r=model.readLoop(e)
    print(title,731,175,'46px Georgia')
    print(['Three phases prepare the initial field.','Conjugation reverses all 12 currents.','Word 102 starts without a phase twist.'][n],731,224,'22px system-ui','#b7d2dc')
    const names=['Model time','Phase winding','Forward bonds','Loop current']
    const vals=[time.toFixed(3),$('wind').textContent,$('forward').textContent,r.current.toFixed(5)]
    for(let j=0;j<4;j++){
      print(names[j],731,302+j*52,'22px system-ui','#9fbeca')
      print(vals[j],1025,303+j*52,'bold 28px monospace')
    }
    const m=Math.max(Math.abs(r.min),Math.abs(r.max))
    c.fillStyle='#7999ab';c.fillRect(731,550,454,1)
    r.edges.forEach(({current:v},j)=>{
      c.fillStyle=v>=0?cyan:orange;c.fillRect(732+38*j,550,32,-64*v/m)
    })
    print('Relative currents on the twelve bonds',731,650,'20px system-ui','#a4bdc5')
    print('Forward',115,665,'bold 20px system-ui',cyan)
    print('Reverse',253,665,'bold 20px system-ui',orange)
    print('White hands show phase',385,665,'20px system-ui')
    c.fillStyle=cyan;c.fillRect(0,715,1280*(i+1)/384,5)
    return video.toDataURL('image/jpeg',.96).split(',')[1]
  }
"""
html=Path('GFD-Vortex.html').read_text()
assert html.count('  requestAnimationFrame(animate)\n})()')==1
html=html.replace('  requestAnimationFrame(animate)\n})()', script+'\n})()')
with sync_playwright() as w:
    b=w.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'))
    p=b.new_page()
    p.set_content(html)
    proc=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','image2pipe','-vcodec','mjpeg','-r','24',
                           '-i','pipe:0','-an','-vcodec','libx264','-crf','17','-preset','fast',
                           '-threads','3','-pix_fmt','yuv420p','-movflags','+faststart','GFD-TIME.mp4'],stdin=subprocess.PIPE)
    try:
        for i in range(384):
            proc.stdin.write(base64.b64decode(p.evaluate('(i)=>renderTick(i)',i)))
    finally:
        proc.stdin.close()
        b.close()
    assert proc.wait()==0
print('384 frames, 24 fps, three independent solver preparations')
