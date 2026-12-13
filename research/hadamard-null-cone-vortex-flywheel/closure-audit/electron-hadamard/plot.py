"""Render the response diagram with Matplotlib."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import numpy as np
import hadamard_closure as h

navy, gray, green, rust = '#122e47','#435f76','#047971','#b44622'
plt.rcParams.update({'font.size':11,'text.color':navy,'axes.labelcolor':gray,
                     'xtick.color':gray,'ytick.color':gray,'axes.edgecolor':'#cadae5',
                     'axes.spines.top':False,'axes.spines.right':False,
                     'axes.titleweight':'bold','axes.titlepad':16})
fig = plt.figure(figsize=(12,7.45), facecolor='white')
fig.text(.068,.932,'FIELD DYNAMICS     /     ELECTRON CLOSURE                                        STAGE IX     •     36 COORDINATES',color=green,weight='bold',fontsize=11)
fig.text(.068,.848,'A four-port Hadamard response at the field origin',weight='bold',fontsize=22)
fig.text(.068,.791,'The steady response has one scalar and three directional components. Each has the same squared gain.',fontsize=12)
ax = fig.add_axes([.095,.37,.28,.325])
ax.set_title('01    Static response matrix',loc='left')
m = 8*h.response()
ax.imshow(m,cmap=ListedColormap(['#f8d7c7','#c9e8e4']),aspect='auto')
for i,j in np.ndindex(m.shape):
    ax.text(j,i,'+⅛' if m[i,j]>0 else '−⅛',color=green if m[i,j]>0 else rust,ha='center',va='center',weight='bold',fontsize=15)
ax.set_yticks(range(4),['Scalar','x','y','z'])
ax.set_xticks(range(4),['A₁','A₂','A₃','A₄'])
for axis in (ax.xaxis,ax.yaxis):
    axis.set_ticks(np.arange(.5,3),minor=True)
ax.tick_params(which='both',length=0,pad=7)
ax.grid(which='minor',color='white',lw=3)
ax.set_xlabel('Drive on four central tiles')
ax = fig.add_axes([.51,.37,.415,.325])
ax.set_title('02    Changing the drive frequency',loc='left')
z = np.linspace(-.5,.6,500)
s,p = h.gains(z)
ax.plot(z, s*s, color=green, lw=2.8,label='Scalar')
ax.plot(z, p*p, color=rust, ls='--',lw=2.4,label='Directional')
ax.axvline(0,color=gray,lw=1,ls=':')
ax.axhline(1/16,color=gray,lw=1,ls=':')
ax.scatter([0],[1/16],s=55,color=navy,zorder=5)
ax.set(xlabel='Frequency in unit hopping, relative to the specified zero',ylabel='Squared gain',xlim=(-.5,.6),yticks=[.05,.0625,.075,.09],yticklabels=['0.05','1/16','0.075','0.09'])
ax.legend(frameon=False,loc='upper right')
fig.text(.068,.201,'03    What this implies for the electron mass',weight='bold',fontsize=13)
fig.text(.068,.133,'With measured G and the proposed saturation rule, the model gives 510.297 keV at a₀ = 1.22 × 10⁻¹⁰ m/s².',fontsize=12)
fig.text(.068,.081,'The reference is 510.999 keV. Equating the squared gain to the acceleration ratio remains a physical assumption.',color=gray,fontsize=11)
for ext in ('pdf','png'):
    fig.savefig(h.HERE/('electron_hadamard.'+ext), dpi=160)
