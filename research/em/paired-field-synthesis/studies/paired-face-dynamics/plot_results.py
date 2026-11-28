"""Generate three scientific figures from the inherited graph and verified data."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from native_h36 import native

HERE=Path(__file__).resolve().parent
OUT=HERE/'figures'; OUT.mkdir(exist_ok=True)
H,O,S,signs,F,C,base,W=native()
indices=[]
for chamber in range(2):
    order=[]
    for i in range(4):
        it=iter(range(3))
        for j in range(4): order.append(int(np.argmax(F[4*chamber+i][:,3 if i==j else next(it)])))
    indices.append(order)
a,b=indices
fig,axs=plt.subplots(1,2,figsize=(8.8,4.5),layout='constrained')
for ax,mat,title in zip(axs,[H[np.ix_(a,a)],H[np.ix_(a,b)]],['Within port-side group: L','Across port-side groups: N']):
    ax.imshow(-mat,cmap=ListedColormap(['#f1f5f9','#167d8d']),vmin=0,vmax=1)
    ax.set_xticks([1.5,5.5,9.5,13.5],['1','2','3','4']); ax.set_yticks([1.5,5.5,9.5,13.5],['1','2','3','4'])
    ax.set_xlabel('Source face'); ax.set_ylabel('Receiving face'); ax.set_title(title)
    for k in [3.5,7.5,11.5]: ax.axhline(k,color='#475569',lw=.7);ax.axvline(k,color='#475569',lw=.7)
fig.suptitle('Four-face blocks in native paired address order',fontweight='bold')
fig.savefig(OUT/'paired-blocks.svg');plt.close(fig)
r=json.loads((HERE/'results.json').read_text())
fig,axs=plt.subplots(2,1,figsize=(8.8,5),sharex=True,layout='constrained')
for ax,lab,col in zip(axs,['scalar','polar'],['#2563eb','#0d9488']):
    rows=r['origin_spectral_weights'][lab]; x=[z['frequency'] for z in rows]; y=[z['origin_weight'] for z in rows]
    ax.vlines(x,0,y,color=col,lw=2);ax.scatter(x,y,color=col,s=30);ax.set_ylabel('Spectral weight');ax.set_ylim(0,.55);ax.grid(alpha=.2);ax.set_title(lab.capitalize()+' Origin (one component)',loc='left')
axs[-1].set_xlabel('Dimensionless eigenfrequency');fig.suptitle('Exact Origin-visible spectral poles',fontweight='bold');fig.savefig(OUT/'origin-spectrum.svg');plt.close(fig)
fig,ax=plt.subplots(figsize=(8.8,2.8),layout='constrained')
for y,vals,labels in [(1,[3,12,21],['3 scalar','12 polar','21 invisible to Origin']),(0,[15,11,10],['15 Origin-visible','11 extra via ports','10 invisible to both'])]:
    start=0
    for j,(v,t) in enumerate(zip(vals,labels)):
        ax.barh(y,v,left=start,height=.6,color=['#2563eb','#0d9488','#64748b'][j]);ax.text(start+v/2,y,t,ha='center',va='center',color='white',fontsize=9);start+=v
ax.set_xlim(0,36);ax.set_yticks([0,1],['Filtered history','Origin history']);ax.set_xlabel('Complex state dimension');ax.set_title('Visibility depends on the read',fontweight='bold');ax.spines[['top','right','left']].set_visible(False);fig.savefig(OUT/'read-dimensions.svg');plt.close(fig)
