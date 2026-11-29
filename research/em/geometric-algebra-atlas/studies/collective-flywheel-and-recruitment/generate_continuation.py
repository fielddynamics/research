"""Generate data and diagrams from verified calculations; no experimental outcome is hardcoded."""
import csv,json
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import eigvals
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import continuation as c
import stage_vii as v7
ROOT=Path(__file__).parent; OUT=ROOT/'results'; FIG=ROOT/'figures';G=1.346462889394

def write(name,rows):
    with (OUT/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

rows=[]
for g in np.linspace(.6,1.95,136):
    a=c.full_branch(g);rows.append({k:a[k] for k in ['g','n','omega','h','hp','nprime','criterion','max_growth']})
write('full-stage-vii-stability.csv',rows)
gf=brentq(lambda g:c.branch_geometry(g)['criterion']-1,.8,.9); gl=brentq(lambda g:c.branch_geometry(g)['n']-1,.65,.7)
fig,ax=plt.subplots(2,1,figsize=(8,6),sharex=True,layout='constrained');x=[r['g'] for r in rows];ax[0].plot(x,[r['n'] for r in rows],color='#20639B');ax[0].set_ylim(.85,4);ax[0].set_ylabel('Total norm');ax[1].plot(x,[r['max_growth'] for r in rows],color='#BA5429');ax[1].set_ylabel('Max real Jacobian eigenvalue');ax[1].set_xlabel('Nonlinear gain g (dimensionless)');
for a in ax:a.axvline(gf,color='#657685',ls='--');a.grid(alpha=.15)
ax[0].scatter([gf],[c.branch_geometry(gf)['n']],c='#0E827F',zorder=4,label='Turning point');ax[0].legend();fig.suptitle('Inherited Stage VII: norm fold and full-cell spectral growth');fig.savefig(FIG/'full-stage-vii-stability.svg');plt.close(fig)
rows=[]; shells=[]; stability=[]; finals={};failures=[]
for fil in [True,False]:
    name='filtered' if fil else 'full';p=None
    for eta in np.linspace(.1,1,10):
        p=c.solve_network(3,eta,G,fil,previous=p);n=np.sum(abs(p['p'].reshape(-1,33))**2,axis=1)
        assert p['iteration_error']<2e-11 and p['residual']<2e-10
        rows.append(dict(interface=name,eta=eta,depth=3,cells=len(n),omega=p['omega'],norm=p['norm'],exterior_fraction=1-n[0]/n.sum(),edge=c.background_edge(eta,fil),residual=p['residual'],padded_residual=c.padded_residual(p)[1],iterations=p['iterations'],energy=p['energy']))
    for d in [3,4,5]:
        a=c.solve_network(d,1,G,fil,previous=p);p=a;n=np.sum(abs(a['p'].reshape(-1,33))**2,axis=1);e1,e2,_=c.schur_residual(a)
        for j in range(d+1):shells.append(dict(interface=name,depth=d,cells=len(n),shell=j,fraction=n[a['dist']==j].sum()/n.sum()))
        if d==5:finals[name]=dict(omega=a['omega'],norm=a['norm'],fraction_out=1-n[0]/n.sum(),residual=a['residual'],padding=c.padded_residual(a)[1],schur_exterior=e1,schur_root=e2,background_edge=c.background_edge(1,fil),max_exterior_gain=max(abs(a['g'][1:])))
        rows.append(dict(interface=name,eta=1,depth=d,cells=len(n),omega=a['omega'],norm=a['norm'],exterior_fraction=1-n[0]/n.sum(),edge=c.background_edge(1,fil),residual=a['residual'],padded_residual=c.padded_residual(a)[1],iterations=a['iterations'],energy=a['energy']))
        np.savez_compressed(OUT/f'{name}-depth-{d}-state.npz',state=a['p'],positions=np.array([k[1] for k in a['keys']]),sublattice=np.array([k[0] for k in a['keys']]),gains=a['g'],omega=a['omega'],eta=a['eta'])
    a=None
    for eta in np.linspace(.1,1,10):
        a=c.solve_network(1,eta,G,fil,previous=a)
        if np.min(abs(eta-np.array([.1,.5,1.])))<1e-8:
            e=eigvals(c.network_jacobian(a));stability.append(dict(interface=name,eta=eta,cells=5,max_real=e.real.max(),residual=a['residual']))
write('nonlinear-network-continuation.csv',rows);write('nonlinear-shell-norms.csv',shells);write('network-small-patch-stability.csv',stability)
summary=dict(fold=c.branch_geometry(gf),norm_one_lower=c.branch_geometry(gl),norm_one_lower_growth=c.full_branch(gl)['max_growth'],norm_one_original=c.branch_geometry(1.),finals=finals,perturbation={name:c.perturbative_coefficients(G,fil) for fil,name in [(True,'filtered'),(False,'full')]})
(OUT/'continuation-summary.json').write_text(json.dumps(summary,indent=2,default=float))
fig,ax=plt.subplots(1,2,figsize=(10,4),layout='constrained');
for name,col in [('filtered','#0E827F'),('full','#20639B')]:
    a=[r for r in rows if r['interface']==name and r['depth']==3][:10];ax[0].plot([r['eta'] for r in a],[100*r['exterior_fraction'] for r in a],'-o',ms=3,color=col,label=name);ax[1].plot([r['eta'] for r in a],[r['omega'] for r in a],'-o',ms=3,color=col,label=name+' stationary');ax[1].plot([r['eta'] for r in a],[r['edge'] for r in a],'--',color=col,label=name+' background edge')
ax[0].set(xlabel='Interface strength η',ylabel='Exterior norm (%)');ax[1].set(xlabel='Interface strength η',ylabel='Dimensionless frequency');
for a in ax:a.grid(alpha=.15);a.legend(fontsize=8)
fig.suptitle('Self-consistent Stage VII lattice continuation');fig.savefig(FIG/'stationary-network-branch.svg');plt.close(fig)
fig,ax=plt.subplots(1,2,figsize=(10,4),layout='constrained')
for name,col in [('filtered','#0E827F'),('full','#20639B')]:
    a=[r for r in shells if r['interface']==name and r['depth']==5];ax[0].semilogy([r['shell'] for r in a],[r['fraction'] for r in a],'-o',color=col,label=name);a=[r for r in rows if r['interface']==name and r['eta']==1][-3:];ax[1].semilogy([r['depth'] for r in a],[r['padded_residual'] for r in a],'-o',color=col,label=name)
ax[0].set(xlabel='Graph shell',ylabel='Fraction of total norm');ax[1].set(xlabel='Solved graph radius',ylabel='Padded exterior residual');
for a in ax:a.grid(alpha=.15);a.legend()
fig.suptitle('Localization and exterior residual under domain refinement');fig.savefig(FIG/'stationary-tail-convergence.svg');plt.close(fig)
print(json.dumps(summary,indent=2,default=float))
