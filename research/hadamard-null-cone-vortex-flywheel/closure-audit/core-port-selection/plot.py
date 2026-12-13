"""Draw the cube, the two tetrahedra and the signed edge reads from exact coordinates."""
from itertools import combinations
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from verify import S,F,edges,read,e,sp

navy='#172f46'
muted='#4c647a'
teal='#007b70'
rust='#c35832'
blue='#4466b0'
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42,'text.color':navy})
fig=plt.figure(figsize=(10,11.7))
def text(x,y,s,size=11,c=navy,b=False):
    fig.text(x,y,s,fontsize=size,color=c,weight='bold' if b else 'normal',va='center')
def arr(v):
    return np.array([list(x) for x in v],float)
az,el=np.deg2rad([32,24])
rot=np.array([[-np.sin(az),np.cos(az),0],
    [-np.sin(el)*np.cos(az),-np.sin(el)*np.sin(az),np.cos(el)],
    [np.cos(el)*np.cos(az),np.cos(el)*np.sin(az),np.sin(el)]])
f=arr(F)@rot.T
a=arr(S)@rot.T
q=read(e[0]+sp.I*e[1])
def frame(cx,cy,w,r):
    ax=fig.add_axes([cx-w/2,cy-w/2/1.17,w,w/1.17])
    ax.set(xlim=(-r,r),ylim=(-r,r),aspect='equal')
    ax.set_axis_off()
    return ax
def segment(ax,v,w,c,l,alpha=1,z=1):
    ax.plot([v[0],w[0]],[v[1],w[1]],c=c,lw=l,alpha=alpha,solid_capstyle='round',zorder=z)
def cube(ax):
    both=np.vstack([a,-a])
    for v,w in combinations(both,2):
        if abs(np.linalg.norm(v-w)-2.)<1.e-8: segment(ax,v,w,'#aab9c5',1)
    for family,col in [(a,teal),(-a,rust)]:
        for v,w in combinations(family,2):segment(ax,v,w,col,1.75,.77)
        ax.scatter(*family[:,:2].T,s=40,c=col,zorder=4)
    for v in both:
        verts=f[f@v>.99,:2]
        ax.add_patch(Polygon(verts,facecolor='#bed2e2',alpha=.45,edgecolor='none'))
    for i,j in edges.values():segment(ax,f[i],f[j],navy,1.25,.95,z=3)
def core(ax,sign):
    for key,(i,j) in sorted(edges.items(),key=lambda item:sum(f[k,2] for k in item[1])):
        c={2:teal,-2:rust,0:blue}[int(sign*q[key])]
        segment(ax,f[i],f[j],'white',6)
        segment(ax,f[i],f[j],c,3.6)
    for i,(x,y,_) in enumerate(f):
        ax.scatter(x,y,c=navy,s=42,zorder=4)
        name=('+' if i%2==0 else '−')+'xyz'[i//2]
        ax.text(1.20*x,1.18*y,name,ha='center',va='center',weight='bold',size=10,
                bbox=dict(fc='white',ec='none',pad=.55))
    ax.scatter(0,0,c=navy,marker='+',s=62,zorder=6)

text(.068,.951,'FIELD DYNAMICS      /      ONE FIELD                                          CORE GEOMETRY     01',10,teal,True)
text(.065,.902,'Four directions inside one field',27,navy,True)
text(.068,.855,'The two tetrahedra meet in an octahedron. A winding about the z axis sorts its twelve',11.7)
text(.068,.833,'edge labels into three groups. Each group records a different current measurement.',11.7)
cube(frame(.268,.648,.415,1.76))
text(.544,.753,'One cube, one Field Origin',14,navy,True)
for k,(color,s) in enumerate([(teal,'Four TetA corners'),(rust,'Four TetB corners'),(navy,'Six vertices of the common core')]):
    text(.545,.712-k*.033,'●',13,color)
    text(.57,.712-k*.033,s,10.7)
text(.544,.593,'The four positive labels visit every TetA',10.7)
text(.544,.569,'and TetB corner once. After the pulse,',10.7)
text(.544,.545,'the positive pairing is the inverse cycle.',10.7)
text(.068,.446,'Before the pulse',14,navy,True)
text(.537,.446,'After the pulse',14,navy,True)
core(frame(.273,.306,.30,1.29),1)
core(frame(.735,.306,.30,1.29),-1)
for x,c,s in [(.07,teal,'4 positive reads'),(.334,rust,'4 negative reads'),(.60,blue,'4 zero reads with core current')]:
    text(x,.164,'●',13,c)
    text(x+.025,.164,s,10)
text(.068,.112,'The green and orange signs come from summing two corner bonds. Blue marks the equatorial',10.4,muted)
text(.068,.091,'edges carrying current along the core. The pulse changes the relative phase of corners and core.',10.4,muted)
text(.068,.052,'The sign exchange is exact in the driven model. A physical port switch remains to be derived.',10.6,navy,True)
for extension in ('png','pdf'):
    fig.savefig('core-ports.'+extension,dpi=180)
