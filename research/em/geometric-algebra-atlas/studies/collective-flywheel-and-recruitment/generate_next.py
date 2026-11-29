"""Regenerate numerical tables and two figures; optional dense 41-cell spectra."""
import json,sys
import numpy as np
from scipy.linalg import eigvals
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import next_algebra as a
import continuation as c
R=Path(__file__).parent; F=a.fold_constants();rows=[];N0=F['N']
for delta in np.logspace(-6,-2,17):
    lo,hi=a.two_branches(N0+delta);rows.append([delta,lo,hi,a.effective_energy(N0+delta,hi)-a.effective_energy(N0+delta,lo),np.sqrt(np.linalg.eigvalsh(a.constrained_blocks(lo)[2])[-1])])
rows=np.array(rows);np.savetxt(R/'results/fold-scaling.csv',rows,delimiter=',',header='delta_norm,lower_gain,upper_gain,energy_difference,growth_rate',comments='')
fig,ax=plt.subplots(1,2,figsize=(10,4),layout='constrained');g=np.linspace(.63,1.1,250);ax[0].plot(g,[a.effective_energy(1,x) for x in g],color='#20639B');l,h=a.two_branches(1.);ax[0].scatter([l,h],[a.effective_energy(1,l),a.effective_energy(1,h)],c=['#BA5429','#0E827F']);ax[0].set(xlabel='Gain parameter',ylabel='Constrained energy',title='Equal-norm energy landscape');ax[1].loglog(rows[:,0],rows[:,3],label='Energy difference',color='#0E827F');ax[1].loglog(rows[:,0],F['barrier_coefficient']*rows[:,0]**1.5,'--',label='Fold asymptote');ax[1].set(xlabel='Norm excess above fold',ylabel='Energy difference',title='Three-halves scaling');ax[1].legend();
for t in ax:t.grid(alpha=.15)
fig.savefig(R/'figures/flywheel-energy-landscape.svg');plt.close(fig)
summary={'fold':F,'equal_norm':{},'exterior':{},'weak_coupling':{},'spectra':{}}
fig,ax=plt.subplots(1,2,figsize=(10,4),layout='constrained')
for fil in [True,False]:
    name='filtered' if fil else 'full';col='#0E827F' if fil else '#20639B';sol=a.load_state(fil);s=a.effective_source(sol);q=a.exterior_bound(sol);p=a.equal_norm(1.340901454,fil);np.savez_compressed(R/'results'/f'equal-norm-{name}.npz',state=p['p'],gains=p['g'],omega=p['omega'],root_gain=p['root_gain']);summary['equal_norm'][name]=dict(g=p['root_gain'],norm=p['norm'],omega=p['omega'],exterior_fraction=1-np.linalg.norm(p['p'][:33])**2/p['norm'],residual=p['residual'],padding=c.padded_residual(p)[1]);summary['weak_coupling'][name]=a.fixed_norm_weak_coefficients(1.346462889394,fil);summary['exterior'][name]=dict(gap=q['gap'],alpha=q['alpha'],source_norm=s['source_norm'],monopole=s['monopole'],dipole_norm=np.linalg.norm(s['dipole']),dipole_real=s['dipole'].real.tolist(),dipole_imag=s['dipole'].imag.tolist(),bulk_residual=s['bulk_residual'],mass=s['d']**2-16*s['b']**2,formal_length=4*abs(s['b'])/np.sqrt(s['d']**2-16*s['b']**2))
    np.savez_compressed(R/'results'/f'effective-source-{name}.npz',source=s['f'],origin=s['o'],positions=s['coords'],shell=s['dist']);ax[0].semilogy(q['shells'],q['actual'],'-o',color=col,label=name);ax[0].semilogy(q['shells'],q['bound'],'--',color=col,alpha=.65);k=np.linspace(0,.8,100);ax[1].plot(k,[abs(np.exp(-1j*t*s['coords']@np.array([1.,0,0]))@s['f']) for t in k],color=col,label=name);ax[1].plot(k,k*abs(s['dipole'][0]),'--',color=col,alpha=.65)
    path=R/'results'/f'full-jacobian-{name}-41cells.npz'
    if '--dense' in sys.argv:
        e=eigvals(c.network_jacobian(a.load_state(fil,3)));np.savez_compressed(path,eigenvalues=e)
    e=np.load(path)['eigenvalues'];summary['spectra'][name]=dict(dim=len(e),max_real=max(e.real),count_above_1e_6=int(sum(e.real>1e-6)))
ax[0].set(xlabel='Graph distance',ylabel='Cumulative exterior amplitude norm',title='Actual tail and conservative bound');ax[1].set(xlabel='Momentum along x',ylabel='Scalar source magnitude',title='Zero monopole, linear dipole onset');
for t in ax:t.grid(alpha=.15);t.legend()
fig.savefig(R/'figures/exterior-screening-and-source.svg');plt.close(fig)
(R/'results/next-algebra-summary.json').write_text(json.dumps(summary,indent=2,default=float)+'\n');print(json.dumps(summary,indent=2,default=float))
