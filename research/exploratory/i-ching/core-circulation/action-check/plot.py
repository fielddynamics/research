"""Illustrate the exact fluctuation polynomial at zero momentum."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

critical = np.sqrt(3/32)
ratio = np.linspace(0, 0.56, 701)
modes = []
for r in ratio:
    # Three magnitudes on the positive-real-frequency side.
    roots = np.roots([1, -2, 1-2*r**2, -r**2])
    modes.append(np.sort_complex(np.sqrt(roots.astype(complex))))
modes = np.array(modes)
fig, (top, low) = plt.subplots(2, 1, figsize=(9.1,5.65), sharex=True,
                                gridspec_kw={'height_ratios':[2,1]})
fig.subplots_adjust(left=.13, right=.965, top=.82, bottom=.14, hspace=.13)
fig.text(.075,.925,'When a transverse fluctuation starts to grow',fontsize=17,weight='bold')
fig.text(.075,.867,'Uniform condensate   /   imposed +120° target   /   zero wave number   /   no graded clock shift',fontsize=10,color='#475569')
for ax in (top,low):
    ax.axvspan(critical,ratio[-1],color='#fff1e8')
    ax.axvline(critical,color='#a04416',ls='--',lw=1.3)
    ax.grid(axis='y',color='#dbe4ed')
    ax.set_axisbelow(True)
    ax.spines[['top','right','left']].set_visible(False)
    ax.tick_params(length=0,pad=7)
    ax.set_xlim(0,ratio[-1])
for i in (2,1,0):
    top.plot(ratio,modes[:,i].real,color=['#037373','#205493','#667485'][i],lw=2.4)
top.set_ylim(0,1.55)
top.text(critical+.012,.15,'Complex pair',color='#a04416')
top.scatter([critical],[.5],color='#a04416',zorder=3)
top.annotate(r'$u/\theta = \sqrt{3/32}$',xy=(critical,.5),xytext=(.14,.37),
             arrowprops={'arrowstyle':'->','color':'#a04416'},color='#a04416')
top.set_ylabel(r'Real frequency / $\theta$',labelpad=12)
low.plot(ratio,np.max(modes.imag,axis=1),color='#b74414',lw=2.4)
low.set_ylabel(r'Growth rate / $\theta$',labelpad=12)
low.set_ylim(-.03,.51)
low.set_xlabel(r'Interaction shift relative to hybrid coupling   $u/\theta$',labelpad=10)
fig.savefig('threshold.png',dpi=160)
