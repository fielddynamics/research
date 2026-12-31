from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
out=Path(__file__).resolve().parent
def data(tag):return np.genfromtxt(out/(tag+'.csv'),delimiter=',',names=True)
a,b,c,d=map(data,['real','mirror','lower','smaller'])
navy,teal,red,gray='#122d4a','#00786c','#cb5333','#697e97'
fig,ax=plt.subplots(3,1,figsize=(10.2,7.4),sharex=True,gridspec_kw={'height_ratios':[1.4,1,.65]})
fig.subplots_adjust(left=.135,right=.948,top=.827,bottom=.094,hspace=.62)
fig.text(.047,.925,'A real TIME perturbation grows into reversing core circulation',size=16,weight='bold',color=navy)
fig.text(.047,.879,'Isolated 134-coordinate cell    /    Signed Pascal background in both chambers    /    No imposed phase twist',size=10,color=gray)
for v,txt in zip(ax,['Rotating amplitude, square root of total power in the two rotating sectors','Core sector imbalance, positive minus negative power','Both triangular caps circulating in the indicated direction']):
    v.spines[:].set_visible(False)
    v.grid(axis='y',color='#e4e9ed',lw=.8)
    v.set_axisbelow(True)
    v.set_title(txt,loc='left',weight='bold',color=navy,size=11,pad=7)
    v.tick_params(length=0,pad=6,labelsize=9)
    v.set_xlim(0,160)
for m,label,color in [(c,'Load 0.30',gray),(d,'Load 0.40, 10× smaller seed',red),(a,'Load 0.40',teal)]:
    ax[0].semilogy(m['time'],np.sqrt(m['rotating']),label=label,color=color,lw=1.4)
t=np.linspace(20,93)
ax[0].semilogy(t,2.5e-5*np.exp(.0995054378*t),'--',color=navy,lw=1.2,label='Predicted growth slope')
ax[0].legend(fontsize=8,ncol=2,frameon=False,loc='upper left')
ax[0].set_yticks([1e-5,1e-3,1e-1,1])
for i,(m,n,col) in enumerate([(a,'A012',teal),(b,'A021 mirror',red)]):
    ax[1].plot(m['time'],m['core_imb'],color=col,label=n,lw=1.2)
    for j,mask in enumerate([m['minJ']>1e-8,m['maxJ']<-1e-8]):
        k=2*i+j
        ax[2].vlines(m['time'][mask],k-.35,k+.35,color=col,lw=.8)
        ax[2].text(161,k,str(mask.sum()),va='center',size=9,color=navy)
ax[1].legend(loc='upper left',frameon=False,ncol=2,fontsize=9)
ax[2].set_ylim(3.5,-.5)
ax[2].set_yticks(range(4),['A012  +','A012  −','A021  +','A021  −'])
ax[2].set_xlabel('Model time')
fig.savefig(out/'growth.png',dpi=165)
