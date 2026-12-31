from pathlib import Path
from playwright.sync_api import sync_playwright
import subprocess,base64,sys
base=Path(__file__).resolve().parents[1]
html=(base/'GFD-Stellated-Core.html').read_text()
# Deterministic camera and a portrait canvas. Drawing and data come from the live lab.
html=html.replace("launch();document.body.classList.add('running');requestAnimationFrame(animate)","""launch();
const out=document.createElement('canvas');out.width=864;out.height=1152;
const pen=out.getContext('2d');pen.scale(2,2);
window.renderMovie=(i,poster=false)=>{
 const ease=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)};
 frame=Math.min(i,400); turn=i*.054;
 const guide=i>400, top=ease((i-112)/78)-ease((i-235)/77);
 yaw=(.32+1.95*ease(i/395))*(1-top);
 elev=.28+(Math.PI/2-.28)*top;
 if(guide){yaw=.32;elev=.28;frame=12;turn=i*.047}
 if(poster){yaw=.32;elev=.28;frame=12}
 $('spiral').checked=guide;
 draw();
 const C='#61e7ef',text='#f1f8ff',light='#a1b6d2',pink='#ff9fcc';
 const print=(t,x,y,style,col=text,align='left')=>{
  pen.font=style;pen.fillStyle=col;pen.textAlign=align;pen.fillText(t,x,y)
 };
 pen.fillStyle='#080f1b';pen.fillRect(0,0,432,576);
 const bg=pen.createRadialGradient(216,278,0,216,278,235);bg.addColorStop(0,'#132941');bg.addColorStop(1,'#080f1b');pen.fillStyle=bg;pen.fillRect(0,55,432,428);
 print('G F D     /     C O R E   L A B',18,24,'bold 11px monospace',C);
 print('Stellated octahedron',17,52,'bold 23px system-ui');
 print('t = '+(frame/40).toFixed(3),414,50,'14px monospace',light,'right');
 pen.drawImage($('art'),0,57,432,426);
 const s=samples[frame];
 pen.fillStyle='#20304a';pen.fillRect(17,482,398,1.8);
 pen.fillStyle=guide?pink:C;pen.fillRect(17,482,guide?398:398*frame/400,1.8);
 if(guide){
  print('Illustrative spiral overlay',18,510,'bold 17px system-ui',pink);
  print('Pink curves show the proposed geometry.',18,534,'14px system-ui',text);
  print('The measured currents are frozen at t = 0.300.',18,555,'13px system-ui',light)
 }else{
  print('Positive TIME companion',17,509,'bold 15px system-ui');
  print('Axial moment',414,506,'12px system-ui',light,'right');
  print(fmt(s.moment),414,530,'bold 19px monospace',C,'right');
  print('Prepared rotation  /  12 core bonds',17,529,'12px system-ui',light);
  print('A into core  '+fmt(s.values[3]),17,558,'13px monospace','#67e4f0');
  print('B into core  '+fmt(s.values[4]),414,558,'13px monospace','#ffc474','right')
 }
 return out.toDataURL(poster?'image/png':'image/jpeg',.958).split(',')[1]
}""")
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium')
    page=browser.new_page(viewport={'width':500,'height':790},device_scale_factor=2)
    page.on('pageerror',lambda error:print(error,flush=True))
    page.set_content(html)
    page.add_style_tag(content='#art{width:432px!important;height:426px!important}')
    for i,name in [(12,'GFD-Phone'),(420,'GFD-Guide')]:
        (base/(name+'.png')).write_bytes(base64.b64decode(page.evaluate(f'renderMovie({i},true)')))
    if '--stills' not in sys.argv:
        cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','image2pipe','-r','20','-c:v','mjpeg','-i','-','-an','-vcodec','libx264','-threads','4','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',str(base/'GFD-Core-Mobile.mp4')]
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as ff:
            for i in range(481):
                ff.stdin.write(base64.b64decode(page.evaluate('i=>renderMovie(i)',i)))
                if i%100==0:print(i,flush=True)
        assert ff.returncode==0
    browser.close()
