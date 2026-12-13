"""Plot full-PDE contour radii and the difference after matching two rays."""
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from nonlinear import Solver
from radial import HERE,save,load_from_ratio
sys.path.insert(0,str(HERE.parent/'04-shell-algebra'))
from constitutive import channel

degree=np.linspace(0,60,121)
a=np.deg2rad(degree)
solver=Solver(.5,0,n=46,L=18)
out={}
for psi,name in [(0,'tetra'),(np.pi/2,'circulation')]:
    solver.solve(.4,psi)
    out[name]=np.array([(solver.radius(t)+solver.radius(t+np.pi))/2 for t in a])
R=out['circulation']
hi,lo=R[0],R[60]
h=load_from_ratio(lo/hi)
pair=hi*np.array([channel(t,h)/2 for t in a])
common=hi-(hi-lo)*np.sin(3*a)**2
save('rays.csv',[dict(deg=degree[i],tetra=out['tetra'][i],circulation=R[i],
                channel=pair[i],leading=common[i]) for i in range(len(a))])
ink='#11324B'
muted='#506B80'
teal='#00766B'
rust='#B54622'
fig=plt.figure(figsize=(12,5.1),facecolor='white')
def label(x,y,text,size=10,color=muted,bold=False):
    fig.text(x,y,text,fontsize=size,color=color,weight='bold' if bold else 'normal')
label(.034,.913,'Three rays distinguish two sixfold shapes',20,ink,True)
label(.034,.837,'Drained AQUAL   /   inner share 0.50   /   drive 0.40   /   reference radius 2   /   opposite radii averaged',11)
for i in [0,1]:
    ax=fig.add_axes([.085+.499*i,.25,.372,.438])
    ax.set_xticks(np.arange(0,61,15),[str(j)+'°' for j in range(0,61,15)])
    ax.set_xlim(0,60)
    ax.spines[['top','right']].set_visible(False)
    ax.spines[['bottom','left']].set_color('#a6bac8')
    ax.tick_params(colors=muted)
    ax.grid(axis='y',color='#dfebef',lw=.7)
    ax.set_axisbelow(True)
    if not i:
        label(.035,.739,'A   The longest direction shifts by 30°',13,ink,True)
        for v,c,tag in [(out['tetra'],ink,'Tetrahedral'),(R,teal,'Circulation')]:
            ax.plot(degree,(v/v[0]-1)*1e6,color=c,lw=2.4,label=tag)
        ax.set_ylabel('Change from 0° (ppm)',color=muted)
        ax.legend(frameon=False,ncol=2,loc='upper center',bbox_to_anchor=(.5,-.14))
    else:
        label(.534,.739,'B   Match 0° and 30°, then check 15°',13,ink,True)
        for v,c,tag in [(R,teal,'Circulation'),(pair,rust,'Paired cost')]:
            delta=(v-common)/hi*1e6
            ax.plot(degree,delta,color=c,lw=2.4,label=tag)
            ax.scatter([15],[delta[30]],s=35,color=c,zorder=5)
            ax.annotate(f'{delta[30]:+.3f}',(15,delta[30]),xytext=(8,3 if v is R else -3),
                        textcoords='offset points',color=c,weight='bold')
        ax.set_ylim(-.18,.51)
        ax.set_ylabel('Residual (ppm)',color=muted)
        ax.legend(frameon=False,ncol=2,loc='upper center',bbox_to_anchor=(.5,-.14))
label(.033,.025,'Panel B subtracts the same sixfold cosine from each curve. One ppm is one part per million of the 0° radius.',10)
fig.savefig(HERE/'radii.png',dpi=185)
