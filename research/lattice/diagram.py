"""Plots of normalized points, constructed from the listed manual coordinates."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib.lines import Line2D
from compare import v,offset,circle,geometry,sets
from lattice import compute
ink='#102e46'; muted='#52657a'; teal='#007b70'; coral='#bc4d2d'; light='#b1c0ca'
fig,axes=plt.subplots(1,3,figsize=(13.6,5.8))
fig.subplots_adjust(left=.023,right=.977,wspace=.105,top=.77,bottom=.19)
fig.text(.031,.912,'The same six directions, two different outer shapes',color=ink,fontsize=21,weight='bold')
fig.text(.031,.85,'Each inner hexagon sets the unit radius. The six marks between the main axes test the outer geometry.',color=muted,fontsize=12.5)
for j,ax in enumerate(axes):
    ax.set_aspect('equal')
    ax.set(xlim=(-2.18,2.18),ylim=(2.2,-2.2))
    ax.axis('off')
    ax.set_title(['A    /    Circle centres','B    /    Petal junctions','C    /    Projected cube pairs'][j],loc='center',pad=7,fontsize=13,weight='bold',color=ink)
    for p in v:
        ax.plot([0,2*p[0]],[0,2*p[1]],lw=.8,color='#c5d1d8',zorder=0)
    if j<2:
        inner,main,extra=geometry(sets[j])
        for r in [1,2]:
            ax.add_patch(Circle((0,0),r,fill=False,ec=light,ls='--' if r==1 else '-',lw=1.3))
        ax.add_patch(plt.Polygon(2*v,fill=False,ec=teal,lw=1.3,alpha=.85))
        ax.scatter(*inner.T,s=27,c=muted,zorder=4)
        ax.scatter(*main.T,s=46,marker='s',c=ink,zorder=4)
        ax.scatter(*extra.T,s=88,c=coral,edgecolors='white',lw=.95,zorder=5)
        ax.scatter(0,0,s=16,c=ink)
        ax.text(0,.035,['1.96','1.70'][j],ha='center',va='center',size=17,color=coral,fontweight='bold',bbox=dict(fc='white',ec='none',pad=4))
        ax.text(0,.40,'median radius',ha='center',va='center',fontsize=9.4,color=muted,bbox=dict(fc='white',ec='none',pad=1))
    else:
        pts=compute()
        def xy(p):
            u,w=p['u'],p['v']
            return np.sqrt(3)/2*w,-u+w/2
        for a in pts:
            for b in pts:
                p,q=xy(a),xy(b)
                if np.isclose(np.linalg.norm(np.subtract(p,q)),1) and p<q:
                    ax.plot(*zip(p,q),color=light,lw=1,zorder=1)
        for a in pts:
            p=xy(a)
            c=teal if a['radius2']==3 else ink
            ax.scatter(*p,s=425,c=c,zorder=4)
            ax.text(*p,str(a['count']),color='white',va='center',ha='center',size=11.5,weight='bold',zorder=5)
    ax.text(0,2.46,['Between the axes, marks stay on the circle.','Between the axes, marks follow the sides.','19 positions account for 64 ordered pairs.'][j],color=ink,fontsize=10,ha='center')
fig.text(.032,.044,'Dots and squares in A and B are approximate manual picks.   Orange marks are the comparison set.   Teal sites in C lie at radius √3.',color=muted,fontsize=11)
fig.savefig('comparison.png',dpi=180)
