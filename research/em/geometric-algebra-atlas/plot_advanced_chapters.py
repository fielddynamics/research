"""Generate nine research diagrams from the second-pass models; no source images used."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from chapter_algebra_advanced import *
from geometry import plane
out=Path(__file__).resolve().parent/'figures'
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'white','axes.labelcolor':'#233349','text.color':'#233349','axes.titleweight':'bold','svg.fonttype':'none'})
def save(fig,n):
    fig.tight_layout(pad=2);fig.savefig(out/f'advanced-{n:02d}.svg',bbox_inches='tight');plt.close(fig)
fig,ax=plt.subplots(figsize=(7,3.3));ax.broken_barh([(0,16)],(2.7,.5),facecolors='#b4c4d4');ax.broken_barh([(16,4)],(2.7,.5),facecolors='#147d86');ax.broken_barh([(0,18)],(1.7,.5),facecolors='#b4c4d4');ax.broken_barh([(18,2)],(1.7,.5),facecolors='#8060ae');ax.set(yticks=[2,3],yticklabels=['Origin read','Full central block'],xticks=range(0,21,2),xlim=(0,20),xlabel='Hamiltonian moment order',title='Recursive tree versus diamond lattice');ax.text(8,3,'Exact agreement',ha='center',va='center');ax.text(16.2,3,'Loops',color='white',va='center');ax.text(8,2,'Exact agreement',ha='center',va='center');ax.text(18.2,2,'Loops',color='white',va='center');save(fig,1)
fig,ax=plt.subplots(figsize=(7,4));r=np.linspace(0,2.2,201);e=np.array([np.fft.fft(disk_gram(x)[0]).real for x in r]);
for j,label in [(0,'Common'),(1,'Contrast 1/5'),(2,'Contrast 2/4'),(3,'Contrast 3')]:ax.plot(r,e[:,j],label=label)
ax.set(xlabel='Disk-centre radius / disk radius',ylabel='Gram eigenvalue',title='Six-disk overlap: activation of contrast reads');ax.legend(frameon=False);save(fig,2)
fig,ax=plt.subplots(figsize=(7,3.7));t=np.linspace(0,np.pi,300);c=np.sqrt(1-.75*np.sin(2*t)**2);ax.plot(t,1-c,label='Weakest read');ax.plot(t,1+c,label='Second eigenvalue');ax.axhline(2,ls='--',c='.5',label='Six unchanged eigenvalues');ax.set(xticks=np.arange(5)*np.pi/4,xticklabels=['0','π/4','π/2','3π/4','π'],xlabel='Dimensionless sample separation',ylabel='Observation Gram eigenvalue',title='A second view can recover or repeat the hidden coordinate');ax.legend(frameon=False,ncol=2);save(fig,3)
fig,ax=plt.subplots(figsize=(7,4));
for n in range(2,9):
    k=np.arange(1,n);z=2*np.cos(k*np.pi/n);ax.scatter(z,np.full_like(z,n),s=48,label='Five hidden modes' if n==2 else None,color='#2563eb');
    if n%2==0:ax.scatter(0,n,s=125,facecolors='none',edgecolors='#0d9488',linewidths=1.8,label='One extra visible mode' if n==2 else None)
ax.set(xlabel='Exceptional spectral frequency',ylabel='Bonds per cube edge',title='Internal chain poles retain cycle-space inventory',yticks=range(2,9));ax.legend(frameon=False);save(fig,4)
keys,edges,B,f,g,w,X=lifted_pair();coords=np.array([k[1] for k in keys])@plane;fig,axs=plt.subplots(1,2,figsize=(8,3.8));
for ax,theta,title in zip(axs,[np.pi/2,np.pi],['Quadrature: unequal occupation','Opposition: uniform perimeter']):
    h=f+np.exp(1j*theta)*g;load=cycle_load(B,h)/(2*np.vdot(h,h).real)
    for z,(i,j,_) in enumerate(edges):
        if abs(f[z])+abs(g[z])>0:ax.plot(*coords[[i,j]].T,c='#b8c5d1' if abs(h[z])<1e-10 else '#2563eb',lw=.8+1.8*abs(h[z]),ls='--' if abs(h[z])<1e-10 else '-')
    mask=load>1e-10;ax.scatter(*coords[mask].T,s=1200*load[mask],color='#0d9488',edgecolors='white',zorder=4);ax.set_aspect('equal');ax.axis('off');ax.set_title(title,fontsize=10);ax.text(.5,-.04,f'Occupation-square sum = {load@load:.6f}',transform=ax.transAxes,ha='center')
fig.suptitle('Native adjacent-ring cycle loads (projected coordinates)');save(fig,5)
fig,ax=plt.subplots(figsize=(7,3.4));levels=['Face','Child','Grandchild'];ax.barh(levels,[1,3,10],label='Reflection-even',color='#2563eb');ax.barh(levels,[0,1,6],left=[1,3,10],label='Reflection-odd',color='#0d9488');ax.set(title='Proof 26 rotation-invariant contrasts: 14 + 7',xlabel='Independent directions',xticks=range(0,17,2));ax.legend(frameon=False);save(fig,6)
fig,axs=plt.subplots(1,2,figsize=(8,3.7));t=np.linspace(0,2*np.pi,361);R=.4;M=tangent(np.array([0,0,R]));ks=np.array([np.cos(t),np.zeros_like(t),np.sin(t)]).T
for a in [.1,.7]:
    v=np.array([np.vdot(gradient_symbol(a*k),M@gradient_symbol(a*k)).real/a**2 for k in ks]);axs[0].plot(t,v,label=f'a|k| = {a}')
axs[0].plot(t,np.einsum('ij,jk,ik->i',ks,M,ks),ls='--',label='Continuum');axs[0].set(xlabel='Angle to transverse axis (rad)',ylabel='Normalized tangent',title='Discrete angular response');axs[0].legend(frameon=False,fontsize=8)
for r in [.5,1,1.5]:axs[1].plot(r*np.sqrt(M[0,0])*np.cos(t),r*np.sqrt(M[2,2])*np.sin(t))
axs[1].set(xlabel='Transverse',ylabel='Longitudinal',title='Continuum equipotentials',aspect='equal');save(fig,7)
fig,ax=plt.subplots(figsize=(7,3.6));t=np.linspace(0,2*np.pi,361);c=1/6;ax.plot(t,np.sqrt(1-c*c)*np.sin(t)/(1+c*np.cos(t)),label='Equal coefficients in original rings');ax.plot(t,np.sin(t),ls='--',label='Equal coefficients in orthonormal basis');ax.axvline(np.arccos(-c),ls=':',color='.4');ax.set(xlabel='Relative phase (rad)',ylabel='Current / intrinsic maximum',title='Current maximum does not depend on ring basis');ax.legend(frameon=False);save(fig,8)
fig,ax=plt.subplots(figsize=(7,3.6));t=np.linspace(0,2*np.pi,361);x=np.sqrt(2/3)*np.cos(t[:,None]+2*np.pi*np.arange(3)/3); 
for a in [0,.15,.3]:
    y=np.array([trefoil_energy(a+p) for p in x]);ax.plot(t,y-y.mean(),label=f'Common amplitude {a:g}')
ax.set(xlabel='Contrast orientation (rad)',ylabel='Energy minus angular mean',title='Threefold anisotropy appears with common amplitude');ax.legend(frameon=False);save(fig,9)
