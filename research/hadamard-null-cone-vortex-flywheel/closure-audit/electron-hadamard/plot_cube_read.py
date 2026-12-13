"""Plot fixed cube wiring and computed observability ranks."""
from pathlib import Path
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
import cube_proof as p
import cube_read as c

root = Path(__file__).resolve().parent
ink,muted,green,blue,red = '#142f47','#496578','#006d68','#3365b3','#ac4c2f'
fig = plt.figure(figsize=(12,7.2),facecolor='#f7f9fc')
def text(x,y,t,size=11,color=ink,weight='normal',ha='left'):
    fig.text(x,y,t,fontsize=size,color=color,fontweight=weight,ha=ha,va='center')
text(.055,.941,'FIELD DYNAMICS    /    FOUR-PORT RESONANCE                                     COMPUTATIONAL STUDY',10,green,'bold')
text(.055,.865,'Three Hadamard sweeps and a fixed cube of oscillators',22,ink,'bold')
text(.055,.805,'The cube supplies all six shortest interaction orders. The timing of the receiver determines which contrasts it can separate.',11,muted)
text(.055,.716,'01   From one corner to its opposite',13,ink,'bold')
text(.511,.716,'02   Seven receiver groups, three samples',13,ink,'bold')
g = fig.add_axes([.065,.315,.36,.345])
g.axis('off')
v = np.array([[0,1.72],[1.12,.71],[2.48,0]])
xy = np.array([[int(i) for i in f'{j:03b}'] for j in range(8)])@v
for i in range(8):
    for k,clr in zip([1,2,4],[green,blue,red]):
        if i&k:
            continue
        g.plot(*xy[[i,i+k]].T,lw=3,c=clr,alpha=.88)
for i,(x,y) in enumerate(xy):
    g.scatter(x,y,s=910,color=ink if i in [0,7] else 'white',edgecolor=ink,lw=1.3,zorder=5)
    g.text(x,y,f'{i:03b}',color='white' if i in [0,7] else ink,ha='center',va='center',fontsize=9,fontweight='bold',zorder=6)
g.set(xlim=(-.36,3.96),ylim=(-.36,2.8))
for i,cl in enumerate([red,blue,green]):
    text(.077+.121*i,.274,'━  Digit '+str(i+1),11,cl,'bold')
s = fig.add_axes([.556,.332,.38,.32])
s.set_facecolor('#f7f9fc')
for phase,offset,color in [(1,-.16,green),(0,.16,blue)]:
    vals = [np.linalg.matrix_rank(p.matrix(phase)[:n]) for n in [7,14,21]]
    b = s.bar(np.arange(3)+offset,vals,width=.3,color=color)
    s.bar_label(b,padding=4,color=ink,fontsize=11,fontweight='bold')
s.set_xticks(range(3),['3π/2','7π/2','11π/2'])
s.set_yticks([0,7,14,21])
s.set_ylim(0,24.5)
s.set_ylabel('Independent contrasts',color=muted)
s.grid(axis='y',c='#d9e3ec')
s.set_axisbelow(True)
s.tick_params(length=0,labelcolor=muted,pad=6)
for sp in s.spines.values():
    sp.set_visible(False)
text(.557,.259,'■  Phase 1 or 2',11,green,'bold')
text(.769,.259,'■  Phase 0',11,blue,'bold')
fig.add_artist(plt.Line2D([.055,.945],[.203,.203],transform=fig.transFigure,c='#c1cfdc'))
text(.055,.153,'Model assumptions',11,ink,'bold')
text(.055,.103,'Each edge couples a pole to a shift of one address digit. Each receiver averages three signed amplitudes. The total is read separately.',10,muted)
text(.055,.063,'The 2,048-coordinate model is a proposed extension of the eight-site oscillator. Time is in inverse coupling units.',10,muted)
for ext in ('png','pdf'):
    fig.savefig(root/f'cube_read.{ext}',dpi=158)
