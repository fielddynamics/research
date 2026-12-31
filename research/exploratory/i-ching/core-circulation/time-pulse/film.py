"""Draw the measured bond currents in axial projection, without a spiral guide."""
from pathlib import Path
import numpy as np, subprocess
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache
root=Path(__file__).resolve().parent
data=dict(np.load(root/'highres.npz'))
t,q,flow,w,side,full=[data[key] for key in ('time','q','rates','w','side','full')]
lo,hi=round(52.96*400),round(53.16*400)
teal='#60f2d2'; gold='#ffae67'; white='#f4f7ff'; grey='#a8bed5'; muted='#40516b'
@lru_cache(None)
def font(n,bold):
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf',2*n)
def render(i,phase):
    img=Image.new('RGB',(900,1140),'#08111f')
    draw=ImageDraw.Draw(img)
    def label(x,y,text,size,col=white,b=False,anchor='lm'):
        draw.text((2*x,2*y),text,fill=col,font=font(size,b),anchor=anchor)
    def seg(a,b,col,width):
        draw.line([tuple(2*np.array(a)),tuple(2*np.array(b))],fill=col,width=int(2*width))
    def dot(p,r,col):
        x,y=p
        draw.ellipse((2*(x-r),2*(y-r),2*(x+r),2*(y+r)),fill=col)
    label(18,23,'G F D    /    T I M E   F A C E     A 0 1 2',11,teal,True)
    label(432,23,'t = %.4f'%t[i],14,white,False,'rm')
    label(18,55,'Rotation from a single pulse',23,white,True)
    label(18,81,'Axial view   ·   Real input   ·   Zero initial current',13,grey)
    center=np.array([225,251])
    theta=np.arange(6)*np.pi/3
    vec=np.stack([np.cos(theta),-np.sin(theta)],axis=1)
    xy=center+139*vec
    currents=[(q[i].conj()*np.roll(q[i],-s)).imag for s in [1,2]]
    for a in range(3):
        seg(xy[a],xy[a+3],'#15253a',1)
    for s in [2,1]:
        for a,J in enumerate(currents[s-1]):
            start=xy[a];end=xy[(a+s)%6]
            if J<0:start,end=end,start
            col=teal if J>0 else gold
            if abs(J)<1e-9:col=muted
            seg(start,end,col,1.2+3*np.sqrt(abs(J)/.012))
            b=(end-start)/np.linalg.norm(end-start)
            tip=start+.5*(end-start)+6*b
            d=np.array([-b[1],b[0]])*5
            draw.polygon([tuple(2*p) for p in [tip,tip-11*b+d,tip-11*b-d]],fill=col)
            dot(start+(.09+.82*phase)*(end-start),2.3,white)
    for k,name in enumerate(['+X','−Z','+Y','−X','+Z','−Y']):
        dot(xy[k],9,'#101c33')
        dot(xy[k],7,'#bbabff')
        dot(xy[k],3,white)
        label(*(center+164*vec[k]),name,13,white,True,'mm')
    count=sum(int(np.sum(J>1e-9)) for J in currents)
    label(18,420,f'{count} / 12 counterclockwise',14,teal,True)
    label(431,420,f'{12-count} clockwise',14,gold,True,'rm')
    label(18,448,'Phase winding',13,grey)
    label(430,448,'Ring %+d    Upper %+d    Lower %+d'%tuple(np.rint([w[i],*side[i]]).astype(int)),13,white,True,'rm')
    def X(k):return 20+410*(k-lo)/(hi-lo)
    seg([20,476],[430,476],muted,5)
    inds=np.where(full[lo:hi+1])[0]+lo
    seg([X(inds[0]),476],[X(inds[-1]),476],teal,5)
    dot([X(i),476],5.5,white)
    label(18,500,'52.96',12,grey)
    label(225,500,'All three loops align',13,teal,True,'mm')
    label(432,500,'53.16',12,grey,False,'rm')
    label(18,538,'A into core  %+.5f'%flow[i,0],14,white)
    label(432,538,'Core to B  %+.5f'%(-flow[i,1]),14,white,False,'rm')
    return img
render(21220,.26).save(root/'snapshot.png')
with subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','900x1140','-framerate','24','-i','-','-an','-c:v','libx264','-threads','4','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',str(root/'TIME-pulse.mp4')],stdin=subprocess.PIPE) as enc:
    for n in range((hi-lo+1)*3):
        enc.stdin.write(render(lo+n//3,(n%24)/24).tobytes())
assert enc.returncode==0
