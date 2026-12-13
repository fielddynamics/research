"""The two operator profiles and the proposed shape laws."""
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
import numpy as np
from shells import HERE,sites,edges,aggregate,mid,jump
from constitutive import channel,sextic,FIT,hexagon

fig=plt.figure(figsize=(12,5.2),facecolor='white')
ink='#102d45'
teal='#00796e'
rust='#bc4925'
muted='#526980'
def label(x,y,msg,size=11,c=ink,weight='normal'):
    fig.text(x,y,msg,fontsize=size,color=c,weight=weight)

label(.035,.915,'Two distinct shell signals and a test of the proposed hexagon',18,weight='bold')
label(.035,.846,'The signed commutator gives the same inner-to-outer transfer as the difference of the squared rotations.',11,muted)
xy=np.array([(u-v/2,v*np.sqrt(3)/2) for u,v in sites])
for i,(data,name) in enumerate([(mid,'Midpoint sum'),(jump,'Outer minus inner')]):
    ox=.027+i*.278
    a=fig.add_axes([ox,.22,.266,.52])
    a.set_aspect('equal')
    a.axis('off')
    for j,k in edges:
        a.plot(*xy[[j,k]].T,color='#c9d7e1',lw=1,zorder=-1)
    for p,q in zip(xy,aggregate(data)):
        a.scatter(*p,s=378 if q else 102,color=teal if q>0 else rust if q<0 else '#c9d7e1')
        if q:
            a.text(*p,str(q).replace('-','−'),ha='center',va='center',color='white',weight='bold',fontsize=9)
    a.set_xlim(-2.4,2.4)
    a.set_ylim(-2,2)
    fig.text(ox+.133,.752,name,fontsize=12,color=ink,weight='bold',ha='center')
label(.047,.123,'Each dot gives the sum at one projected displacement.',10,muted)
label(.047,.070,'Gray dots carry zero. The center of the first pattern carries −6.',10,muted)
a=fig.add_axes([.642,.232,.323,.474])
label(.645,.752,'Radius between adjacent vertices',12,ink,'bold')
ang=np.linspace(0,np.pi/3,361)
for name,y,c,ls in [('Circle',ang*0+2,'#98a9b3',':'),
                     ('Fitted sextic',sextic(ang,FIT),rust,'-'),
                     ('Paired cost, h = 0.99',[channel(t,.99) for t in ang],teal,'-'),
                     ('Flat hexagon',hexagon(ang),ink,'--')]:
    a.plot(np.degrees(ang),y,label=name,color=c,ls=ls,lw=2)
a.spines[['top','right']].set_visible(False)
a.spines[['bottom','left']].set_color('#9fb3c1')
a.set_xticks([0,15,30,45,60],labels=['0°','15°','30°','45°','60°'])
a.set_yticks([np.sqrt(3),1.8,1.9,2],labels=['√3','1.8','1.9','2'])
a.set_xlim(0,60)
a.set_ylim(1.708,2.02)
a.tick_params(colors=muted)
a.legend(frameon=False,fontsize=9,ncol=2,loc='upper center',bbox_to_anchor=(.50,-.16),columnspacing=1.1)
fig.savefig(HERE/'shells.png',dpi=190)
