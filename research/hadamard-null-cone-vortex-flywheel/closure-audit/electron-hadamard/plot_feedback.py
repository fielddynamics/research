"""Render the comparison. Run reciprocal.py first."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from hadamard_closure import HERE

navy,gray,green,rust,blue = '#132d45','#496579','#057972','#b74220','#426ab0'
plt.rcParams.update({'font.size':11,'text.color':navy,'axes.labelcolor':gray,
                     'xtick.color':gray,'ytick.color':gray,'axes.edgecolor':'#cadae5',
                     'axes.spines.top':False,'axes.spines.right':False,
                     'axes.titleweight':'bold','axes.titlepad':15})
fig = plt.figure(figsize=(12.5,7.8), facecolor='white')
fig.text(.067,.936,'FIELD DYNAMICS    /    ELECTRON CLOSURE                                     RECIPROCAL FEEDBACK', color=green, weight='bold')
fig.text(.067,.852,'The same steady signal can hide different instabilities',fontsize=21,weight='bold')
fig.text(.067,.799,'All three models use the same 36 coordinates, coupling of 2 and squared origin amplitude of 1/16.',fontsize=13)
ax = fig.add_axes([.087,.301,.39,.368])
ax.set_title('01    Growth of small disturbances',loc='left')
r = np.genfromtxt(HERE/'feedback_routes.csv',delimiter=',',names=True,dtype=None,encoding='utf-8')
for name,label,clr,marker in [('face','Faces',rust,'s'),('ring','Rings',green,'o'),('all_bonds','All bonds',blue,'^')]:
    y = r[(r['coupling']==2)&(r['route']==name)]
    ax.plot(y['passes'],y['max_growth'],color=clr,label=label,marker=marker,lw=2.2,ms=7)
ax.set(yscale='symlog',xticks=range(5),xlabel='Four-port averaging passes',ylabel='Largest sampled growth rate')
ax.set_yscale('symlog',linthresh=.002)
ax.set_yticks([0,.004,.01,.04,.10,.4],['0','0.004','0.01','0.04','0.1','0.4'])
ax.set_ylim(-.0003,.6)
ax.legend(loc='upper right',frameon=False)
ax.grid(axis='y',alpha=.18)
ax = fig.add_axes([.582,.301,.361,.368])
ax.set_title('02    Same perturbation on the rings',loc='left')
a = np.genfromtxt(HERE/'feedback_time.csv',delimiter=',',names=True)
for n,label,clr in [(0,'No averaging',rust),(3,'Three passes',green)]:
    y=a[a['passes']==n]
    ax.plot(y['time'],y['distance'],label=label,color=clr,lw=2.2)
ax.set(yscale='log',xlabel='Time in inverse hopping units',ylabel='Distance from steady state',xlim=(0,36),ylim=(2.e-7,1))
ax.legend(frameon=False,loc='upper left')
ax.grid(axis='y',alpha=.18)
fig.text(.067,.16,'What the algebra establishes',weight='bold',fontsize=13)
fig.text(.067,.108,'For the ring model and coupling from 1 to 2, three passes are necessary and sufficient for bounded linear disturbances.',fontsize=11.5)
fig.text(.067,.061,'Left panel uses 72 phases per case. Right panel follows one nonlinear trajectory per setting. Neither tests a physical electron.',color=gray,fontsize=10.5)
for ext in ('png','pdf'):
    fig.savefig(HERE/('feedback.'+ext),dpi=160)
