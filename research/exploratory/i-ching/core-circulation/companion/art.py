from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from itertools import combinations,product
import numpy as np,sys,json
from math import *
sys.path.insert(0,'../../gfd-engine')
from reference.gfd64.model import tiles,chi
data=np.load('../time-pulse/highres.npz')
for face,font in [('s','Sans'),('b','Sans-Bold'),('m','SansMono')]:
 pdfmetrics.registerFont(TTFont(face,'/usr/share/fonts/truetype/dejavu/DejaVu'+font+'.ttf'))
ink='#152f46';soft='#496473';teal='#006a66';blue='#1555ac';gold='#bd4e13';orange='#f28e42';sky='#dcebff';ice='#ebf4ff';peach='#ffebd9';sea='#d5f2eb';gray='#9eb7ce';white='#ffffff'
def start(name,h,w=324):
 global c
 c=canvas.Canvas('art/'+name+'.pdf',pagesize=(w,h));c.setTitle(name);c.setLineJoin(1);c.setLineCap(1)
def save():c.save()
def txt(x,y,t,size=9,col=ink,f='s',al='c'):
 c.setFillColor(HexColor(col));c.setFont(f,size);getattr(c,{'c':'drawCentredString','l':'drawString','r':'drawRightString'}[al])(x,y,str(t))
def path(pts,col=ink,lw=.75,fill=None,close=False,dash=None):
 c.setStrokeColor(HexColor(col));c.setLineWidth(lw);c.setDash(dash or [])
 if fill:c.setFillColor(HexColor(fill))
 p=c.beginPath();p.moveTo(*pts[0])
 for pt in pts[1:]:p.lineTo(*pt)
 if close:p.close()
 c.drawPath(p,stroke=lw!=0,fill=bool(fill));c.setDash([])
def line(a,b,*args,**kw):path([a,b],*args,**kw)
def dot(a,col=ink,r=2.4,bg=None,lw=1):
 c.setFillColor(HexColor(bg or col));c.setStrokeColor(HexColor(col));c.setLineWidth(lw);c.circle(*a,r,stroke=1,fill=1)
def arrow(a,b,col=teal,lw=1,where=.62,sz=5):
 a=np.array(a);b=np.array(b);line(a,b,col,lw);d=(b-a)/np.linalg.norm(b-a);w=np.array([-d[1],d[0]])
 p=a+(b-a)*where+d*sz*.5
 path([p,p-d*sz+w*sz*.48,p-d*sz-w*sz*.48],col,.45,col,True)
def reg(x,y,r,n=6,phase=0):
 a=np.arange(n)*2*pi/n+phase
 return np.array([x,y])+r*np.c_[np.cos(a),np.sin(a)]
def tetmark(a,b,r=2.6):dot(a,gold if b else blue,r,orange if b else white,1.15)
def trig(x,y,label,col,scale=1):
 for j,m in enumerate(label):
  for lo,hi in ([(-11,-2),(2,11)] if m=='0' else [(-11,11)]):
   line((x+lo*scale,y+(j-1)*5*scale),(x+hi*scale,y+(j-1)*5*scale),col,2.45*scale)
# Series emblem, original twelve triangular paths.
start('emblem',174,178)
with open('emblem.json') as source:
 for pts,fill in json.load(source):
  path(pts,white,1.03,fill,True)
save()
labels=['100','110','010','011','001','101'];names=['Thunder','Lake','Water','Wind','Mountain','Fire']
start('trigrams',164)
for row,vals in enumerate([['000','011','101','110'],['111','100','010','001']]):
 for k,b in enumerate(vals):
  x=42+k*80;y=126-row*80;col=(blue,gold)[row]
  trig(x,y,b,col,1.55);txt(x,y-27,'Earth' if b=='000' else 'Heaven' if b=='111' else names[labels.index(b)],9,ink,'b')
  txt(x,y-41,b,9.3,col,'m')
line((5,69),(319,69),gray,.5)
save()
v=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
v=np.r_[v,-v];axes=np.vstack((np.eye(3),-np.eye(3)))[[0,5,1,3,2,4]]
bits=['000','011','101','110','111','100','010','001']
def project(V,centre,r,az=.34,el=.34):
 a,b,d=V.T;x=(2*a-b-d)/sqrt(6);y=(b-d)/sqrt(2);z=(a+b+d)/sqrt(3)
 X=x*cos(az)-y*sin(az);Y=x*sin(az)+y*cos(az)
 return np.c_[X,z*cos(el)+Y*sin(el)]*r+centre
def pair(x,y,r,which='ab',cube=True,normal=True):
 p=project(v,[x,y],r);q=project(axes,[x,y],r)
 if cube:
  for i,j in combinations(range(8),2):
   if v[i]@v[j]==1:line(p[i],p[j],gray,.52)
 for s,col,fill in [('a',blue,sky),('b',gold,peach)]:
  if s not in which:continue
  k=0 if s=='a' else 4
  c.saveState();c.setFillAlpha(.18)
  for g in combinations(range(k,k+4),3):path(p[list(g)],col,0,fill,True)
  c.restoreState()
 for s,col,k in [('a',blue,0),('b',gold,4)]:
  if s in which:
   for i,j in combinations(range(k,k+4),2):line(p[i],p[j],col,.85)
 if 'o' in which:
  c.saveState();c.setFillAlpha(.78)
  for i in [0,1]:path(q[i::2],teal,.8,sea,True)
  c.restoreState()
  path(q,teal,1.4,close=True)
  for z in q:dot(z,teal,1.7)
 for i,pt in enumerate(p):
  if ('a' if i<4 else 'b') not in which:continue
  tetmark(pt,i>=4,2.5 if r>40 else 1.95)
  if normal:
   dx,dy=pt-[x,y];txt(pt[0]+np.sign(dx)*13,pt[1]+(7 if dy>0 else -12),bits[i],8.7,(blue if i<4 else gold),'m')
start('solid',341)
pair(162,173,88,'abo',False,False)
p=project(v,[162,173],88)
for i,z in enumerate(p):
 off=[(0,13),(18,-6),(-19,-4),(10,-14),(0,-18),(-18,1),(20,0),(12,9)][i]
 txt(*(z+off),bits[i],9.2,blue if i<4 else gold,'m')
line(p[0],p[4],soft,.68,dash=[3,3])
save()
start('two',155)
pair(78,86,34,'a');pair(246,86,34,'b')
txt(78,2,'TetA    xyz = +1',9.5,blue,'b');txt(246,2,'TetB    xyz = −1',9.5,gold,'b')
save()
start('project',170)
q=project(axes,[74,92],64,.25,.28);p=reg(247,91,55)
for Q in [q,p]:
 for k in range(6):line(Q[k],Q[(k+2)%6],gray,1)
 path(Q,teal,1.5,close=True)
 for k,z in enumerate(Q):dot(z,teal,2.7,white if k%2 else teal)
for i,a in enumerate(p):
 txt(*(a+(a-[247,91])*.26-[0,3]),['+x','−z','+y','−x','+z','−y'][i],9,ink,'b')
for i,a in enumerate(q):
 txt(*(a+[(-10,6),(13,0),(-10,5),(-11,-10),(-11,-7),(12,-6)][i]),['+x','−z','+y','−x','+z','−y'][i],8.4,soft,'b')
line((74,24),(74,157),soft,.68,dash=[3,2]);txt(74,4,'Two levels',9.5,ink,'b');txt(247,4,'Along [111]',9.5,ink,'b')
save()
start('complement',188)
P=reg(162,95,68)
for j in range(3):line(P[j],P[j+3],gray,1,dash=[2,2])
path(P,teal,1.25,close=True)
for i,a in enumerate(P):
 tetmark(a,i%2==0)
 x,y=a+((a-[162,95])*[.56,.35])
 trig(x,y+6,labels[i],gold if i%2==0 else blue,.85)
 txt(x,y-12,names[i]+' '+labels[i],8.3,ink,'b')
dot((162,95),teal,3)
save()
def face(x,y,w,kind):
 # Projection into the face plane, with tip 1 at the top.
 A=np.array([[0,0],[.5,sqrt(3)/2],[0,0],[1,0]])
 def pt(v):
  a=(np.array(v)/4+1)/2
  return a@A[1:]*w+[x-w/2,y]
 for i in range(16):
  f,u=divmod(i,4);p=np.array([pt(z) for z in tiles[i]])
  if kind=='level':fill=[sea,sky,peach,'#f1f4f8'][f]
  if kind=='anti':fill=peach if (f==0)^(u==0) else '#f4f8fb'
  if kind=='pulse':fill=sky if chi[i]==-1 else peach if chi[i]==1 else '#f4f8fb'
  path(p,soft,.68,fill,True)
  if kind!='level':
   a,b=p.mean(axis=0)
   txt(a,b-2.6,str(f)+str(u),8.1 if w<180 else 10,blue if fill==sky else gold if fill==peach else soft,'b')
 for j,off in zip([1,2,3],[(0,6),(-5,-10),(5,-10)]):
  txt(*(A[j]*w+[x-w/2,y]+off),j,8,ink,'b')
start('split',112)
for i in range(3):
 x=47+114*i
 if i==2:face(x,19,90,'level')
 else:
  p=np.array([[x,97],[x-45,19],[x+45,19]])
  path(p,blue,1,ice,True)
  if i:path((p+np.roll(p,1,axis=0))/2,teal,1,sea,True)
 txt(x,2,['1 face','4 channels','16 tiles'][i],9,ink,'b')
save()
start('map',215);face(162,17,212,'pulse');save()
start('sixes',164)
for x,k,title in [(81,'anti','Opposite pointing'),(243,'pulse','Signed shell')]:
 face(x,26,141,k);txt(x,1,title,9,ink,'b')
save()
start('pascal',128)
for n in range(8):
 for j in range(n+1):
  m=comb(n,j);x=66+(j-n/2)*15;y=119-15*n
  dot((x,y),teal if m%2 else sky,6.4,teal if m%2 else ice,.45)
  txt(x,y-2.35,m,6.7,white if m%2 else soft,'b')
txt(66,1,'Two choices per bit',8.7,ink,'b')
for r,(wt,dest) in enumerate([(4,0),(2,1),(1,2)]):
 y=96-23*r;txt(180,y,str(wt),9.2,teal,'b')
 for k in range(4):
  x=210+k*28
  if not r:txt(x,114,k,8,soft,'b')
  txt(x,y,wt if k==dest else '·',10.4,blue if k==dest else gray,'b')
line((195,38),(315,38),soft,.5)
for j,a in enumerate([4,2,1,0]):txt(210+28*j,24,a,9,ink,'b')
txt(245,1,'Four choices per bit',8.7,ink,'b')
save()
start('orbit',142)
for x,arr,title,col in [(78,['012','031','023'],'One cyclic order',blue),(246,['013','032','021'],'Its reflection',gold)]:
 p=reg(x,65,48,3,pi/2)
 for j,z in enumerate(p):
  z2=p[(j+1)%3];arrow(.78*z+.22*z2,.78*z2+.22*z,col,1.2,.63,6);txt(z[0],z[1]-3,arr[j],10,col,'b')
 txt(x,5,title,9.2,ink,'b')
txt(162,72,'mirror',8,soft)
line((143,65),(181,65),soft,.7,dash=[2,2])
save()
start('phase',133)
for i,th in enumerate([0,pi/2,pi]):
 x=53+i*109;y=78
 dot((x,y),gray,36,white,.6)
 line((x-39,y),(x+39,y),gray,.5);line((x,y-39),(x,y+39),gray,.5)
 arrow([x,y],[x+27,y],blue,1.6,.91)
 arrow([x,y],[x+36*cos(th),y+36*sin(th)],gold,1.4,.95)
 dot((x,y),ink,1.6)
 txt(x,21,['In step','Quarter turn','Half turn'][i],8.8,ink,'b')
 txt(x,6,['J = 0','J = 1','J = 0'][i],9,teal,'b')
save()
def ringdraw(x,y,r,z,col=teal,labels=False,two=True,strength=False):
 pts=reg(x,y,r);jj=[np.imag(z.conj()*np.roll(z,-s)) for s in [1,2]]
 m=max(np.max(abs(a)) for a in jj)
 for s in ([2,1] if two else [1]):
  for i,a in enumerate(pts):
   j=jj[s-1][i];b=pts[(i+s)%6];color=col if j>=0 else gold
   u,v=(a,b) if j>=0 else (b,a)
   if abs(j)<1e-11:line(a,b,gray,.5);continue
   arrow(u,v,color,(.7+1.8*sqrt(abs(j)/m)) if strength else (1.1 if s==2 else 1.4),.5,6.6 if r>68 else 5)
 for i,a in enumerate(pts):
  dot(a,ink,3.1 if r>60 else 2.45,white if i%2 else ink)
  if labels:txt(*(a+((a-[x,y])*.198)-[0,3]),['+x','−z','+y','−x','+z','−y'][i],9,ink,'b')
start('modes',141)
for j,m in enumerate([2,1]):
 x=79+j*166
 ringdraw(x,83,55,np.exp(1j*m*pi*np.arange(6)/3))
 txt(x,11,['m = 2     M = 0','m = 1     M = 1'][j],10,ink,'b')
save()
start('first',149)
for i,k in enumerate([232,21220]):
 x=79+i*166;ringdraw(x,88,59,data['q'][k],strength=True)
 txt(x,12,['t = 0.58','t = 53.05'][i],9.5,ink,'b')
save()
start('pulse',209)
ringdraw(162,105,89,data['q'][21220],labels=True,strength=True)
save()
start('wind',174)
ph=np.angle(data['q'][21220],deg=True)
p=reg(77,85,58)
for i,a in enumerate(p):
 b=p[(i+1)%6];arrow(a,b,teal,1.2);dot(a,ink,2.8);txt(*(a+(a-[77,85])*.25-[0,3]),i,8.5,ink,'b')
dot((246,85),gray,57,white,.65)
for i,h in enumerate(ph):
 a=np.array([246,85])+57*np.array([cos(radians(h)),sin(radians(h))])
 line((246,85),a,blue,.75)
 dot(a,blue,2.45,white)
 angle=h+[-5,5,0,0,-3,3][i]
 txt(246+70*cos(radians(angle)),82+70*sin(radians(angle)),i,8.3,ink,'b')
txt(77,2,'Order of sites',9,ink,'b');txt(246,2,'Phase at each site',9,ink,'b')
save()
def graph(x,y,w,h,lim,t,ys,tickx,ty,box=None):
 a,b=lim
 def xx(z):return x+(z-t[0])*w/(t[-1]-t[0])
 def yy(z):return y+h*(z-a)/(b-a)
 if box:
  for m,n in box:
   path([(xx(m),y),(xx(n),y),(xx(n),y+h),(xx(m),y+h)],sea,0,sea,True)
 for v in ty:
  line((x,yy(v)),(x+w,yy(v)),soft if v==0 else gray,.55 if v==0 else .25)
  txt(x-5,yy(v)-2.5,f'{v:g}'.replace('-','−'),7.5,soft,'s','r')
 for k in tickx:txt(xx(k),y-11,f'{k:g}',7.75,soft)
 for vs,col in ys:path(list(zip(xx(t),yy(vs))),col,1.12)
start('mirror',141)
t=data['time'][:801];m=data['m'][:801]
graph(37,20,276,98,(-.018,.018),t,[(m,blue),(-m,gold)],[0,.5,1,1.5,2],[-.015,0,.015])
txt(38,130,'Axial moment',8.7,ink,'b','l');txt(252,130,'A012',8.3,blue,'b');txt(294,130,'A013',8.3,gold,'b')
save()
start('events',171)
z=data['q'];values=np.c_[(z.conj()*np.roll(z,-1,axis=1)).imag,(z.conj()*np.roll(z,-2,axis=1)).imag]
for i,(a,b,lo,hi) in enumerate([(52.97,53.14,53.025,53.0925),(76.12,76.24,76.1575,76.1975)]):
 sl=slice(round(a*400),round(b*400)+1)
 v=values[sl].min(axis=1)*1000; t=data['time'][sl]
 x=31+i*163
 graph(x,34,119,107,[(-1.16,.45),(-.64,.19)][i],t,[(v,teal)],[[52.98,53.05,53.13],[76.13,76.18,76.23]][i],[[-1,-.5,0,.3],[-.6,-.3,0,.1]][i],[(lo,hi)])
 txt(x+60,153,['First interval','Second interval'][i],8.6,ink,'b')
txt(162,1,'Model time',8.3,soft)
save()
start('exchange',167)
for ix,(index,title) in enumerate([(21220,'t = 53.05'),(30472,'t = 76.18')]):
 x=81+ix*162
 v=values[index,:6]
 j=v[1::2].sum()-v[::2].sum()
 print(title,'waist',j,'rates',data['rates'][index])
 txt(x,153,title,9.6,ink,'b')
 for s in [0,1]:
  yy=[116,40][s];p=np.array([[x-47,yy-7],[x+47,yy-7],[x,yy+14]])
  path(p,teal,1.2,sea,True)
  for pt in p:dot(pt,ink,2.5,white if s else ink)
  txt(x,yy-4,['Upper','Lower'][s],7.7,ink,'b')
 for dx in [-38,-30,30,38]:line((x+dx,45),(x+dx,105),gray,.5,dash=[1,2])
 a=[x,60];b=[x,102]
 arrow(*( (a,b) if j>0 else (b,a) ),teal if j>0 else gold,2.4,.61,8)
 txt(x,6,('%+.6f'%j).replace('-','−'),9.2,teal if j>0 else gold,'b')
line((162,12),(162,148),gray,.4)
save()
start('hourglass',164)
q=project(axes,[75,90],66,.31,.14)
for i in range(6):
 for j in [1,2]:line(q[i],q[(i+j)%6],teal if j==2 else gray,1.1)
for j,pt in enumerate(q):dot(pt,teal,3.3,white if j%2 else teal)
txt(75,5,'Six measured sites',9,ink,'b')
x=239
for j in [-1,1]:
 for z in np.linspace(0,1,6):
  r=7+z*z*51;y=87+j*59*z
  path([(x+r*cos(t),y+r*.14*sin(t)) for t in np.linspace(0,2*pi,90)],gray,.54)
 for off in np.arange(3)*2*pi/3:
  a=np.linspace(0,1,170)
  path([(x+(7+z*z*51)*cos(off+z*5),87+j*59*z+(7+z*z*51)*.14*sin(off+z*5)) for z in a],gold,.9,dash=[3,2])
txt(x,5,'Proposed flow',9,ink,'b')
save()
