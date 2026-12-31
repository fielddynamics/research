"""Directed core bonds of normalized waves, plus recorded Study 31 launches."""
import csv
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

root = Path(__file__).resolve().parent
rows = list(csv.DictReader((root/'measurements.csv').open()))
navy,teal,rust,grey = '#152940','#00796b','#ae4628','#4a6071'
fig = plt.figure(figsize=(11,8),facecolor='#fafaf8')
fig.text(.06,.941,'Two ways a hexagon can carry current',color=navy,fontsize=21,weight='bold')
fig.text(.06,.897,'Octahedral core viewed along the TIME axis    /    All 12 bonds included    /    Unit core power',
         color=grey,fontsize=11)
ang=np.arange(6)*np.pi/3
pts=np.array([np.cos(ang),np.sin(ang)]).T
for loc,m,title,sub in [(.05,2,'m = 2    Opposing currents','Axial current moment = 0'),
                        (.53,1,'m = 1    Reinforcing currents','Axial current moment = +1')]:
    ax=fig.add_axes([loc,.485,.42,.325])
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_xlim(-1.65,1.65)
    ax.set_ylim(-1.32,1.32)
    for s in [2,1]:
        sign = np.sign(np.sin(m*s*np.pi/3))
        for i,p in enumerate(pts):
            q=pts[(i+s)%6]
            a,b=(p,q) if sign>0 else (q,p)
            ax.add_patch(FancyArrowPatch(a,b,shrinkA=10,shrinkB=10,
                         color=teal if sign>0 else rust,arrowstyle='-|>',mutation_scale=14,lw=1.9))
    for i,(p,label) in enumerate(zip(pts,['100','110','010','011','001','101'])):
        ax.scatter(*p,s=103,color=navy if i%2==0 else 'white',edgecolor=navy,lw=1.4,zorder=5)
        ax.text(*(p*1.23),label,fontsize=10,color=navy,ha='center',va='center')
    fig.text(loc+.21,.832,title,ha='center',fontsize=14,weight='bold',color=navy)
    fig.text(loc+.21,.466,sub,ha='center',fontsize=12,color=grey)
fig.text(.06,.389,'Measured response to surface launches',color=navy,fontsize=15,weight='bold')
ax=fig.add_axes([.115,.099,.83,.228],facecolor='#fafaf8')
for key,label,color,style in [('positive','Positive rotating TIME companion',teal,'-'),
                              ('negative','Negative rotating TIME companion',rust,'-'),
                              ('TIME','TIME gate alone',navy,'--')]:
    series=np.array([[float(r['t']),float(r['axial'])] for r in rows if r['seed']==key])
    ax.plot(*series.T,label=label,color=color,lw=1.9,ls=style)
ax.set_xlim(0,10)
ax.set_ylim(-.054,.054)
ax.set_ylabel('Axial current moment')
ax.set_xlabel('Simulation time')
ax.set_yticks([-.05,-.025,0,.025,.05])
ax.grid(axis='y',color='#dbe1e5')
ax.spines[['top','right','left']].set_visible(False)
ax.legend(fontsize=9,loc='lower center',bbox_to_anchor=(.5,.996),ncol=3,frameon=False)
fig.savefig(root/'hexagon.png',dpi=145)
