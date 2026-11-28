"""Generate the six synthesis illustrations from model data or labeled schematics."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Circle

ROOT=Path(__file__).resolve().parent; OUT=ROOT/'figures'; OUT.mkdir(exist_ok=True)
BLUE='#245b9b'; TEAL='#087f82'; PURPLE='#79549e'; GOLD='#b07526'; INK='#172d43'; GREY='#6b7c8b'; LIGHT='#f2f6fa'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.labelcolor':INK,'text.color':INK,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none','figure.facecolor':'white'})

def canvas(title,subtitle,w=11,h=5):
    fig,ax=plt.subplots(figsize=(w,h)); ax.set(xlim=(0,1),ylim=(0,1));ax.axis('off');fig.subplots_adjust(left=.035,right=.965,bottom=.05,top=.82);fig.text(.055,.94,title,fontsize=19,weight='bold');fig.text(.055,.88,subtitle,fontsize=10,color=GREY);return fig,ax

def box(ax,x,y,w,h,title,subtitle='',color=BLUE):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.009,rounding_size=.018',fc=LIGHT,ec=color,lw=1.3));ax.text(x+w/2,y+h*.64,title,ha='center',va='center',fontsize=12,weight='bold',color=color);ax.text(x+w/2,y+h*.28,subtitle,ha='center',va='center',fontsize=9,color=GREY)

def arrow(ax,x1,y1,x2,y2):
    ax.annotate('',(x2,y2),(x1,y1),arrowprops={'arrowstyle':'-|>','lw':1.3,'color':GREY,'shrinkA':2,'shrinkB':2})

def save(fig,name):
    fig.savefig(OUT/name,bbox_inches='tight',pad_inches=.15);plt.close(fig)

fig,ax=canvas('One architecture, several mathematical reads','The connections below organize the research; they are not a claimed physical derivation.',11,6.1)
box(ax,.31,.81,.38,.14,'Four coupled face pairs','Geometry and paired amplitudes',BLUE)
for x in [.03,.36,.69]:arrow(ax,.5,.81,x+.14,.64)
for x,t,s,c in [(.03,'H36 dynamics','17 + 19 parity sectors',BLUE),(.36,'Clifford / spinor','Signed algebra and phase',PURPLE),(.69,'SST action','Covariant EM medium',TEAL)]:box(ax,x,.49,.28,.15,t,s,c)
for x in [.17,.5,.83]:arrow(ax,x,.49,.5,.31)
box(ax,.22,.15,.56,.16,'Exploratory bridges','Charge • polar / axial reads • neighbour transport',GOLD)
arrow(ax,.5,.15,.5,.07);ax.text(.5,.005,'Recursive registration and physical normalization remain open',ha='center',fontsize=10,color=GREY)
save(fig,'research-map.svg')

fig,ax=canvas('Four paired Triforce registers','Opposite port labels are paired; the central tile is owned by the opposite geometric root.',11,5.4)
ax.text(.16,.97,'A-side ports',ha='center',weight='bold',color=BLUE,fontsize=14);ax.text(.84,.97,'B-side ports',ha='center',weight='bold',color=PURPLE,fontsize=14)
for i,y in enumerate([.79,.59,.39,.19]):
    for x,c in [(.16,BLUE),(.84,PURPLE)]:
        pts=np.array([[x,y+.073],[x-.065,y-.062],[x+.065,y-.062]]); ax.add_patch(Polygon(pts,closed=True,fc='white',ec=c,lw=1.5)); mids=(pts+np.roll(pts,-1,axis=0))/2;ax.add_patch(Polygon(mids,closed=True,fc='#cde6e4',ec=TEAL,lw=1.2))
    arrow(ax,.24,y,.37,y);arrow(ax,.76,y,.63,y);box(ax,.37,y-.065,.26,.13,f'Face pair {i+1}',r'$p_{ij},\ m_{ij}$',TEAL)
ax.text(.5,.035,'4 pairs  ×  4 channels  ×  2 chamber values  =  32 tile amplitudes;  +  4 at O  =  36',ha='center',weight='bold',fontsize=11)
save(fig,'four-pairs.svg')

fig,axes=plt.subplots(1,2,figsize=(11,4.4),gridspec_kw={'width_ratios':[1.2,1]});fig.subplots_adjust(wspace=.32,top=.77);fig.text(.05,.94,'Equal static response, different dynamics',fontsize=18,weight='bold');fig.text(.05,.875,'Computed from the exact projected resolvents and orthonormal chains.',color=GREY,fontsize=10)
l=np.linspace(-.32,.32,401);g0=(l*l+6*l-3)/(l**3+6*l*l-11*l-24);g1=(l**3+2*l*l-11*l+4)/(l**4+2*l**3-19*l*l-4*l+32)
a=axes[0];a.plot(l,g0,color=BLUE,label='Scalar');a.plot(l,g1,color=TEAL,ls='--',label='Polar');a.scatter([0],[.125],color=GOLD,zorder=5);a.annotate('1/8',(0,.125),(.08,.19),arrowprops={'arrowstyle':'->','color':GREY});a.set(xlabel='Spectral parameter λ',ylabel='Projected resolvent');a.legend(frameon=False);a.grid(alpha=.16)
a=axes[1];a.set(xlim=(0,4.5),ylim=(0,2.5));a.axis('off')
for y,vals,weights,c,label in [(1.75,[0,-3,-3],['2√2','2√3'],BLUE,'Scalar chain'),(.65,[0,-1,-2,1],['2√2','2√2','√2'],TEAL,'Polar chain × 3')]:
    a.text(.15,y+.42,label,color=c,weight='bold');
    for j,v in enumerate(vals):
        x=.4+j*1.17
        if j: a.plot([x-1.17+.21,x-.21],[y,y],color=c,lw=2);a.text(x-.585,y+.14,weights[j-1],ha='center',fontsize=10)
        a.add_patch(Circle((x,y),.23,fc=LIGHT,ec=c,lw=1.5));a.text(x,y,str(v),ha='center',va='center',weight='bold')
save(fig,'response-and-chains.svg')

r=json.loads((ROOT/'studies/paired-face-dynamics/results.json').read_text()); s=r['origin_spectral_weights']['scalar'][1];p=r['origin_spectral_weights']['polar'][1]; gap=p['frequency']-s['frequency']; period=2*np.pi/abs(gap);amp=np.sqrt(s['origin_weight']*p['origin_weight']);t=np.linspace(0,period,801)
fig,ax=plt.subplots(figsize=(10,4));fig.subplots_adjust(top=.76);fig.text(.09,.94,'A slow beat from two native eigenmodes',fontsize=18,weight='bold');fig.text(.09,.87,'Equal coherent superposition; constant Origin intensity, varying polar bilinear.',fontsize=10,color=GREY);ax.plot(t,amp*np.cos(gap*t),color=TEAL,lw=2.6,label='Polar read $P_x$');ax.axhline((s['origin_weight']+p['origin_weight'])/2,color=BLUE,ls='--',label='Origin intensity');ax.set(xlabel='Dimensionless time',ylabel='Model read');ax.grid(alpha=.18);ax.legend(frameon=False,loc='lower left');ax.annotate(f'Period ≈ {period:.2f}',(period,amp),(period*.68,.08),arrowprops={'arrowstyle':'->','color':GREY});save(fig,'slow-beat.svg')

fig,ax=canvas('The same address loop, different multiplication','Unsigned flips commute. Signed Clifford generators anticommute.',10,4.8)
for x,title,c,sign in [(.25,'Unsigned cube',BLUE,'+1'),(.75,'Signed Clifford cube',PURPLE,'−1')]:
    a=np.array([[x-.13,.26],[x+.13,.26],[x+.13,.79],[x-.13,.79]])
    for j in range(4):
        v,w=a[j],a[(j+1)%4];ax.plot([v[0],w[0]],[v[1],w[1]],color=c,ls='--' if j==0 and sign=='−1' else '-',lw=2.3);ax.scatter(*v,s=80,color=c,zorder=3)
    ax.text(x,.53,sign,fontsize=27,weight='bold',ha='center',color=c);ax.text(x,.13,title,ha='center',weight='bold',color=c)
ax.text(.5,.02,'An algebraic sign cocycle, not a measured electromagnetic flux',ha='center',color=GREY,fontsize=10);save(fig,'clifford-loops.svg')

fig,ax=canvas('One face projects one normal direction','The two inherited Flower kernels share the leading central entry 2/3.',11,4.7)
box(ax,.03,.37,.25,.25,'Source Origin',r'$(a,\mathbf{b})$',BLUE);box(ax,.375,.37,.25,.25,'Facing Triforce pair',r'$W$ or $ww^T/54$',TEAL);box(ax,.72,.37,.25,.25,'Receiver Origin',r'$(a^\prime,\mathbf{b}^\prime)$',PURPLE);arrow(ax,.28,.5,.375,.5);arrow(ax,.625,.5,.72,.5)
ax.text(.5,.20,r'$H^3_{O_2,O_1}=-\frac{2}{3}(1,-s_i)^T(1,s_i)$',ha='center',fontsize=16);ax.text(.5,.09,'Rank one • earliest transfer t³ • later transport depends on the complete kernel',ha='center',color=GREY);save(fig,'neighbour-transfer.svg')
print('Generated six synthesis SVG figures.')
