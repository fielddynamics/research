import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
def load(name):
    return np.loadtxt(name+'.csv',delimiter=',',skiprows=1).T
p=load('plus')
l=load('linear')
t=p[0]
fig,axes=plt.subplots(3,1,figsize=(10.8,6.8),sharex=True,gridspec_kw={'height_ratios':[3,3,1.3]})
fig.subplots_adjust(top=.805,bottom=.11,left=.093,right=.956,hspace=.52)
fig.text(.093,.93,'The core keeps turning while flow through the waist reverses',size=17,weight='bold',color='#16324b')
fig.text(.093,.882,'Chiral 111 release   /   Isolated GFD cell   /   All currents in thousandths of a power unit per model time',size=10,color='#426275')
for ax in axes:
    ax.spines[:].set_visible(False)
    ax.grid(axis='y',color='#dde5ed',lw=.7)
    ax.set_xlim(0,8)
    ax.tick_params(length=0,labelsize=9,pad=5)
    ax.yaxis.set_major_locator(MaxNLocator(4))
a,b,c=axes
a.set_title('Mean current per edge on each triangular cap',loc='left',weight='bold',size=11)
a.plot(t,p[5]*1e3,color='#147c78',lw=2,label='Positive axes')
a.plot(t,p[6]*1e3,color='#ec7241',lw=1.4,dashes=[3,2],label='Negative axes')
a.legend(loc='upper left',ncol=2,frameon=False,fontsize=9)
b.set_title('Net current across the six edges between caps',loc='left',weight='bold',size=11)
b.plot(t,p[4]*1e3,color='#22629a',lw=1.7,label='Contact on')
b.plot(t,l[4]*1e3,color='#bb482e',lw=1.5,ls='--',label='Contact off')
b.legend(loc='upper left',ncol=2,frameon=False,fontsize=9)
c.set_title('Samples with inlet, waist and outlet currents aligned during co-rotation',loc='left',weight='bold',size=11)
for r,s,name,color in [(1,1,'A → B','#147c78'),(0,-1,'B → A','#c54c20')]:
    mask=(p[12]!=0)&(p[11]==s)&(p[4]*s>1e-8)
    c.vlines(t[mask],r-.29,r+.29,color=color,lw=1.6)
    c.text(8.06,r,str(mask.sum()),va='center',size=10,color=color,weight='bold')
c.set_yticks([0,1],['B → A','A → B'])
c.set_xlabel('Model time')
fig.savefig('hourglass.png',dpi=160)
