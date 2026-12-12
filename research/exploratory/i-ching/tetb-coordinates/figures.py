"""Create all four SVG figures from the checks in verify.py."""
from itertools import combinations, product
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, FancyBboxPatch
import numpy as np
from verify import (root, V, rows, banks, steps, links, J, B, matching, milestones)

plt.rcParams.update({"svg.hashsalt":"tetb-v1", "svg.fonttype":"none",
                     "font.family":"DejaVu Sans", "font.size":11})
ink,teal,rust,blue,gray,line = '#163349','#00695f','#b34313','#3859a0','#486172','#c6d6dc'
out = root/'figures'
out.mkdir(exist_ok=True)


def sheet(h):
    fig = plt.figure(figsize=(11,h/100))
    ax = fig.add_axes((0,0,1,1))
    ax.set(xlim=(0,1100),ylim=(h,0))
    ax.axis('off')
    return fig,ax


def label(x,y,msg,c=ink,size=11,ha='left',bold=False):
    ax.text(x,y,msg,ha=ha,va='center',fontsize=size,color=c,
            fontweight='bold' if bold else 'normal')


def save(name):
    path=out/(name+'.svg')
    fig.savefig(path, metadata={'Date':None})
    path.write_text(''.join(row.rstrip()+'\n' for row in path.read_text().splitlines()))
    plt.close(fig)


fig,ax=sheet(400)
corners=np.array(V,dtype=float)
up=np.array([1.,1.,1.])/np.sqrt(3)
right=np.array([1.,-.35,-.65])
right/=np.linalg.norm(right)
project=np.stack([right,-.95*up+.312*np.cross(up,right)],axis=1)
for depth in (1,2,3):
    x=185+365*(depth-1)
    prefix='301'[:depth]
    label(x,32,f'{4**depth} cells',teal,15,'center',True)
    def project_cell(p):
        return (p@project)*94+np.array([x,222])
    def mesh(p,color,width,fill=False):
        for a,b in combinations(p,2):
            ax.plot(*np.array([a,b]).T,lw=width,c=color,zorder=3 if fill else 1)
        if fill:
            for f in combinations(p,3):
                ax.add_patch(Polygon(f,fc='#f6a462',alpha=.46,zorder=2))
    mesh(project_cell(corners),'#b7c6cd',.65)
    cells={}
    for word in product(range(4),repeat=depth):
        center=sum(corners[d]/2**k for k,d in enumerate(word,1))
        cells[''.join(map(str,word))]=project_cell(center+corners/2**depth)
    for cell in cells.values():
        mesh(cell,'#54858b',.85)
    mesh(cells[prefix],rust,1.8,True)
    label(x,366,'Address   '+prefix,rust,13,'center',True)
save('recursion')

fig,ax=sheet(558)
label(40,34,'Lower trigram ↓      Upper trigram →',teal,13,bold=True)
palette={35:'#a03f16',51:'#075e5b',67:'#3a7b87',99:'#b5dbd5',147:'#e1e9ef'}
for i in range(8):
    label(44,117+54*i,str(i),gray,12,'center',True)
    label(96+64*i,72,str(i),gray,12,'center',True)
for r in rows:
    x,y=96+64*r['upper'],117+54*r['lower']
    k=r['r2_times_64']
    ax.add_patch(FancyBboxPatch((x-30,y-25),60,50,boxstyle='round,pad=0,rounding_size=5',
                                fc=palette[k],ec='none'))
    label(x,y,r['word'],'white' if k<99 else ink,12,'center',True)
label(632,72,'Radial shells',ink,16,bold=True)
for x,s in [(650,'64r²'),(785,'Cells'),(925,'Triples')]:
    label(x,133,s,gray,12,bold=True)
for i,k in enumerate(palette):
    y=180+i*49
    group=[r for r in rows if r['r2_times_64']==k]
    ax.scatter([630],[y],s=160,c=palette[k],edgecolors='#8da7af',linewidths=.5)
    label(658,y,str(k),ink,13,bold=True)
    label(796,y,str(len(group)),ink,13)
    label(945,y,str(sum(r['orbit']==r['word']!='000' for r in group)),ink,13)
label(627,435,'The 24 rust cells form 12 buried pairs.',rust,12,bold=True)
label(627,466,'All 40 other cells lie in the shared zone.',gray,12)
label(627,497,'The outermost shell also includes fixed 000.',gray,11)
save('shells')

fig,ax=sheet(354)
layout={'012':(100,125),'013':(330,125),'102':(100,245),'103':(330,245),
        '120':(636,125),'130':(951,125),'123':(636,245),'132':(951,245)}
label(215,38,'Two common pairs',ink,15,'center',True)
label(793,38,'Four orbits distinguish the rules',ink,15,'center',True)
for M,c,style in [(J,teal,'-'),(B,rust,'--')]:
    for a,b in matching(M):
        offset=(6 if M==B else -6) if J[a]==B[a] else 0
        x,y=zip(layout[a],layout[b])
        ax.plot(x,np.array(y)+offset,c=c,linestyle=style,lw=3)
for w,(x,y) in layout.items():
    label(x,y,w,ink,13,'center',True)
    ax.add_patch(FancyBboxPatch((x-39,y-21),78,42,boxstyle='round,pad=0,rounding_size=7',
                                fc='white',ec=ink,lw=1.4,zorder=2.5))
ax.plot([474,474],[62,280],color=line)
for x,c,sty,caption in [(148,teal,'-','J   Trigram exchange'),(586,rust,'--','B   Buried contact')]:
    ax.plot([x,x+64],[321,321],c=c,lw=3,ls=sty)
    label(x+78,321,caption,c,12,bold=True)
save('pairings')

fig,ax=sheet(462)
label(35,30,'Orbits with at least',gray,12,bold=True)
for i,(name,color) in enumerate([('one member',blue),('two members',teal),('all three',rust)]):
    x=285+i*256
    ax.plot([x,x+40],[30,30],lw=3,c=color)
    label(x+50,30,name,color,12,bold=True)
X=lambda x: 64+2.94*x
Y=lambda y: 330-11*y
for j in [0,5,10,15,21]:
    ax.plot([X(0),X(332)],[Y(j)]*2,color=line,lw=.75)
    label(48,Y(j),str(j),gray,11,'right')
for i,color in enumerate([blue,teal,rust]):
    ax.step([X(r[0]) for r in banks],[Y(r[i+2]) for r in banks],where='post',c=color,lw=2.2)
for n,_,_,_,k,_,_ in milestones:
    ax.plot([X(n)]*2,[Y(21)-5,Y(0)+6],ls=':',c=gray)
    ax.scatter(X(n),Y(k),s=74,fc=rust,ec='white',zorder=5)
    label(X(n),Y(21)-22,str(n),ink,11,'center',True)
    ax.text(X(n)-14, Y(k)+22, str(k), color=rust, fontsize=12, weight='bold',
            ha='right',va='center',bbox=dict(fc='white',ec='none',pad=1.2))
for t in [1,50,100,150,200,250,300,332]:
    label(X(t),350,str(t),gray,10,'center')
for i,e in enumerate(steps,2):
    if e in links:
        ax.plot([X(i)]*2,[380,403],c=rust if links[e] else teal,lw=2)
label(65,428,'Contact arrivals by π step',gray,11,bold=True)
label(445,428,'13 exterior',teal,11,bold=True)
label(716,428,'1 buried at step 305',rust,11,bold=True)
save('walk')
