"""Generate reported values and vector diagrams from the verified calculations."""
import numpy as np, json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
import twelve_direction as t
p=Path(__file__).parent
plt.rcParams.update({'svg.fonttype':'none','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
# true axial projection: nearest projected positions overlap short second-neighbour directions
n=np.ones(3)/np.sqrt(3); u=np.array([1,-1,0])/np.sqrt(2); v=np.cross(n,u); B=np.column_stack([u,v]); q=t.Q@B; s=t.S@B
fig,ax=plt.subplots(figsize=(6,5)); ax.set_aspect('equal');ax.axis('off')
for z in q:
    col='#315ca8' if np.linalg.norm(z)>2 else '#8b5bb5';ax.plot([0,z[0]],[0,z[1]],color=col,lw=1.5);ax.scatter(*z,s=120,facecolors='white',edgecolors=col,linewidths=1.5)
for z in s:
    ax.scatter(*z,s=42,color='#14877e',zorder=5)
ax.set_title('Four active ports and twelve second-neighbour displacements',fontsize=13,pad=12)
ax.text(0,-3.15,'Axial projection: green = first neighbours (including one at centre)\nBlue and violet = second neighbours, all at equal 3D distance',ha='center',va='top',fontsize=9);ax.set_xlim(-3.6,3.6);ax.set_ylim(-3.85,3.35);fig.savefig(p/'figures/actual-axial-projection.svg',bbox_inches='tight');plt.close(fig)
# actual screening curve and asymptote
fig,ax=plt.subplots(figsize=(7,4)); out={}
for f,label,col in [(True,'Filtered','#147e80'),(False,'Full','#365ca8')]:
    e=t.scalar_edge(f); out[label]=e; de=np.geomspace(1e-5,.03,100); lens=np.array([t.scalar_length(e['omega']+x,f) for x in de]);ax.loglog(de,lens,label=label,color=col);ax.loglog(de,np.sqrt(e['D']/de),'--',color=col,alpha=.6)
ax.axhline(np.sqrt(3),color='#777',ls=':',label='Nearest-neighbour bond length');ax.set(xlabel='Detuning above scalar band edge',ylabel='Formal screening length (a = 1)',title='Long-range limit of the native scalar response');ax.legend();fig.tight_layout();fig.savefig(p/'figures/screening-length.svg');plt.close(fig)
rows=t.fft_norms([.16,.08,.04,.02],192);out['reciprocal_grid_192']=rows.tolist();out['unit_source_norm_coefficient']=1/(128*np.pi)
fig,ax=plt.subplots(figsize=(7,4));ax.loglog(rows[:,0],rows[:,1],'o-',label='Unit point source');ax.loglog(rows[:,0],rows[:,2],'o-',label='Nearest-neighbour difference');ax.loglog(rows[:,0],1/(128*np.pi*rows[:,0]),'--',label='Monopole asymptote');ax.set(xlabel='Inverse screening length κ',ylabel='Squared response norm',title='Monopole and dipole have different infrared behaviour');ax.legend();fig.tight_layout();fig.savefig(p/'figures/source-infrared.svg');plt.close(fig)
# nonlinear star, use slightly oblique projection to avoid coincident edges
fig,ax=plt.subplots(figsize=(6.5,4.7));ax.set_aspect('equal');ax.axis('off');n=np.array([.7,.4,1.]);n/=np.linalg.norm(n);u=np.cross(n,[0,1,0]);u/=np.linalg.norm(u);v=np.cross(n,u);xy=-t.S@np.column_stack([u,v]);
for i in range(4):
    for j in range(i+1,4):ax.plot(*xy[[i,j]].T,color='#365ca8',lw=2)
for i,z in enumerate(xy):ax.scatter(*z,s=230,facecolor='white',edgecolor='#365ca8',linewidth=2,zorder=3);ax.text(z[0],z[1],str(i+1),ha='center',va='center',zorder=4)
ax.scatter(0,0,s=500,color='#14877e',zorder=5);ax.text(0,0,'μ',color='white',ha='center',va='center',fontsize=13,zorder=6);ax.set_title('One tetrahedral capacity shared by six edge fluxes',fontsize=13);ax.text(0,-2.05,'R² = sum of six squared potential differences / (16 a² a₀²)\nOne μ(R) controls all six edges, not six independent gains.',ha='center',va='top',fontsize=9);ax.set_ylim(-2.65,1.9);fig.savefig(p/'figures/shared-vacancy-star.svg',bbox_inches='tight');plt.close(fig)
(p/'results/derived-values.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
