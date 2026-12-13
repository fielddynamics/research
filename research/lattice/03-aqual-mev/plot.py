"""Direction geometry and a fixed-radius AQUAL diagnostic."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
import numpy as np
from geometry import HERE,aq,save
from angular import DIRECTIONS

ink='#102D45'
muted='#48637A'
teal='#00796E'
rust='#BE4926'
fig=plt.figure(figsize=(12,5.1),facecolor='white')
def label(x,y,msg,size,color=ink,bold=False):
    fig.text(x,y,msg,fontsize=size,color=color,weight='bold' if bold else 'normal')

label(.035,.922,'From 64 ordered cube pairs to the AQUAL angular response',19,bold=True)
label(.036,.857,'The three direction groups separate the constant, fourth and sixth harmonics of the quadratic response.',11,muted)
label(.035,.745,'26 normalized directions',13,bold=True)
for i,group in enumerate(DIRECTIONS):
    ax=fig.add_axes([.013+i*.148,.32,.172,.36],projection='3d')
    ax.set_box_aspect([1,1,1],zoom=1.35)
    ax.view_init(elev=20,azim=27)
    ax.set_axis_off()
    points=np.array(group)/(i+1)**.5
    for p in points:
        ax.plot(*np.stack([p*0,p]).T,color='#aabfcc',lw=1.2)
        for q in points:
            if np.isclose(p@q,[0,.5,1/3][i]) and tuple(p)<tuple(q):
                ax.plot(*np.stack([p,q]).T,color='#7794ab',lw=1,alpha=.68)
    ax.scatter(*points.T,s=44,color=[teal,ink,rust][i],depthshade=False)
    for fn in [ax.set_xlim,ax.set_ylim,ax.set_zlim]:
        fn(-1,1)
    fig.text(.10+i*.148,.265,['6 axes','12 face diagonals','8 body diagonals'][i],ha='center',fontsize=10,color=ink,weight='bold')
    fig.text(.10+i*.148,.204,['1 / 21','4 / 105','9 / 280'][i],ha='center',fontsize=11,color=muted)
label(.036,.075,'Weights per direction for the spherical mean',10,muted)
label(.514,.745,'When the d splitting vanishes',13,bold=True)
ax=fig.add_axes([.57,.235,.39,.422])
rows=[]
for b,color,name,root in [(0,teal,'Drained',.484318545),(1,rust,'Bound',.397170270)]:
    m=np.linspace(.352,.56,55)
    y=[1.5*4/21*aq.conversion(t,b,8)[4]['potential_at_r2'] for t in m]
    rows.extend(dict(branch=b,share=t,d_gap=v) for t,v in zip(m,y))
    ax.plot(m,np.array(y)*1e5,lw=2.3,label=name,color=color)
    ax.scatter(root,0,s=49,color=color,zorder=4,edgecolors='white')
    ax.annotate(f'{root:.4f}',(root,0),xytext=(-16,14),textcoords='offset points',fontsize=10,color=color,weight='bold')
save('curve.csv',rows)
ax.axhline(0,color=ink,lw=.8,zorder=-1)
ax.set_ylim(-4.3,16)
ax.set_xlim(.35,.56)
ax.set_xlabel('Inner share',color=muted)
ax.set_ylabel('d difference  (× 10⁻⁵)',color=muted)
ax.xaxis.set_major_locator(MultipleLocator(.05))
ax.legend(frameon=False,fontsize=9)
ax.tick_params(colors=muted,labelsize=9)
ax.spines[['top','right']].set_visible(False)
ax.spines[['bottom','left']].set_color('#9eb6c6')
label(.512,.075,'At both zeros, the f gaps remain in the ratio 3 : 2.',11,ink,True)
fig.savefig(HERE/'bridge.png',dpi=190)
