"""Draw the exact lattice coordinates and recovered dimensions."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np
from recovery import locations, keep, extra, stats, P, D, bins, read, s, ROOT

ink='#12314a'
teal='#00786f'
rust='#b64b25'
muted='#526a7d'
fig=plt.figure(figsize=(11,5.1))
ax=fig.add_axes([.005,.11,.47,.72])
ax.set_aspect('equal')
ax.axis('off')
xy=np.array([(np.sqrt(3)*v/2,u-v/2) for u,v in locations])
for i,p in enumerate(xy):
    for q in xy[:i]:
        if np.isclose(np.linalg.norm(p-q),1):
            ax.plot(*zip(p,q),color='#becdd6',lw=1.1,zorder=0)
for i,(x,y) in enumerate(xy):
    color=rust if i in extra else teal
    selected=i in keep
    ax.scatter(x,y,s=530,c=color if selected else 'white',edgecolor=color if selected else '#b4c2c9',lw=1.3)
    ax.text(x,y,'2' if i in extra else '1' if selected else '–',size=11,ha='center',va='center',
            color='white' if selected else muted,weight='bold')
ax.set(xlim=(-2.05,2.05),ylim=(-2.24,2.24))
fig.text(.04,.925,'Recovering the 21 invariant contrasts',color=ink,weight='bold',size=20)
fig.text(.04,.855,'Six sites separate the source chambers. Ten sites report a sum. Three can be omitted.',color=muted,size=12)
ax=fig.add_axes([.50,.23,.45,.49])
items=[('One view',P),('Four views',s.Matrix.vstack(*(bins(i) for i in range(4)))),('Split sources',read())]
for i,(title,mat) in enumerate(items):
    data=stats(mat)
    n=data['contrast']
    ax.barh(2-i,21,color='#e4edf0',height=.55)
    ax.barh(2-i,n,color=teal if i!=2 else rust,height=.55)
    ax.text(n-.38,2-i,str(n),va='center',ha='right',color='white',weight='bold',size=13)
    ax.text(.05,2.40-i,title,va='bottom',ha='left',color=ink,size=11)
ax.set_xlim(0,21);ax.set_ylim(-.45,2.88);ax.axis('off')
fig.text(.50,.175,'Each bar counts independent contrasts out of 21.',size=10,color=muted)
fig.text(.50,.125,'One additional number carries the common mean.',size=10,color=muted)
fig.text(.04,.04,'The input here is invariant under simultaneous label cycling. A general 64-entry input requires the three-order calculation.',size=10,color=muted)
fig.savefig(ROOT/'recovery.png',dpi=190)
