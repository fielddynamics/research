"""Report figures, generated only from exported solver tables."""
import matplotlib
matplotlib.use('Agg')
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from pathlib import Path
p=Path('results')
teal='#00685F';ink='#12344A';rust='#AC4328';stone='#4F6772'
plt.rcParams.update({'font.size':9,'font.family':'DejaVu Sans','text.color':ink,
        'axes.labelcolor':ink,'xtick.color':stone,'ytick.color':stone,'axes.spines.top':False,
        'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#bcccd4','pdf.fonttype':42})
def chart(a):
    a.grid(axis='y',color='#d3dfe3',lw=.5);a.set_axisbelow(True);a.tick_params(length=0,pad=5)
def read(name):return np.genfromtxt(p/(name+'.csv'),dtype=None,encoding='utf-8',delimiter=',',names=True)
def save(f,name):
    f.savefig(p/(name+'.pdf'),bbox_inches='tight',pad_inches=.035)
    plt.close(f)
f,a=plt.subplots(figsize=(6.1,2.17))
d=read('direction');x=d['phase_degrees'];chart(a)
a.plot(x,d['flow_a'],color=teal,lw=2.3,label='Outflow on each side')
a.plot(x,d['polar_into_a'],color=rust,lw=1.85,label='Signed transfer into A',ls='--')
a.set_ylabel('Current in model units');a.set_xlabel('Relative phase of the two inputs  (degrees)')
a.set_xticks([-180,-90,0,90,180]);a.set_xlim(-180,180)
a.axhline(0,lw=.85,color=ink)
a.set_ylim(-.17,.30);a.set_yticks([-.133333,0,.133333,.266667],['−2/15','0','2/15','4/15'])
for xi in [-90,90]:
    a.axvline(xi,lw=.9,ls=':',color=stone)
    a.scatter([xi],[2/15],s=62,color=teal,zorder=4)
    a.scatter([xi],[np.sign(xi)*2/15],s=22,color=rust,edgecolors='white',lw=.85,zorder=5)
a.legend(loc='lower center',ncol=2,bbox_to_anchor=(.5,.99),frameon=False)
save(f,'direction')
f,a=plt.subplots(figsize=(6.2,2.14));d=read('frequency');chart(a)
x=d['frequency'];q=d['share_a'];mask=(x>=1.22)&(x<=1.62)
a.plot(x[mask],q[mask],color=teal,lw=2.2,label='A outlet fraction')
a.axhline(.5,lw=1,c=ink,ls='--')
a.set_xlabel('Drive frequency in graph units');a.set_ylabel('Fraction leaving on side A')
a.set_xticks([1.24,1.32,1.384,1.46,1.56]);a.set_xlim(1.22,1.62)
a.set_ylim(.115,.915);a.set_yticks([.2,.5,.8]);a.yaxis.set_major_formatter(PercentFormatter(1))
a.axvspan(1.32041329,1.38427794,color='#F9E9E0',zorder=0)
for i,j in [(1.35622067,.2),(1.56155281,.8)]:a.scatter([i],[j],color=rust,zorder=4)
a.text(1.375,.185,'20% at 1.35622',ha='left',va='center',color=rust,weight='bold')
a.text(1.555,.849,'80% at 1.56155',ha='right',color=rust,weight='bold')
save(f,'resonance')
