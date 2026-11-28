"""Rebuild the visual atlas from recorded observations (no simulations)."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parent
plt.rcParams.update({'svg.fonttype':'none','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.alpha':.18})
COLORS={'full':'#245c9c','filtered':'#b05c38'}
def read(n):
    return pd.read_csv(ROOT/'results'/f'E{n:02}.csv')
def figure(title,x,y):
    f,a=plt.subplots(figsize=(8.2,4.4));a.set(title=title,xlabel=x,ylabel=y);return f,a
def save(fig,name):
    fig.tight_layout(pad=1.5);fig.savefig(ROOT/'figures'/f'{name}.svg',bbox_inches='tight');plt.close(fig)
def main():
    d=read(3);f,a=figure('E03 · Origin spectral support in H36','Dimensionless eigenenergy','Spectral projector weight')
    a.bar(d.energy-.035,d.scalar,width=.07,label='Scalar coordinate',color='#245c9c');a.bar(d.energy+.035,d.directional,width=.07,label='Three directional coordinates',color='#0b8a83');a.legend();save(f,'01-origin-spectral-support')
    d=read(15);f,a=figure('E15 · Phase-controlled Origin response','Phase step between labelled neighbours (rad)','Peak observed power / axial magnitude')
    for v,g in d.groupby('interface'):
        a.plot(g.phase_step,g.peak_scalar,'o-',color=COLORS[v],label=f'{v}: scalar');a.plot(g.phase_step,g.peak_axial,'s--',color=COLORS[v],label=f'{v}: axial')
    a.legend(ncol=2);save(f,'02-neighbour-phase-selection')
    d=read(21);f,a=figure('E21 · Stationary branch landscape (Stage VII)','Inherited gain g','Candidate squared norm');valid=d.state_exists.astype(bool)
    a.scatter(d.loc[~valid,'gain'],d.loc[~valid,'candidate_norm'],marker='x',color='#b05c38',label='Negative candidate norm');a.plot(d.loc[valid,'gain'],d.loc[valid,'candidate_norm'],'o-',color='#245c9c',label='Verified stationary branch');a.set_yscale('symlog',linthresh=.8);a.legend();save(f,'03-stationary-branch')
    d=read(22);f,a=figure('E22 · Loading and departure from the balanced vortex','Added trial amplitude','Minimum fidelity over observation window')
    for v,g in d.groupby('protocol'):a.plot(g.amplitude,g.min_fidelity,'o-',label=v.replace('_',' '),ms=3)
    a.set_ylim(0,1.04);a.legend();save(f,'04-nonlinear-loading')
    d=read(31);f,a=figure('E31 · Where interaction-energy ledger power accumulates','Hierarchical component','Fraction of time-integrated squared ledger norm')
    names=['common','face','channel','pair'];g=d.groupby('interface')[names].sum();g=g.div(g.sum(axis=1),axis=0);x=np.arange(4)
    for j,(v,r) in enumerate(g.iterrows()):a.bar(x+(j-.5)*.34,r,width=.34,color=COLORS[v],label=v)
    a.set_xticks(x,names);a.legend();save(f,'05-ledger-hierarchy')
    d=read(34);f,a=figure('E34 · Empirical dimension of centered ledger trajectories','Principal components retained','Fraction of variance captured')
    for (v,l),g in d.groupby(['interface','launch']):a.plot(g['index'],g.cumulative,label=f'{v}: {l}',color=COLORS[v],linestyle={'in_phase':'-','quadrature':'--','single':':'}[l])
    a.set_xlim(1,15);a.set_ylim(.5,1.005);a.legend(ncol=2,fontsize=8);save(f,'06-ledger-empirical-rank')
    d=read(37);f,a=figure('E37 · Held-out ledger compression','Coefficients retained','Held-out power retained')
    for v,g in d.groupby('basis'):a.plot(g.retained,g.heldout_fraction,'o-',label=v)
    a.legend();save(f,'07-ledger-compression')
    d=read(41);f,a=figure('E41 · Ordered Bloch bands along the body diagonal','Dimensionless momentum magnitude','Dimensionless eigenenergy')
    for v,g in d[d.direction=='body'].groupby('interface'):
        for _,b in g.groupby('band'):a.plot(b.k,b.energy,color=COLORS[v],lw=.65,alpha=.7)
        a.plot([],[],color=COLORS[v],label=v)
    a.legend();save(f,'08-bloch-bands')
    d=read(44);f,a=figure('E44 · Lowest-band stiffness and directional differences','Dimensionless momentum magnitude','(E(k) − E(0)) / k²')
    for (v,n),g in d.groupby(['interface','direction']):a.semilogx(g.k,g.stiffness,label=f'{v}: {n}',color=COLORS[v],linestyle={'axis':'-','face':'--','body':':'}[n])
    a.legend(ncol=2,fontsize=8);save(f,'09-continuum-stiffness')
    d=read(48);f,a=figure('E48 · Loss of E=2 degeneracy away from filtered endpoint','Full overlap mixing fraction (sensitivity only)','Eigenvalues within 10⁻⁸ of 2')
    for k,g in d.groupby('k'):a.plot(g.full_fraction,g.near_two,'o-',label=f'|k|={k:g}',ms=3)
    a.legend();save(f,'10-interface-sensitive-degeneracy')
if __name__=='__main__':main()
