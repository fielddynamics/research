"""Plot residual pair differences. The six-case fit uses the first three pairs."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np
from background import HERE,g

rows=g.read(HERE/'pairs.csv')
ink='#102e47'
muted='#466074'
teal='#007569'
rust='#b54b21'
fig=plt.figure(figsize=(12,6.6),facecolor='#f7f9fb')
def write(x,y,t,size=11,c=ink,bold=False):
    fig.text(x,y,t,fontsize=size,color=c,weight='bold' if bold else 'normal',va='center')
write(.06,.934,'PROOF 32     /     TEST 93                                         NUCLEAR SHELL CLOSURE LAB',10,teal,True)
write(.06,.85,'The six-nucleus fit reverses sign in the next shell',22,ink,True)
write(.06,.785,'Each row compares two mixed binding differences after subtracting the fixed symmetry term.',12,muted)
ax=fig.add_axes([.213,.247,.714,.403])
ax.axhspan(-.5,1.5,color='#fff0e6')
ax.axvline(0,c=ink,lw=1)
ax.axhline(1.5,c=muted,ls=':',lw=1)
names=['Ne-20  −  Ca-40','Mg-24  −  Ar-36','Si-28  −  S-32','Ti-44  −  Ni-56','Cr-48  −  Fe-52']
for i,row in enumerate(rows):
    u,v=float(row['required']),float(row['frozen_six_fit'])
    y=4-i
    ax.plot([u,v],[y,y],color='#9bb1c0',lw=2,zorder=2)
    for point,clr,sym,direction in [(u,teal,'o',1 if u>v else -1),(v,rust,'D',1 if v>u else -1)]:
        ax.scatter(point,y,c=clr,s=65,marker=sym,zorder=5)
        ax.text(point+direction*.13,y,f'{point:+.3f}',ha='left' if direction>0 else 'right',va='center',color=clr,fontsize=10,weight='bold')
ax.set(xlim=(-3.65,3.45),ylim=(-.5,4.5),yticks=range(5),yticklabels=names[::-1],xticks=range(-3,4))
ax.tick_params(axis='both',length=0,labelcolor=ink,labelsize=10,pad=8)
for s in ax.spines.values():
    s.set_visible(False)
ax.grid(axis='x',color='#dce6eb',zorder=0)
ax.set_axisbelow(True)
ax.set_xlabel('Residual difference (MeV)',labelpad=6,color=muted)
write(.214,.708,'●  AME2020 residual',11,teal,True)
write(.469,.708,'◆  Two-term fit to the first three pairs',11,rust,True)
fig.add_artist(Line2D([.06,.94],[.127,.127],transform=fig.transFigure,c='#c9d7de'))
write(.06,.082,'The shaded rows use the original fitted coefficients. Each pair mismatch forces at least half its magnitude onto one nucleus.',10,muted)
write(.06,.039,'The fit combines a projected bilinear term and a raw cubic term. The proof allows an independent midpoint for each pair.',10,muted)
for ext in ['png','pdf']:
    fig.savefig(HERE/('two-shells.'+ext),dpi=160)
