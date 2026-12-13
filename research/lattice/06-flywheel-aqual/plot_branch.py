"""Render the stationary branch comparison directly from the checked states."""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
here = Path(__file__).resolve().parent
with open(here/'branches.csv') as f:
    rows = [r for r in csv.DictReader(f) if r['direction']=='[1, 1, 1]']
fig,axes=plt.subplots(1,2,figsize=(9,3.12),layout='constrained')
for ax,col,title in zip(axes, ['squared_norm','core_fraction'],
                         ['Required total intensity','Fraction on eight core sites']):
    ax.set_xscale('log')
    if col=='squared_norm': ax.set_yscale('log')
    for name,color in [('lower','#006d72'),('upper','#b64718')]:
        data = [r for r in rows if r['branch']==name]
        x=np.array([float(r['r']) for r in data])
        y=np.array([float(r[col]) for r in data])
        ax.plot(x,y,color=color,lw=2.1,label=name.capitalize()+' branch')
        ax.scatter(1,y[x==1],s=25,color=color,zorder=4)
    ax.axvline(.19340457426,color='#716573',ls='--',lw=1)
    ax.set_xlim(.001,1000)
    ax.set_xlabel('Overlap ratio  r')
    ax.set_title(title,loc='left',fontsize=11,weight='bold',color='#143451')
    ax.spines[['top','right']].set_visible(False)
    ax.tick_params(labelsize=9)
    ax.grid(axis='y',alpha=.17)
axes[0].legend(fontsize=8,frameon=False,loc='upper left')
axes[1].set_ylim(0,1)
axes[1].text(.24,.48,'Upper threshold\n0.193405',size=9,color='#544658')
fig.savefig(here/'branches.png',dpi=250)
