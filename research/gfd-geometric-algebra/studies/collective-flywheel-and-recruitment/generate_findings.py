"""Reproduce numerical observations and figures; use only inherited model coefficients."""
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.optimize import brentq
from scipy.linalg import expm
from collective_algebra import *
import stage_vii as v7

def write(name,rows):
    with open('results/'+name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

rows=[]
for fil in [False,True]:
    A,keys,dist=patch(4,fil)
    for label,a,delay in [('loaded',[0,1,-4/15],0),('rowclosed',[0,1,0],int(fil)),('double-dark',late,2 if fil else 0)]:
        x=prep(a);arr=first_arrivals(A,dist,x,12);err=check_path(A,keys,dist,x,fil,delay)
        for d,(p,k) in arr.items():rows.append(dict(interface='filtered' if fil else 'full',preparation=label,shell=d,cells=int(sum(dist==d)),amplitude_order=p,power_order=2*p,power_coefficient=k,path_relative_error=err[d-1]))
write('shell-arrivals',rows)
A,keys,dist=patch(5,True);counts=path_counts(keys,dist);gram=[]
for d,c in counts.items():
    T=np.array(list(c.values()));G=T.T@T;gram.append(dict(shell=d,cells=int(sum(dist==d)),rows=len(T),diagonal=G[0,0],offdiagonal=G[0,1],contrast=G[0,0]-G[0,1],common=G[0,0]+3*G[0,1]))
write('path-gram',gram)
branch=[]
for g in np.linspace(.05,1.95,191):
    with np.errstate(invalid='ignore'): a=v7.branch(g)
    u,v,w=a['x'];m=u-v/3
    branch.append(dict(gain=g,valid=int(a['n']>0),norm=a['n'],omega=a['omega'],m=m,v=v,w=w,xi=branch_recruitment(g),growth_squared=a['growth_sq']))
write('nonlinear-branch',branch)
g=brentq(branch_recruitment,1.2,1.5);a=v7.branch(g)
write('nonlinear-crossing',[dict(gain=g,norm=a['n'],omega=a['omega'],u=a['x'][0],v=a['x'][1],w=a['x'][2],growth_squared=a['growth_sq'],core_fraction=a['core'])])
plt.rcParams.update({'font.size':10,'svg.fonttype':'none','axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(figsize=(8,4.2));A=np.array(M,float);times=np.linspace(0,6,500)
for label,a in [('Bright',[0,1,-4/15]),('Row-closed',[0,1,0]),('Double-dark',late)]:
    a=np.array(a,float).ravel();a/=np.sqrt(a@np.array(Gm,float)@a); y=np.array([complex((np.array(h,float)@expm(-1j*A*t)@a)[0]) for t in times]);ax.plot(times,abs(y)**2,label=label)
ax.set(xlabel='Dimensionless time',ylabel='Filtered coherent record |3m+6w|²',title='Identical geometry, three launch histories');ax.legend(frameon=False);fig.tight_layout();fig.savefig('figures/collective-read-histories.svg');plt.close(fig)
fig,ax=plt.subplots(figsize=(7.6,4.3));g=np.array([r['gain'] for r in branch]);xi=np.array([r['xi'] for r in branch]);valid=np.array([r['valid'] for r in branch],bool);ax.plot(g[valid],xi[valid],label='Positive-norm branch');ax.plot(g[~valid],xi[~valid],ls=':',label='No positive-norm state');ax.axhline(0,color='0.4',lw=1);ax.axvline(brentq(branch_recruitment,1.2,1.5),ls='--',color='0.4');ax.set(xlabel='Inherited nonlinear gain',ylabel='Full-interface anisotropy coefficient Xi',title='Self-consistent isolated branch: angular reversal');ax.legend(frameon=False);fig.tight_layout();fig.savefig('figures/nonlinear-recruitment-crossing.svg');plt.close(fig)
fig,ax=plt.subplots(figsize=(7.6,4.3));
for label in ['loaded','rowclosed','double-dark']:
    data=[r for r in rows if r['interface']=='filtered' and r['preparation']==label];ax.plot([r['shell'] for r in data],[r['power_order'] for r in data],marker='o',label=label)
ax.set(xticks=range(1,5),xlabel='Graph-distance shell',ylabel='Leading power of t in squared norm',title='Internal transit delays accumulate across the diamond network');ax.legend(frameon=False);fig.tight_layout();fig.savefig('figures/multishell-onset.svg');plt.close(fig)
fig,ax=plt.subplots(figsize=(7.6,4.3));ax.plot([r['shell'] for r in gram],[r['common'] for r in gram],marker='o',label='Common launch');ax.plot([r['shell'] for r in gram],[r['contrast'] for r in gram],marker='o',label='Zero-sum launch');ax.set(xticks=range(1,6),xlabel='Shell',ylabel='Integer path Gram eigenvalue',title='Coherent paths distinguish common and contrast launches');ax.legend(frameon=False);fig.tight_layout();fig.savefig('figures/path-interference.svg');plt.close(fig)
