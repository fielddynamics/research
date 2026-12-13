"""Read the recorded sweeps and render the closure study."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from hadamard_closure import HERE

navy,gray,green,red,blue = '#112e48','#49647c','#007a70','#b34224','#3963ad'
plt.rcParams.update({'font.size':11,'text.color':navy,'axes.labelcolor':gray,
                     'xtick.color':gray,'ytick.color':gray,'axes.edgecolor':'#cadae5',
                     'axes.spines.top':False,'axes.spines.right':False,
                     'axes.titleweight':'bold','axes.titlepad':13})
fig = plt.figure(figsize=(13.5,8.2),facecolor='white')
fig.text(.07,.946,'FIELD DYNAMICS     /     FOUR-PORT CLOSURE                                         CONSERVED FEEDBACK',color=green,weight='bold')
fig.text(.07,.875,'How a circulating field can reach the origin',fontsize=23,weight='bold')
fig.text(.07,.82,'Two opposite windings together can excite the scalar origin. A pure winding leaves it dark.',fontsize=13)
ax=fig.add_axes([.092,.473,.374,.242])
ax.set_title('01    Contrast retained by the read',loc='left')
gains=[1/3,1/27,1/27]
ax.barh(np.arange(3),gains,color=[navy,green,green],height=.59)
for j,(val,label) in enumerate(zip(gains,['Common turn   1/3','Independent turns + XOR   1/27','Three-pole histories   1/27'])):
    ax.text(.014 if j==0 else val+.008,j,label,color='white' if j==0 else navy,va='center',fontsize=11)
ax.set(yticks=[],xlim=(0,.35),xticks=[0,.10,.20,.30],xticklabels=['0','10%','20%','30%'])
ax.invert_yaxis()
ax.spines['left'].set_visible(False)
ax = fig.add_axes([.568,.473,.36,.242])
ax.set_title('02    Steady signal at coupling 2',loc='left')
a=np.genfromtxt(HERE/'conserved_grid.csv',delimiter=',',dtype='f8,f8,f8,U10,f8,f8,f8',encoding='utf-8',names=True)
b=a[(a['coupling']==2)&(a['contrast']=='1/27')]
for ph,clr,label in [(0,green,'In phase'),(1/3,red,'60° phase offset')]:
    sub=b[np.isclose(b['phase_over_pi'],ph)]
    ax.plot(sub['imbalance'],100*sub['origin_sq'],color=clr,marker='o',lw=2,label=label,ms=4)
ax.set(xticks=[0,.5,1],xticklabels=['Equal mix','75 / 25','Pure'],ylim=(-.004,.15),yticks=[0,.05,.10,.15],ylabel='Origin share (%)')
ax.legend(loc='upper right',fontsize=9,frameon=False)
ax.grid(axis='y',alpha=.19)
ax=fig.add_axes([.092,.137,.836,.205])
ax.set_title('03    Start with zero amplitude at the origin',loc='left')
d=np.genfromtxt(HERE/'conserved_time.csv',delimiter=',',names=True)
for ch,col,label in [(0,green,'Equal mix'),(.5,blue,'75 / 25'),(1,red,'Pure winding')]:
    s=d[d['imbalance']==ch]
    ax.plot(s['time'],100*s['origin_sq'],label=label,lw=1.85,color=col)
ax.set(xlim=(0,24),ylim=(-.025,.51),xticks=np.arange(0,25,4),ylabel='Origin share (%)',xlabel='Time in inverse hopping units')
ax.grid(axis='y',alpha=.22)
ax.legend(loc='upper left',bbox_to_anchor=(.535,1.34),ncol=3,frameon=False,fontsize=10)
fig.text(.072,.032,'Panels 2 and 3 use unit total squared amplitude. The steady maximum is 0.1297%. The 1/16 static gain uses a different denominator.',fontsize=10.5,color=gray)
for ext in ['pdf','png']:
    fig.savefig(HERE/('conserved.'+ext),dpi=160)
