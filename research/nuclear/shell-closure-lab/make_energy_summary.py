"""One-page guide to the three chamber-energy experiments."""
import csv
import json
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

root=Path(__file__).resolve().parent


def report(n):
    return json.loads(next(root.glob(f'test-{n}-*/results.json')).read_text())


def rows(name):
    with next(root.glob(f'test-26-*/{name}.csv')).open() as f:
        return list(csv.DictReader(f))


a,b,c=map(report,[26,27,28])
base,contact,exchange,lc,lj=[float(r['MAE']) for r in rows('scores')
                            if r['sample']=='binding' and r['parity']=='pooled']
obs=b['measured_oxygen']
ceiling=a['oxygen']['ceiling']
fixed=b['conditional_oxygen']
lower=c['conditional_oxygen_lower']
assert ceiling<obs<lower<fixed
navy,teal,rust,gray='#123146','#006961','#ae4216','#405c6d'
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42})
fig=plt.figure(figsize=(8.5,11))
page=fig.add_axes([0,0,1,1])
page.set(xlim=(0,612),ylim=(792,0))
page.axis('off')


def text(x,y,s,size=10,color=navy,bold=False,align='left'):
    page.text(x,y,s,ha=align,va='center',fontsize=size,color=color,
              fontweight='bold' if bold else 'normal')


def line(y):
    page.plot([38,574],[y,y],c='#bfced6',lw=.8)


text(38,33,'FIELD DYNAMICS    /    NUCLEAR SHELL CLOSURE LAB',9,teal,True)
text(574,33,'TESTS   26 – 28',9,gray,True,'right')
line(48)
text(38,76,'What must change to explain oxygen-16?',21,navy,True)
text(38,104,'Four alpha particles have the same proton and neutron inventory as oxygen-16. Their measured',10.4)
text(38,119,'binding difference is a test of how a model lets those constituents rearrange.',10.4)
page.add_patch(Rectangle((38,140),536,60,fc='#e7f1ef'))
text(53,159,'AME2020    /    Binding relative to separate alpha particles',10,teal,True)
for x,row in zip([53,222,388],rows('thresholds')[:3]):
    v=float(row['observed'])
    text(x,182,f"{row['name']}   {v:+.4f} MeV".replace('-0.', '−0.'),11.5,navy,True)
text(38,223,'Three conditional tests of the oxygen threshold',14,navy,True)
text(38,243,'The comparisons below impose different constraints. Arrows mark bounds, the dot an implied value.',9.4,gray)
ax=fig.add_axes([177/612,403/792,377/612,126/792])
ax.set(xlim=(0,24),ylim=(-.65,2.65),yticks=[],xticks=range(0,25,4))
ax.tick_params(axis='x',labelsize=9,colors=gray)
ax.spines[['left','right','top']].set_visible(False)
ax.spines['bottom'].set_color(gray)
ax.axvline(obs,c=teal,lw=1.8,ls='--')
for y in [0,1,2]:
    ax.axhline(y,c='#d4dde0',lw=.8,zorder=-2)
for x,y,end in [(ceiling,2,0),(lower,0,24)]:
    ax.annotate('',xy=(end,y),xytext=(x,y),arrowprops=dict(arrowstyle='-|>',lw=2.1,color=rust))
    ax.plot(x,y,marker='|',ms=12,mew=2,color=rust)
ax.scatter([fixed],[1],s=36,c=rust,zorder=5)
for x,y in [(ceiling,2),(fixed,1),(lower,0)]:
    ax.text(x+.15,y+.17,f'{x:.3f}',fontsize=9,color=rust,weight='bold',ha='left')
ax.text(obs-.4,2.24,f'{obs:.3f} observed',ha='right',color=teal,fontsize=9,weight='bold')
for y,t in zip([288,326,364],['26    Mean penalty','27    Fixed states','28    Equilibrium']):
    text(38,y,t,10,navy,True)
text(360,416,'O-16 relative to four isolated alphas (MeV)',9,gray,False,'center')
for y,tag,title,s1,s2 in [
 (445,'26','Require Be-8 to be unbound',
  'A nonnegative mixture of the two mean penalties under either placement rule forces the',
  f'oxygen threshold below {ceiling:.3f} MeV. Local balance counts active quartets in an 8 to 7 ratio.'),
 (510,'27','Match Be-8 and C-12 while keeping the quartet states fixed',
  'Any fixed pair energy cancels in the third difference under uniform subset restriction.',
  f'The oxygen value implied by the first two thresholds exceeds observation by {fixed-obs:.3f} MeV.'),
 (575,'28','Match Be-8 and C-12 after allowing equilibrium rearrangement',
  'For both normalized ensembles, the reductions must satisfy 5F(C) ≥ 3F(Be) + 2F(O).',
  f'The required reductions violate this bound by {c["pooled"]["3,2"]["violation_MeV"]:.3f} MeV in the weighted sum.')]:
    text(38,y,tag,11,teal,True)
    text(65,y,title,10.5,navy,True)
    text(65,y+18,s1,9.8)
    text(65,y+32,s2,9.8)
line(635)
text(38,655,'How the trial conversion performed across 472 nuclei',12,navy,True)
text(38,675,f'Using {a["C_MeV"]:.4f} MeV per response unit raised total binding MAE from {base:.3f} MeV to',10)
text(38,690,f'{min(contact,exchange,lc,lj):.3f}–{max(contact,exchange,lc,lj):.3f} MeV. This conversion was assumed. No scale was fitted in the comparison.',10)
line(712)
text(38,731,'Scope    Retrospective AME2020 study with the frozen Test 02 baseline, one 64-cell sector and two',9.2,gray)
text(38,745,'proposed orbit interactions. The bounds constrain these assumptions. They do not identify a force.',9.2,gray)
text(38,766,'Sources    Test 26 thresholds and scores   /   Test 27 windows   /   Test 28 polynomial certificate',8.6,teal,True)
fig.savefig(root/'shell-lab-26-28.pdf',metadata={'Title':'What must change to explain oxygen-16?'})
