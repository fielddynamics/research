from summarize import *
import matplotlib.pyplot as plt
a,b,e,z=map(load,['base','small','nonlinear','unperturbed'])
ink='#182f45'
teal='#007769'
red='#c54721'
fig,axs=plt.subplots(3,1,figsize=(10.6,7.6),gridspec_kw={'height_ratios':[1.25,1.05,.8]})
fig.subplots_adjust(top=.826,bottom=.09,left=.12,right=.937,hspace=.69)
fig.text(.06,.936,'The rotating Pascal background amplifies a small chamber difference',size=15,weight='bold',color=ink)
fig.text(.06,.886,'One cell    /    Load 0.40    /    Real A012 perturbation    /    No imposed phase or external drive',size=10,color='#496078')
for ax,title in zip(axs,['Gain of the same small inversion-odd perturbation','Inversion-odd amplitude in the full nonlinear engine','Samples with co-rotation and aligned inlet, waist and outlet currents']):
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,pad=6,labelsize=9)
    ax.grid(axis='y',color='#dfe7ec',lw=.7)
    ax.set_axisbelow(True)
    ax.set_title(title,loc='left',weight='bold',size=11,pad=8,color=ink)
    ax.set_xlim(0,300)
for y,col,name in [(e,teal,'Evolving, initially symmetric background'),(z,'#72798e','Unperturbed Pascal background')]:
    axs[0].semilogy(y['time'],y['gain'],label=name,color=col,lw=1.8)
axs[0].set_ylim(.5,1e7)
axs[0].set_yticks([1,1e2,1e4,1e6])
axs[0].legend(frameon=False,fontsize=9,loc='upper left')
for y,col,name in [(a,teal,'Original difference'),(b,red,'10× smaller difference')]:
    axs[1].semilogy(y['t'],y['oddNorm'],color=col,label=name,lw=1.65)
axs[1].legend(frameon=False,fontsize=9,loc='upper left')
axs[1].set_yticks([1e-5,1e-3,1e-1,1])
_,f,r=counts(a)
for k,mask,col in [(1,f,teal),(0,r,red)]:
    axs[2].vlines(a['t'][mask],k-.28,k+.28,color=col,lw=1.05)
    axs[2].text(1010,k,str(mask.sum()),color=col,weight='bold',va='center')
axs[2].set_xlim(0,1000)
axs[2].set_yticks([0,1],['B → A','A → B'])
axs[2].set_xlabel('Model time  ·  Bottom panel extends to 1,000')
axs[2].axvspan(500,1000,color='#eff2f6',zorder=-1)
axs[2].text(750,1.4,'Single solver beyond 500',ha='center',size=8,color='#555e71')
axs[2].set_ylim(-.5,1.66)
fig.savefig(Path(__file__).with_name('comparison.png'),dpi=160)
