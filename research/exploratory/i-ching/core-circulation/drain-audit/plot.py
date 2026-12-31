from pathlib import Path
def read(tag):return np.loadtxt(Path(__file__).with_name(tag+'.csv'),delimiter=',',skiprows=1).T
import numpy as np
import matplotlib.pyplot as plt
p=read('long_plus')
ink='#182f45'
teal='#007e79'
rust='#bc4820'
fig,axs=plt.subplots(3,1,figsize=(10,6.5),sharex=True,gridspec_kw={'height_ratios':[1,1.1,1.15]})
fig.subplots_adjust(left=.165,right=.93,top=.80,bottom=.1,hspace=.72)
fig.text(.036,.932,'Winding survives a larger lattice. Simultaneous inflow does not in this run.',size=13.6,weight='bold',color=ink)
fig.text(.036,.879,'Prepared +120° TIME mode    /    Open diamond lattice    /    One 12-link circuit around [111]',color='#44596c',size=10)
for ax in axs:
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,labelsize=9,pad=6)
    ax.grid(axis='y',color='#e4e9ed')
    ax.set_axisbelow(True)
    ax.set_xlim(0,24)
    ax.set_xticks(np.arange(0,25,2))
for ax,title in zip(axs,['Phase winding of the projected TIME field, 41 cells','Samples with matching current direction on all 12 links','Samples with a directed loop, inward current and positive waist flow']):
    ax.set_title(title,loc='left',fontsize=11,color=ink,weight='bold',pad=9)
axs[0].scatter(p[0],p[8],s=5,color=teal)
axs[0].set_yticks([-4,-1,2,5])
axs[0].set_ylim(-5,6)
tags=['long_plus','wide_plus','long_linear','wide_linear']
for ax,k in zip(axs[1:],[1,2]):
    for i,tag in enumerate(tags):
        y=read(tag)
        d=y[7]!=0
        if k==2:d&=(y[3]>1e-8)&(y[4]>1e-8)
        ax.vlines(y[0,d],i-.34,i+.34,color=teal if i<2 else rust,lw=1.4)
        ax.text(24.4,i,str(sum(d)),va='center',size=10,weight='bold',color=ink)
    ax.set_yticks(range(4),['41 cells, contact','83 cells, contact','41 cells, linear','83 cells, linear'])
    ax.set_ylim(3.5,-.5)
axs[2].set_xlabel('Model time')
fig.savefig('winding.png',dpi=160)
