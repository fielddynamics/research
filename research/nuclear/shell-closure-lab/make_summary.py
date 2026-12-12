"""Render the one-page lab summary from archived results after run_lab.py."""
from pathlib import Path
import json
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

root=Path(__file__).resolve().parent
scores={k:json.loads(next(root.glob(f'test-{k}-*/results.json')).read_text()) for k in (11,12,13,14)}
navy,green,orange,muted='#122b43','#036d68','#b44617','#40586d'
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42})
fig=plt.figure(figsize=(8.5,11))
ax=fig.add_axes([0,0,1,1])
ax.set(xlim=(0,612),ylim=(792,0))
ax.axis('off')


def text(x,y,msg,size=10,color=navy,weight='normal',align='left'):
    ax.text(x,y,msg,fontsize=size,color=color,weight=weight,ha=align,va='center')


def line(y):
    ax.plot([40,572],[y,y],lw=.65,c='#c2d1d8')


text(40,33,'GFD    /    NUCLEAR SHELL CLOSURE LAB',9,green,'bold')
text(572,33,'RESEARCH NOTE     •     TESTS  11–15',8,muted,'bold','right')
line(49)
text(40,80,'What six masses can tell us',25,navy,'bold')
text(40,110,'The six-mass comparison removes any contribution that depends only on Z, N or A.',11)
text(40,127,'It gives a complete test of additive binding on this grid once three wider comparisons',11)
text(40,144,'are included. None of the proposed gate models meets all the prediction criteria.',11)
ax.add_patch(Rectangle((40,167),532,190,fc='#eff5f6',lw=0))
for i in (-1,0,1):
    y=261-44*i
    x=138+44*i
    ax.plot([94,182],[y,y],color='#b8cbd0',lw=1)
    ax.plot([x,x],[217,305],color='#b8cbd0',lw=1)
    text(70,y,['N−2','N','N+2'][i+1],8,muted,align='center')
    text(x,333,['Z−2','Z','Z+2'][i+1],8,muted,align='center')
for i,j,c in [(-1,1,1),(-1,0,-1),(0,1,-1),(1,-1,-1),(1,0,1),(0,-1,1)]:
    x,y=138+44*i,261-44*j
    ax.add_patch(Circle((x,y),14,fc=green if c>0 else orange,zorder=3))
    text(x,y,'+1' if c>0 else '−1',10,'white','bold','center')
text(138,261,'0',10,muted,'bold','center')
text(235,192,'13    /    THE COMPLETE COMPARISON',9,green,'bold')
text(235,221,'400 local + 3 wider = 403',17,navy,'bold')
for i,msg in enumerate(['Each row, column and constant-A diagonal sums to zero.',
 'The central mass drops out. The additive terms span',
 '260 dimensions of the 663 measured even-even nuclei.',
 'Exact rank checks account for all 663 dimensions.',
 'Shared masses still give correlated errors.']):
    text(235,251+17*i,msg,9.6)
text(40,386,'Mean absolute errors on reused AME2020 data',14,navy,'bold')
columns=[(40,'Model'),(275,'Tin  /  4'),(369,'Changes  /  415'),(470,'Six masses  /  357'),(572,'Binding  /  2,081')]
for x,title in columns:
    text(x,413,title,8,muted,'bold','left' if x==40 else 'right')
line(426)
for i,(stage,key,label) in enumerate([(11,'constant','Constant sharing'),(11,'directional','Directional sharing'),
        (11,'gate_3','11   Three faces'),(12,'full_3','12   Dynamic throat'),(14,'current','14   Gate current')]):
    y=441+20*i
    r=scores[stage]['metrics'][key]
    six=(scores[13]['scores']['transfer']['MAE'] if stage!=14 else scores[14]['asymmetry_transfer'])[key]
    text(40,y,label,9.5)
    for (x,_),v in zip(columns[1:],[r['tin'],r['change_transfer'],six,r['binding_MAPE_matched']]):
        text(x,y,f'{v:.4f}' if x<572 else f'{v:.3f}%',9.5,align='right')
line(535)
text(40,550,'First three columns in MeV. Binding uses mean absolute percentage error on matched nuclei.',8.5,muted)
text(40,564,'FRDM2012 and HFB14 give 0.082% and 0.097% on the same binding sample. No blind validation.',8.5,muted)
for i,(title,desc) in enumerate([
 ('11–12    The omitted modes reverse the coupling','At the fixed drive the edge changes from −1.50 to +7.48. One lead sign remains wrong.'),
 ('14    Phase reversal preserves static energy','The net gate current can change briefly. Its long-time mean vanishes in a closed cell.'),
 ('15    The coupling polynomial counts signed directions','The traces are 13, 17 and 21. The projected squared gap of 13 disappears in the full spectrum.')]):
    text(40,595+48*i,title,11,green,'bold')
    text(40,612+48*i,desc,9.5)
line(742)
text(40,760,'SOURCE    AME2020   /   GFD shell lab   /   Protocol and reproducible calculations in Tests 11–15',8,muted)
fig.savefig(root/'shell-lab-11-15.pdf',metadata={'CreationDate':None})
