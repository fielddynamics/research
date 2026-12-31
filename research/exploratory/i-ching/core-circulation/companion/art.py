"""Vector artwork for the 6 by 9 inch companion. Run in this directory."""
import csv,os
from pathlib import Path
root=Path(os.environ.get('ICHING_ROOT','../..')).resolve()
experiment=root/'core-circulation/time-pulse'
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from itertools import combinations
import numpy as np,sys,json
from math import *
sys.path.insert(0,str(root/'gfd-engine'))
from reference.gfd64.model import tiles,chi
sys.path.insert(0,str(root/'scripts'))
from illustrate_readme import V, axes, EDGES, EYE, HIDDEN, SIDE, cabinet, TIME_VIEW, project

data=np.load(experiment/'highres.npz')
for face,font in [('s','Sans'),('b','Sans-Bold'),('m','SansMono')]:
 pdfmetrics.registerFont(TTFont(face,'/usr/share/fonts/truetype/dejavu/DejaVu'+font+'.ttf'))
ink='#152f46';soft='#496473';teal='#006a66';blue='#1555ac';gold='#ab4512';orange='#c75717';sky='#dcebff';ice='#ebf4ff';peach='#ffebd9';sea='#d5f2eb';gray='#9eb7ce';white='#ffffff'
def start(name,h,w=324):
 global c
 c=canvas.Canvas('art/'+name+'.pdf',pagesize=(w,h),invariant=1);c.setTitle(name);c.setLineJoin(1);c.setLineCap(1)
def save():c.save()
def txt(x,y,t,size=9,col=ink,f='s',al='c'):
 c.setFillColor(HexColor(col));c.setFont(f,size);getattr(c,{'c':'drawCentredString','l':'drawString','r':'drawRightString'}[al])(x,y,str(t))
def path(pts,col=ink,lw=.75,fill=None,close=False,dash=None):
 c.setStrokeColor(HexColor(col));c.setLineWidth(lw);c.setDash(dash or [])
 if fill:c.setFillColor(HexColor(fill) if isinstance(fill,str) else fill)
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
def panel(x,y,w,h,color):
 c.setFillColor(HexColor(color))
 c.roundRect(x,y,w,h,4,stroke=0,fill=1)

def trig(x,y,label,col,scale=1):
 c.saveState()
 c.setLineCap(0)
 for j,bit in enumerate(label):
  for lo,hi in ([(-12,-2.4),(2.4,12)] if bit=='0' else [(-12,12)]):
   line((x+lo*scale,y+(j-1)*5*scale),(x+hi*scale,y+(j-1)*5*scale),col,2.7*scale)
 c.restoreState()

def fill_face(p,color,alpha=1):
 c.saveState()
 color=HexColor(color);color.alpha=float(alpha)
 path(p,ink,0,color,True)
 c.restoreState()

def circled(pt):
 dot(pt,ink,6.2,white,.9)
 dot(pt,teal,4)

def octa(q,hidden=True):
 for ids in combinations(range(6),3):
  if any(axes[i]@axes[j]==-1 for i,j in combinations(ids,2)):
   continue
  depth=axes[list(ids)].sum(axis=0)@EYE
  if depth>0:
   shade='#67b9ac' if depth<.6 else ('#94d7ca' if depth<1.4 else sea)
   path(q[list(ids)],teal,1.25,shade,True)
 back=int(np.argmin(axes@EYE))
 if hidden:
  for i,pt in enumerate(q):
   if axes[i]@axes[back]==0:
    line(q[back],pt,'#468d89',.8,dash=[2,2.5])
 for i,pt in enumerate(q):
  if hidden or i!=back:
   dot(pt,teal,2.65,white if i==back else teal)

def view(x,y,side,points):
 return (cabinet(points,0)-[320,0])*[side/SIDE,-side/SIDE]+[x,y]

def draw_cube(x,y,side,groups):
 p=view(x,y,side,V)
 both=len(groups)==2
 for face,tint in [([0,1,3,2],'#edf3f6'),([2,3,7,6],'#dce6eb'),([0,2,6,4],white)]:
  fill_face(p[face],tint)
 for i,j in EDGES:
  if HIDDEN in (i,j):
   line(p[i],p[j],'#738797',1,dash=[3,3])
 for group in groups:
  color=(blue,gold)[group]
  ids=[i for i in range(8) if bin(i).count('1')%2==group]
  for i in ids:
   depth=-V[i]@EYE
   if depth>0:
    fill_face(p[[k for k in ids if k!=i]],color,.06 if both else .10+.155*depth)
  for i,j in combinations(ids,2):
   visible=any(V[k]@EYE<0 for k in ids if k not in (i,j))
   line(p[i],p[j],color,1.35 if both else 1.85,dash=None if visible or both else [4,3])
 if both:
  q=view(x,y,side,axes)
  for a,pt in zip(axes,q):
   for parity in (0,1):
    pair=[i for i in range(8) if a@V[i]==1 and bin(i).count('1')%2==parity]
    assert len(pair)==2 and np.allclose(p[pair].mean(axis=0),pt)
  octa(q)
  line(p[0],p[7],white,2.5)
  line(p[0],p[7],ink,1.15,dash=[4,3])
  dot((x,y),ink,3,white,1.3)
  circled(q[4])
 for i,j in EDGES:
  if HIDDEN not in (i,j):
   line(p[i],p[j],soft,1.45 if i%2==j%2==0 else 1.05)
 for i,pt in enumerate(p):
  k=bin(i).count('1')%2
  if k in groups:
   tetmark(pt,k,4 if both else 3.1)
  else:
   dot(pt,soft,1.8,white,.85)
 return p

# Figure 1. Follow the same front diagonal through all three views.
start('solid',367)
p=draw_cube(162,249,171,(0,1))
for n,x,y,name in [(0,34,334,'Earth'),(7,290,163,'Heaven')]:
 txt(x,y,name,11,(blue,gold)[n==7],'b')
 txt(x,y-14,f'{n:03b}',10,(blue,gold)[n==7],'m')
for x,title,k in [(48,'TetA',0),(129,'TetB',1),(213,'Core',2)]:
 if k<2: tetmark((x,124),k,3.6)
 else: dot((x,124),teal,3.3)
 txt(x+10,120.5,title,10,(blue,gold,teal)[k],'b','l')
line((12,108),(312,108),gray,.55)
square=np.array([[48,91],[116,91],[116,23],[48,23]])
path(square,soft,1.18,close=True)
for i in range(2):line(square[i],square[i+2],(blue,gold)[i],1.65)
for i,pt in enumerate(square):tetmark(pt,i%2,2.65)
circled(square.mean(axis=0))
small=view(242,57,74,axes)
octa(small)
circled(small[4])
txt(82,3,'Front square',10,ink,'b')
txt(242,3,'Shared octahedron',10,ink,'b')
save()

start('two',165)
for k,x in enumerate([78,246]):
 p=draw_cube(x,92,85,(k,))
 for i,(dx,dy) in enumerate([(-2,8),(-20,5),(23,-3),(0,9),(0,-15),(-24,0),(0,-15),(3,-16)]):
  if bin(i).count('1')%2==k:
   txt(*(p[i]+[dx,dy]),f'{i:03b}',9.3,(blue,gold)[k],'m')
 txt(x,3,['TetA    xyz = +1','TetB    xyz = −1'][k],10,(blue,gold)[k],'b')
save()

labels=['100','110','010','011','001','101']
names=['Thunder','Lake','Water','Wind','Mountain','Fire']
start('trigrams',162)
for k in (0,2):panel(4+80*k,5,76,154,'#eff4f6')
for row,vals in enumerate([['000','011','101','110'],['111','100','010','001']]):
 for k,b in enumerate(vals):
  x=42+k*80;y=139-row*79;col=(blue,gold)[row]
  trig(x,y,b,col,1.65)
  txt(x,y-26,'Earth' if b=='000' else 'Heaven' if b=='111' else names[labels.index(b)],9.9,ink,'b')
  txt(x,y-41,b,10,col,'m')
line((6,82),(318,82),gray,.65)
save()

# The print and README diagrams share the same view from Earth.
unit=axes@TIME_VIEW.T*[1,-1]/sqrt(2/3)
assert np.allclose(unit[3],[1,0])
def axial(x,y,r):
 return [x,y]+unit*r

start('complement',199)
P=reg(162,100,64)
Q=axial(162,100,32)
path(Q,teal,1,sea,True)
for j in range(3):line(P[j],P[j+3],soft,.78,dash=[2,3])
path(P,teal,1.45,close=True)
for i,a in enumerate(P):
 tetmark(a,i%2==0,3)
 dot(Q[i],teal,2)
 x,y=a+((a-[162,100])*[.79,.37])
 trig(x,y+6,labels[i],gold if i%2==0 else blue,1.14)
 txt(x,y-13,names[i]+' '+labels[i],9.2,ink,'b')
dot((162,100),ink,3.2,white)
save()

def face(x,y,w,kind):
 # The same triangular mesh as the simulator, with tip 1 uppermost.
 A=np.array([[.5,sqrt(3)/2],[0,0],[1,0]])
 base=[x-w/2,y]
 for i in range(16):
  f,u=divmod(i,4)
  p=(np.array(tiles[i])/4+1)/2@A*w+base
  if kind=='level':
   fill={6:blue,7:gold}.get(i,[sea,white,white,white][f])
  elif kind=='anti':
   fill=teal if (f==0)^(u==0) else '#f4f7f9'
  else:
   fill=blue if chi[i]==-1 else gold if chi[i]==1 else '#f4f7f9'
  path(p,soft,.54,fill,True)
  if kind=='level' and i in [6,7]:
   txt(*[p.mean(axis=0)[0],p.mean(axis=0)[1]-2.4],u,7.5,white,'b')
  if kind!='level':
   a,b=p.mean(axis=0)
   txt(a,b-(3 if w<180 else 3.8),str(f)+str(u),8.7 if w<180 else 11,
       white if fill in (teal,blue,gold) else ink,'b')
 if kind=='level':
  tips=A*w+base
  path(tips,ink,1,close=True)
  path((tips+np.roll(tips,1,axis=0))/2,teal,1.35,close=True)
 if kind=='pulse':
  for j,off in enumerate([(0,6),(-11,-3),(11,-3)]):
   txt(*(A[j]*w+base+off),j+1,10,soft,'b')

start('split',134)
for i,title in enumerate(['1 face','4 channels','16 tiles']):
 x=48+114*i
 if i==2:face(x,30,88,'level')
 else:
  p=np.array([[x,30+44*sqrt(3)],[x-44,30],[x+44,30]])
  path(p,ink,1,white,True)
  if i:path((p+np.roll(p,1,axis=0))/2,teal,1.35,sea,True)
 txt(x,7,title,10.2,ink,'b')
 if i==0:
  for j,(xx,yy) in enumerate([(x,113),(x-43,19),(x+43,19)]):txt(xx,yy,j+1,9,ink,'b')
 if i==1:
  for j,(xx,yy) in enumerate([(x,53),(x,77),(x-22,40),(x+22,40)]):txt(xx,yy,j,10,teal if j==0 else ink,'b')
 if i==2:txt(x,114,'Channel 1',9,ink,'b')
 if i<2:arrow([x+45,61],[x+69,61],teal,1.4,.82,7)
save()

start('orbit',140)
for k,(x,arr,title,col) in enumerate([(79,['012','031','023'],'First orbit',blue),(245,['013','032','021'],'Reflected orbit',gold)]):
 p=reg(x,68,51,3,pi/2)

 for j,z in enumerate(p):
  b=p[(j+1)%3]
  arrow(.76*z+.24*b,.76*b+.24*z,col,1.6,.57,7)
  panel(z[0]-18,z[1]-10,36,21,sky if k==0 else peach)
  txt(z[0],z[1]-3.5,arr[j],11,col,'b')
 txt(x,6,title,10,ink,'b')
line((162,27),(162,132),gray,.95,dash=[3,3])
save()

start('pascal',158)
for n in range(8):
 for j in range(n+1):
  m=comb(n,j);x=77+(j-n/2)*19;y=145-16.1*n
  dot((x,y),teal if m%2 else gray,8,teal if m%2 else ice,.5)
  txt(x,y-2.85,m,8.1,white if m%2 else ink,'b')
line((163,8),(163,151),gray,.7)
for k in range(4):
 x=219+k*29
 txt(x,140,k,9,ink,'b')
for r,(wt,dest) in enumerate([(4,0),(2,1),(1,2)]):
 y=115-23*r
 txt(185,y,wt,10,teal,'b')
 for k in range(4):
  x=219+k*29
  if k==dest:panel(x-11,y-5,22,18,sky)
  txt(x,y,wt if k==dest else '·',10.4,blue if k==dest else soft,'b')
line((201,57),(320,57),soft,.85)
for j,a in enumerate([4,2,1,0]):txt(219+29*j,40,a,10,ink,'b')
txt(185,140,'Bit',9,soft,'b')
txt(77,6,'Two choices per bit',9.7,ink,'b')
txt(245,6,'Four choices per bit',9.7,ink,'b')
save()

start('sixes',160)
for x,k,title in [(81,'anti','Opposite pointing'),(243,'signed','Signed shell')]:
 face(x,27,147,k)
 txt(x,6,title,9.8,ink,'b')
save()

with open(experiment/'summary.csv') as stream:
 survey=list(csv.DictReader(stream))[:16]
for i,r in enumerate(survey):
 assert r['launch']==f'A0{i//4}{i%4}'
 assert np.isclose(float(r['signed_peak']),-.016599934*chi[i],rtol=0,atol=1e-9)
start('map',233)
face(162,36,204,'pulse')
for x,caption,color in [(18,'Positive',blue),(119,'Negative',gold),(224,'Unresolved',soft)]:
 panel(x,6,10,10,color if color!=soft else '#dce6eb')
 txt(x+16,7,caption,9.4,color,'b','l')
save()

axis_names=['+x','−z','+y','−x','+z','−y']
def marker(z,i):
 dot(z,ink,3,white if i%2 else ink,1.15)

def side(x,y,r,arrows=False):
 p=project(axes,0,0,r,pi/6,.28)*[1,-1]+[x,y]
 assert np.all(axes.sum(axis=1)==[1,-1,1,-1,1,-1])
 for i in range(6):
  line(p[i],p[(i+1)%6],teal if arrows else '#7795a4',1.25 if arrows else 1,
       dash=None if arrows else [3,2.5])
 for k in [0,1]:
  path(p[k::2],soft if arrows else teal,1.05,sea if k==0 else '#edf2f5',True)
 for i,pt in enumerate(p):marker(pt,i)
 return p

def label_axes(p,x,y,offset):
 for i,z in enumerate(p):
  pos=z+offset*(z-[x,y])/np.linalg.norm(z-[x,y])
  txt(*(pos-[0,3.2]),axis_names[i],9.4,ink,'b')

start('project',171)
p=side(78,94,73,True)
for i,pt in enumerate(p):
 dx,dy=[(0,7),(0,-16),(0,7),(0,-14),(0,10),(0,-14)][i]
 txt(*(pt+[dx,dy]),axis_names[i],9.3,ink,'b')
q=axial(243,94,57)
for i,z in enumerate(q):line(z,q[(i+2)%6],soft,.95)
path(q,teal,1.7,close=True)
for i,z in enumerate(q):marker(z,i)
label_axes(q,243,94,14)
txt(78,6,'Side view',10,ink,'b')
txt(243,6,'View from Earth',10,ink,'b')
save()

start('phase',139)
for i,th in enumerate([0,pi/2,pi]):
 x=55+i*107;y=87
 dot((x,y),gray,37,white,.9)
 line((x-39,y),(x+39,y),gray,.55)
 line((x,y-39),(x,y+39),gray,.55)
 # Two unit phasors have the same length. Give the coincident pair
 # a small vertical offset so neither hand hides the other.
 dy=2.8 if i==0 else 0
 arrow([x,y-dy],[x+32,y-dy],blue,1.85,.89,6.4)
 arrow([x,y+dy],[x+32*cos(th),y+dy+32*sin(th)],gold,1.85,.89,6.4)
 dot((x,y),ink,2.35)
 txt(x,27,['In step','Quarter turn','Half turn'][i],9.8,ink,'b')
 txt(x,10,['J = 0','J = 1','J = 0'][i],10,teal,'b')
save()

z=data['q']
values=np.column_stack([(z.conj()*np.roll(z,-s,axis=1)).imag for s in (1,2)])
M=values.sum(axis=1)/sqrt(3)
np.testing.assert_allclose(M,data['m'],atol=1e-12,rtol=0)
def index(t):
 i=round(400*t)
 assert abs(data['time'][i]-t)<1e-10
 return i

peak,first,second=map(index,(.58,53.05,76.18))
assert (values[peak]<0).sum()==5 and np.all(values[[first,second]]>0)
scale=np.max(np.abs(values[[peak,first,second]]))

def ringdraw(x,y,r,j,strength=False):
 p=axial(x,y,r)
 for k,current in enumerate(j):
  a,b=p[k%6],p[(k+1+k//6)%6]
  if current<0:a,b=b,a
  width=.85+2*sqrt(abs(current)/scale) if strength else 1.45
  arrow(a,b,teal if current>0 else gold,width,.5,9 if r>75 else 8.3)
 for i,pt in enumerate(p):marker(pt,i)
 return p

start('modes',159)
for i,m in enumerate([2,1]):
 x=80+i*164
 wave=np.exp(1j*m*pi*np.arange(6)/3)/sqrt(6)
 j=np.concatenate([(wave.conj()*np.roll(wave,-s)).imag for s in [1,2]])
 assert abs(j.sum()/sqrt(3)-i)<1e-12
 ringdraw(x,95,60,j)
 txt(x,19,['m = 2     M = 0','m = 1     M = 1'][i],10.5,ink,'b')
save()

start('first',159)
for i,n in enumerate([peak,first]):
 x=80+i*164
 ringdraw(x,86,60,values[n],True)
 txt(x,145,f"t = {data['time'][n]:.2f}",10.5,ink,'b')
 txt(x,9,['5 oppose the turn','All 12 agree'][i],10,[gold,teal][i],'b')
save()

start('pulse',216)
p=ringdraw(162,110,94,values[first],True)
label_axes(p,162,110,17)
save()

start('wind',176)
ph=np.angle(z[first])
assert np.isclose(np.degrees(ph[1]-ph[0]),7.5,atol=.01)
p=axial(79,97,57)
for i,a in enumerate(p):
 arrow(a,p[(i+1)%6],teal,1.45,.52,7)
 txt(*(a+unit[i]*14-[0,3.5]),i,10,ink,'b')
for i,a in enumerate(p):marker(a,i)
centre=np.array([241,97])
dot(centre,gray,54,white,.9)
for i,h in enumerate(ph):
 a=centre+54*np.array([cos(h),sin(h)])
 line(centre,a,blue if i>1 else gold,1.05)
 marker(a,i)
 angle=h+radians([-6,6,0,0,-3,3][i])
 end=centre+70*np.array([cos(angle),sin(angle)])
 txt(end[0],end[1]-3,i,10,ink if i>1 else gold,'b')
dot(centre,ink,1.6)
txt(79,6,'Sites on the rim',10,ink,'b')
txt(241,6,'Measured phases',10,ink,'b')
save()

start('exchange',178)
for x,n in [(81,first),(243,second)]:
 v=values[n,:6]
 net=v[1::2].sum()-v[::2].sum()
 txt(x,161,f"t = {data['time'][n]:.2f}",10.3,ink,'b')
 side(x,95,71)
 a,b=[x,83],[x,107]
 if net<0:a,b=b,a
 color=teal if net>0 else gold
 arrow(a,b,color,2.9,.8,10)
 txt(x,13,f'{net:+.6f}'.replace('-','−'),11,color,'b')
line((162,9),(162,169),gray,.55)
save()

start('hourglass',171)
side(80,94,77)
line([162,13],[162,162],gray,.65)
for h in np.linspace(-1,1,9):
 r=7+h*h*51
 y=94+60*h
 path([(243+r*cos(t),y+r*.14*sin(t)) for t in np.linspace(0,2*pi,90)],gray,.7)
for off in np.arange(3)*2*pi/3:
 pts=[]
 for h in np.linspace(-1,1,240):
  r=7+51*h*h
  pts.append([243+r*cos(off+h*5),94+60*h+r*.14*sin(off+h*5)])
 path(pts,gold,1.2,dash=[3,2])
txt(80,6,'Six measured sites',9.9,ink,'b')
txt(243,6,'Hypothetical flow',9.9,gold,'b')
save()

def graph(x,y,w,h,lim,t,ys,tickx,ty,box=None):
 a,b=lim
 def xx(z):return x+(z-t[0])*w/(t[-1]-t[0])
 def yy(z):return y+h*(z-a)/(b-a)
 if box:
  m,n=box
  fill_face([(xx(m),y),(xx(n),y),(xx(n),y+h),(xx(m),y+h)],'#c5eee4')
 for v in ty:
  line((x,yy(v)),(x+w,yy(v)),soft if v==0 else gray,.9 if v==0 else .55)
  txt(x-5,yy(v)-3,f'{v:g}'.replace('-','−'),8.9,soft,'s','r')
 for k in tickx:
  line((xx(k),y-1),(xx(k),y-4),soft,.75)
  txt(xx(k),y-15,f'{k:g}',9,soft)
 for vs,col,dash in ys:
  assert min(vs)>=a and max(vs)<=b
  path(list(zip(xx(t),yy(vs))),col,1.85,dash=dash)
 return xx,yy

start('mirror',173)
with open(experiment/'trajectory.csv') as stream:
 rows=list(csv.DictReader(stream))
traces=[]
for tag in ('A012','A013'):
 points=[(float(r['t']),float(r['axial'])) for r in rows if r['launch']==tag and float(r['t'])<=2]
 t,y=np.array(points).T
 assert np.allclose(t,np.arange(201)*.01) and t[np.argmax(abs(y))]==.58
 traces.append(y)
np.testing.assert_allclose(traces[0],-traces[1],atol=1e-12,rtol=0)
np.testing.assert_allclose(traces[0],M[:801:4],atol=1e-10,rtol=0)
xx,yy=graph(40,38,273,110,(-.019,.019),t,[(traces[0],blue,None),(traces[1],gold,[4,3])],[0,.5,1,1.5,2],[-.015,0,.015])
line([xx(.58),yy(-.0166)],[xx(.58),yy(.0166)],soft,.65,dash=[2,3])
for i,(name,color) in enumerate([('A012',blue),('A013',gold)]):
 pt=[xx(.58),yy(traces[i][58])]
 dot(pt,color,2.7)
 txt(pt[0]+17,pt[1]-3,name,10,color,'b','l')
txt(40,161,'Axial moment',10,ink,'b','l')
txt(xx(.58),151,'0.58',9,soft)
txt(174,5,'Model time',9.5,ink,'b')
save()

start('events',166)
windows=np.split(np.flatnonzero(data['full']),np.flatnonzero(np.diff(np.flatnonzero(data['full']))>1)+1)
assert [len(group) for group in windows]==[28,17]
for i,(a,b) in enumerate([(52.97,53.14),(76.12,76.24)]):
 sl=slice(index(a),index(b)+1)
 v=values[sl].min(axis=1)*1000
 t=data['time'][sl]
 lo,hi=data['time'][windows[i][[0,-1]]]
 x=30+i*162
 graph(x,39,118,98,(-1.16,.45),t,[(v,teal,None)],
       [[52.98,53.05,53.13],[76.13,76.18,76.23]][i],[-1,-.5,0,.3],(lo,hi))
 txt(x+61,149,f'{len(windows[i])} samples',10,ink,'b')
txt(162,5,'Model time',9.5,ink,'b')
save()

# Corresponding heights in the lower and upper trigrams.
start('cauldron',109)
panel(1,4,81,101,'#eff4f6')
for y,code in [(43,'011'),(73,'101')]:trig(41,y,code,blue,1.57)
txt(41,12,'Cauldron',10,ink,'b')
for k,label in enumerate(['Bottom','Middle','Top']):
 x=199+49*k
 panel(x-21,7,42,78,[ice,sea,ice][k])
 txt(x,91,label,9,soft,'b')
 for j,n in enumerate(['011'[k],'101'[k],k+1]):
  txt(x,68-25*j,n,12,ink if j<2 else teal,'b')
for j,v in enumerate(['Wind   a','Fire     b','2a + b']):txt(103,68-j*25,v,10.5,ink if j<2 else teal,'b','l')
line((103,34),(318,34),soft,.7)
save()

# Leading term only. Arrows denote dependencies, not measured current.
start('transfer',123)
for x,y,t in [(33,106,'Launch'),(149,106,'First step'),(284,106,'Second step')]:
 txt(x,y,t,9.8,soft,'b')
for h,name,pale,col in [(80,'A003',sky,blue),(34,'B112',peach,gold)]:
 arrow([58,57],[120,h],col,1.4,.82,6)
 arrow([178,h],[247,57],teal,1.4,.84,6)
 panel(120,h-12,58,24,pale)
 txt(149,h-3.5,name,11,col,'b')
 txt(86,h+(1 if h==80 else -7),'−2',10,col,'b')
panel(4,45,56,24,sky)
txt(32,53.5,'A012',11,blue,'b')
panel(248,37,72,40,sea)
txt(284,60,'Core read',10,teal,'b')
txt(284,45,'B',11,teal,'b')
for x,t in [(32,'1'),(149,'2i t'),(284,'Order t²')]:txt(x,5,t,10,ink,'b')
save()

# The closing illustration gets both moments from the launch record.
start('return',172)
txt(162,156,'A single tile on the TIME face',10.6,ink,'b')
line((162,38),(162,141),gray,1,dash=[3,3])
for idx,x,tx,col in [(6,100,24,blue),(7,224,300,gold)]:
 r=survey[idx]
 assert float(r['t_peak'])==.58
 f,ch,u=(0,1,idx%4)
 w=(ch,u,f^ch^u)
 a=''.join(str(v>>1) for v in w)
 b=''.join(str(v&1) for v in w)
 assert a=='011' and b==('101' if idx==6 else '110')
 trig(tx,99,b,col,1.36)
 trig(tx,73,a,col,1.36)
 tri=np.array([[.5,sqrt(3)/2],[0,0],[1,0]])
 for j in range(16):
  p=(np.array(tiles[j])/4+1)/2@tri*106+[x-53,43]
  path(p,soft,.6,col if j==idx else ('#e7f1f5' if j<4 else white),True)
 path(tri*106+[x-53,43],ink,1,close=True)
 txt(x,25,r['launch'],10,col,'b')
 txt(x,8,('%+.6f'%float(r['signed_peak'])).replace('-','−'),11.5,col,'m')
save()
