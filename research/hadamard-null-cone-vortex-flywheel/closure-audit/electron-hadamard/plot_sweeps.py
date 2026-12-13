"""Draw the exact 21-orbit read table from the computed response blocks."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from inventory_routes import routes, cyclic_gram

base = Path(__file__).resolve().parent
navy,muted = '#132e46','#476278'
fig = plt.figure(figsize=(12,6.4),facecolor='#f6f8fb')
ax = fig.add_axes([0,0,1,1])
ax.set(xlim=(0,12),ylim=(0,6.4))
ax.axis('off')


def label(x,y,t,size=11,c=navy,bold=False,ha='left'):
    ax.text(x,y,t,fontsize=size,ha=ha,va='center',color=c,
            fontweight='bold' if bold else 'normal')


label(.48,6.00,'FIELD DYNAMICS    /    FOUR-PORT CLOSURE',10,'#007774',True)
label(.48,5.49,'Which of the 21 invariant contrasts can the probe read?',21,navy,True)
label(.48,5.03,'Each column is a trigram. Rows give the three finite-field phases. A cross marks a missing contrast.',12,muted)
data = list(routes())
for n,(left,title,subtitle) in enumerate([
    (.48,'One interaction order','19 of 21 visible'),
    (6.35,'Cyclic mean before the transform','21 of 21 visible')]):
    label(left,4.37,title,14,navy,True)
    label(left,4.00,subtitle,11,'#007774' if n else '#ac4928',True)
    for j in range(7):
        label(left+1.02+.625*j,3.51,format(j+1,'03b'),10,muted,True,'center')
    for i in range(3):
        label(left,3.07-.63*i,f'j = {i}',10,muted,True)
    for r,gram in zip(data,cyclic_gram()):
        x = left+1.02+.625*(int(r['trigram'],2)-1)
        y = 3.07-.63*r['phase']
        k = gram[0,0] if n else r['ijk']
        color = '#a33b27' if k==0 else '#106b72' if r['phase']==0 else '#d2eee9'
        ax.add_patch(FancyBboxPatch((x-.28,y-.28),.56,.56,boxstyle='round,pad=0.01,rounding_size=0.055',
                                    facecolor=color,edgecolor='none'))
        label(x,y,'×' if not k else str(k),14,'white' if not k or not r['phase'] else navy,True,'center')
    label(left,1.22,'Squared response  ×  729' if not n else 'Squared response  ×  6561',10,muted)
ax.plot([.48,11.52],[.94,.94],color='#c5d4df',lw=1)
label(.48,.64,'Unit polar probe  ·  The two panels use different scales. Both retain the frequency labels and precede the sign step.',10,navy)
label(.48,.33,'The cyclic mean changes the interaction sequence. The three Hadamard sweeps themselves commute.',10,muted)
for ext in ('png','pdf'):
    fig.savefig(base/f'oscillator_sweeps.{ext}',dpi=165)
