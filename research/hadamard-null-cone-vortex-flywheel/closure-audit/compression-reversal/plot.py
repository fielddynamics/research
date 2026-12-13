"""Visual summary generated from trace.csv and the exact hydrogen benchmarks."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
root=Path(__file__).resolve().parent
d=np.genfromtxt(root/'trace.csv',names=True,delimiter=',')
ink,muted,teal,blue,orange='#132b43','#455e79','#007868','#415bc0','#ad4e2f'
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"text.color":ink,
    "axes.labelcolor":muted,"xtick.color":muted,"ytick.color":muted,"pdf.fonttype":42})
fig=plt.figure(figsize=(10,11.7))
def text(x,y,s,n=11,c=ink,w='normal'):
    fig.text(x,y,s,size=n,weight=w,color=c,va='center')
def axes(x,y,w,h):
    a=fig.add_axes([x,y,w,h])
    for spine in a.spines.values():spine.set_visible(False)
    a.grid(axis='y',color='#dfe7ed',lw=.7)
    a.set_axisbelow(True)
    a.tick_params(length=0,pad=6,labelsize=9)
    return a
text(.072,.95,'FIELD DYNAMICS     /     FLYWHEEL CLOSURE                                   MODEL STUDY     02',10,teal,'bold')
text(.069,.90,'A lasting reversal after release',27,ink,'bold')
text(.072,.853,'The pulse changes the radial response while total charge stays zero. The chamber',12)
text(.072,.83,'imbalance and the four radial coordinates continue to oscillate after the switch.',12)
text(.072,.774,'A    /    Temporary increase in exchange strength',13,ink,'bold')
a=axes(.117,.55,.80,.175)
a.axvspan(0,12,color='#ebf3f5',zorder=-2)
a.axvline(12,color=muted,lw=.8)
a.axhline(0,color=ink,lw=.85)
a.plot(d['time'],d['U'],color=teal,lw=2,label='Radial sum U')
a.plot(d['time'],d['z'],color=blue,lw=1.45,ls='--',label='TetB minus TetA')
a.text(.8,1.57,'Pulse on',size=10,color=muted)
a.text(12.6,1.57,'Released',size=10,color=muted)
a.set(xlim=(0,40),ylim=(-1.45,1.95),yticks=[-1,0,1],xlabel='Dimensionless time',ylabel='Signed response')
a.legend(loc='lower right',frameon=False,ncol=2,fontsize=10)
text(.072,.479,'At release the energy is −0.36186. Reaching zero would require at least −0.31239 for the',10.6)
text(.072,.46,'radial sum or −0.27202 for the imbalance. This example excludes exterior field energy.',10.6)
text(.072,.397,'B    /    A separate test for valence shells',13,ink,'bold')
text(.072,.369,'Conventional hydrogen in the spherical approximation, with radius in Bohr units',10,muted)
r=np.linspace(0,14,901)
for i,(title,one,two) in enumerate([('Enclosed charge / e',(1+2*r+2*r*r)*np.exp(-2*r),(1+r+r*r/2+r**4/8)*np.exp(-r)),
        ('Radial probability density',4*r*r*np.exp(-2*r),r*r*(2-r)**2*np.exp(-r)/8)]):
    a=axes(.108+.445*i,.157,.357,.14)
    a.set_title(title,loc='left',fontsize=10.5,color=ink,pad=10)
    a.plot(r,one,lw=2,label='1s',c=teal)
    a.plot(r,two,lw=1.8,label='2s',c=orange)
    a.set(xlim=(0,14),ylim=(-.02,1.04 if i==0 else .57),xlabel='Radius / $a_0$')
    a.legend(frameon=False,loc='upper right',ncol=2)
text(.072,.072,'Both enclosed charges decrease monotonically. The 2s radial density has two peaks and a node.',10.4)
text(.072,.049,'The switch model does not derive either hydrogen distribution. These are targets for a field calculation.',10.4,muted)
for ext in ('pdf','png'):
    fig.savefig(root/('reversal.'+ext),dpi=170)
