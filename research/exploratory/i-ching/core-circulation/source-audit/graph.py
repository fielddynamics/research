import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
root=Path(__file__).resolve().parent
fig,axs=plt.subplots(2,1,sharex=True,figsize=(9,5.4))
fig.subplots_adjust(left=.09,right=.95,top=.78,bottom=.12,hspace=.46)
fig.text(.09,.915,'Equal TIME populations can immediately diverge',fontsize=16,weight='bold',color='#19324d')
fig.text(.09,.851,'Single closed cell  /  Initial total power 1  /  Only the initial phase of chamber B varies',color='#476479')
for a,title in zip(axs,['Signed TIME difference  Q','TIME sum  M  and total cell power']):
    a.spines[:].set_visible(False)
    a.set_xlim(0,8)
    a.grid(axis='y',color='#e7ecf0')
    a.tick_params(length=0,pad=6)
    a.set_title(title,loc='left',size=10,weight='bold',color='#19324d')
for name,s,col in [('quarter','+90°','#037a75'),('opposite','−90°','#c34c2d'),('inphase','0°','#49538c')]:
    d=np.loadtxt(root/(name+'.csv'),delimiter=',',skiprows=1).T
    axs[0].plot(d[0],d[3],label=s,color=col,lw=1.7)
    if name!='opposite':axs[1].plot(d[0],d[2],color=col,lw=1.6,label='±90°' if name=='quarter' else s)
axs[1].plot(d[0],d[1],color='#263341',lw=1.3,ls='--',label='Total')
axs[1].set_ylim(-.04,1.13)
axs[0].legend(frameon=False,loc='upper right',ncol=3,fontsize=9)
axs[1].legend(frameon=False,loc='center right',ncol=3,fontsize=9)
axs[1].set_xlabel('Model time')
fig.savefig(root/'phase-test.png',dpi=165)
