"""Render observations from results.json; requires matplotlib."""
from pathlib import Path
import json
import numpy as np
import matplotlib.pyplot as plt
ROOT=Path(__file__).parent
r=json.loads((ROOT/'results.json').read_text())
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none'})
a=r['EM04']['transition_blocks']; x=[v['frequency'] for v in a]; y=[v['frobenius_strength'] for v in a]
fig,ax=plt.subplots(figsize=(8,4));ax.stem(x,y,basefmt=' '); ax.annotate('Five exact exchange doublets: √5',xy=(2,np.sqrt(5)),xytext=(4,2.15),arrowprops={'arrowstyle':'->'});ax.set(xlabel='Dimensionless energy gap',ylabel='Frobenius norm of charge-transition block',title='H36 chamber-odd optical transition spectrum');ax.grid(alpha=.2);fig.tight_layout();fig.savefig(ROOT/'figures/charge-transition-spectrum.svg');plt.close(fig)
t=np.linspace(0,np.pi*2,400);fig,ax=plt.subplots(figsize=(8,3.5));ax.plot(t,np.cos(2*t),label='Chamber difference q(t)');ax.plot(t,np.ones_like(t),ls='--',label='Energy and norm (both 1)');ax.set(xlabel='Dimensionless time',ylabel='Normalized read',title='Exact isolated-cell exchange doublet');ax.grid(alpha=.2);ax.legend(loc='lower right');fig.tight_layout();fig.savefig(ROOT/'figures/charge-doublet.svg');plt.close(fig)
theta=np.linspace(0,np.pi,400);fig,ax=plt.subplots(figsize=(7,4));ax.plot(17+4*np.cos(theta),4*np.sin(theta));ax.scatter([13,17,21],[0,4,0]);ax.annotate('13',(13,0),xytext=(12.6,.3));ax.annotate('17 + 4i',(17,4),xytext=(17.1,3.6));ax.annotate('21',(21,0),xytext=(20.8,.3));ax.set(xlabel='Re f',ylabel='Im f',title='Spinor continuation of the coupling polynomial',aspect='equal');ax.grid(alpha=.2);fig.tight_layout();fig.savefig(ROOT/'figures/complex-polynomial.svg');plt.close(fig)
