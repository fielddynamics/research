"""Build a printable comparison from the saved experimental tables."""
from pathlib import Path
import csv
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
dest=Path(__file__).resolve().parent
def table(test,file):
    with (next(dest.parent.glob('test-'+str(test)+'-*'))/file).open() as f:
        return list(csv.DictReader(f))
navy='#102F46';teal='#00756D';red='#BF4A2C';gray='#4A6275';lite='#DAE4E7'
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'text.color':navy,
    'axes.labelcolor':navy,'xtick.color':gray,'ytick.color':gray,'pdf.fonttype':42})
def page(num,title,sub):
    f=plt.figure(figsize=(10,10.8))
    f.text(.075,.944,'FIELD DYNAMICS RESEARCH    /    SHELL CLOSURE LAB',color=teal,weight='bold')
    f.text(.93,.944,f'87–91     /     0{num}',ha='right',color=gray,weight='bold')
    f.text(.075,.889,title,weight='bold',size=21)
    f.text(.075,.853,sub,color=gray,size=11)
    return f
def axes(fig,box,axis='y'):
    ax=fig.add_axes(box)
    for sp in ax.spines.values():sp.set_visible(False)
    ax.tick_params(length=0,pad=5)
    ax.grid(axis=axis,color=lite,lw=.8)
    ax.set_axisbelow(True)
    return ax
def head(y,t):f.text(.075,y,t,size=13,weight='bold')
def note(y,t):f.text(.075,y,t,size=10.4,color=gray,linespacing=1.45,va='top')
def foot(t):f.text(.075,.037,t,size=8.6,color=gray)
f=page(1,'From shell counts to energies','The shell model captures a change at half filling. Predicting the size of that change is harder.')
head(.798,'First ionization energy   /   forecast minus NIST in eV')
ax=axes(f,[.116,.594,.80,.149])
v=np.array([float(r['IE_eV']) for r in table(87,'nist_4p.csv') if int(r['charge'])==0])
pbe=np.array([float(r['error_eV']) for r in table(89,'ions.csv') if r['charge']=='0'])
curves=[v[0]+np.array(w)*(v[-1]-v[0])-v[1:-1] for w in [[.26034,.52068,.47932,.73966],[.222435,.465273,.424254,.70107]]]+[pbe[1:-1]]
for j,(vals,tag,col) in enumerate(zip(curves,['Half step','Copied profile','Radial PBE'],[teal,gray,red])):
    ax.bar(np.arange(4)+.225*(j-1),vals,width=.205,label=f'{tag}   MAE {np.mean(abs(vals)):.3f}',color=col)
ax.set_xticks(range(4),['Ge','As','Se','Br'])
ax.axhline(0,color=navy,lw=.8)
ax.legend(loc='upper center',bbox_to_anchor=(.5,1.23),frameon=False,ncol=3)
note(.544,'Both profile methods use Ga and Kr as measured endpoints. The conventional radial calculation uses neither.\nThe half step predicts a 0.331 eV fall from As to Se. The measured fall is 0.036 eV.')
head(.454,'Four tetrahedral orientations   /   eigenvalues of the exchange read')
ax=axes(f,[.204,.342,.705,.078])
for i,(a,b,c) in enumerate([(5,48,11),(21,0,43)]):
    for start,n,col,label in [(0,a,navy,'1'),(a,b,teal,'⅓'),(a+b,c,lite,'0')]:
        if n:
            ax.barh(i,n,left=start,height=.77,color=col)
            ax.text(start+n/2,i,str(n),ha='center',va='center',color=navy if col==lite else 'white',weight='bold')
ax.set_yticks([0,1],['Four-pole mean','One pole']);ax.set_xticks([]);ax.set_xlim(0,64)
note(.321,'Counts by eigenvalue, from left to right, are full weight, one-third weight and zero. The mean has rank 53\nand trace 21. Its three polar directions respond equally. This calculation supplies no energy in eV.')
head(.239,'Nuclear binding   /   mean absolute error in MeV on 46 matched targets')
ax=axes(f,[.20,.112,.708,.102])
q=[r for r in table(91,'forecasts.csv') if r['local_0_distance']]
assert len(q)==46
for i,k in enumerate(['local_0_distance','one_distance','distance']):
    m=np.mean([abs(float(r[k])-float(r['B2020'])) for r in q])
    ax.barh(i,m,height=.63,color=[teal,gray,navy][i])
    ax.text(m+.05,i,f'{m:.3f}',va='center',weight='bold')
ax.set_yticks(range(3),['3 neighbors','1 neighbor','0 neighbors']);ax.set_xticks([]);ax.set_xlim(0,4.55)
note(.088,'The global fit uses 2016 masses. The local forecast also changes the fitting objective and allows reversed squares.')
foot('Sources    NIST ASD   /   AME2016 and AME2020   /   Tests 87–91. Errors in the two energy domains use different units.')
f.savefig(dest/'shell-energies.png',dpi=145)
with PdfPages(dest/'shell-energies.pdf') as pdf:
    pdf.savefig(f)
    f=page(2,'What the radial calculation still misses','Compare the energy of moving one s electron into d. Negative values favor the promoted state.')
    head(.798,'One-electron promotion cost   /   eV relative to Madelung')
    ax=axes(f,[.122,.548,.797,.194])
    q=[r for r in table(90,'candidates.csv') if r['candidate']=='1' and r['element'] in ['Ni','Pd','Pt','Cr','Mo','W']]
    q=sorted(q,key=lambda r:['Cr','Mo','W','Ni','Pd','Pt'].index(r['element']))
    for i,r in enumerate(q):
        a,b=[float(r[key]) for key in ['nonrel_eV','fine_eV']]
        ax.plot([i,i],[a,b],color=lite,lw=4)
        for j,(v,col,lab) in enumerate([(a,gray,'Nonrelativistic'),(b,teal,'Scalar relativistic')]):
            ax.scatter(i,v,color=col,s=45,zorder=3,label=lab if not i else None)
        ax.text(i,b+.18,f'{b:.2f}',ha='center',color=teal,weight='bold')
    ax.set_xticks(range(6),[r['element'] for r in q]);ax.set_ylim(-4.25,.3);ax.set_xlim(-.5,5.5)
    ax.axhline(0,color=navy,lw=.9);ax.legend(loc='upper center',bbox_to_anchor=(.5,1.18),frameon=False,ncol=2)
    note(.5,'Ni must keep its initial configuration, so its extra promotion cost must be at least 1.155 eV. Pt must move,\nso its extra cost can be at most 0.868 eV. A correction shared by both cannot meet these conditions.\nPd prefers a two-electron move in this model. W still incorrectly favors promotion.')
    head(.392,'Complete neutral configurations   /   archive of 83 elements')
    rows=table(90,'choices.csv')
    for i,(k,name) in enumerate([('madelung','Madelung'),('tier_one','Original occupancy rule'),('nonrel','Nonrelativistic PBE'),('radial','Scalar relativistic PBE'),('hybrid','Period-held-out hybrid')]):
        n=sum(r[k]==r['observed'] for r in rows)
        y=.342-i*.036
        f.text(.077,y,name,size=11)
        f.text(.545,y,f'{n} / 83 overall',weight='bold')
        f.text(.733,y,f'{n-36} / 47 contested',color=teal,weight='bold')
    note(.148,'Only 47 elements had competing candidates. All other entries defaulted to the same configuration.\nThe calculation uses spherical spin densities and excludes spin–orbit splitting. The bound above concerns\nthese model energies. It is not a spectroscopic measurement.')
    foot('Sources    GFD configuration archive   /   Tests 89–90   /   PBE, uncontracted ANO-RCC basis and spin-free one-electron X2C.')
    pdf.savefig(f)
