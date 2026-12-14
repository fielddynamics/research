import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle
from pathlib import Path
import csv
root=Path(__file__).resolve().parent
def data(file):
    with (root/file).open() as f:return list(csv.DictReader(f))
ink='#122e45'; teal='#006F69';blue='#245991';rust='#B74A2C';muted='#425d71';pale='#ddedeb';edge='#CBD9DD'
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42,'text.color':ink})
def T(x,y,s,sz=10,color=ink,b=False,ha='left'):
    fig.text(x,y,s,fontsize=sz,color=color,weight='bold' if b else 'normal',ha=ha,va='center',linespacing=1.35)
def rule(y):
    fig.add_artist(plt.Line2D([.07,.93],[y,y],transform=fig.transFigure,color=edge,lw=.8))
def page(k,title):
    global fig
    fig=plt.figure(figsize=(8.5,11))
    T(.07,.953,'FIELD DYNAMICS RESEARCH     /     TETRIX',9,teal,True)
    T(.93,.953,f'HEXAGRAMS AND MASS     /     0{k}',9,teal,True,'right')
    rule(.932)
    T(.07,.894,title,20,ink,True)
    rule(.068)
    T(.07,.042,'Research note     •     Python verification, derivations and machine-readable tables accompany this study.',8,muted)
def save(name):
    pdf.savefig(fig)
    fig.savefig(root/name,dpi=150)
    plt.close(fig)
with PdfPages(root/'Hexagrams-and-MeV.pdf') as pdf:
    from atlas import plate
    fig=plate()
    save('gate-atlas.png')
    page(2,'Which 48 of the 64 hexagrams fill first?')
    T(.07,.834,'Each square shows six lines, read from bottom to top. Pair lines 1 and 4, 2 and 5, then 3 and 6.\nStarting at the broad face, the first 48 addresses have a solid line in at least one of positions\n1 and 4. The 16 remaining addresses have broken lines in both positions.',10,muted)
    ax=fig.add_axes([.107,.367,.52,.403])
    ax.set(xlim=(-.1,8),ylim=(8,-.1),aspect='equal');ax.axis('off')
    for a in range(8):
        ax.text(-.12,a+.52,format(a,'03b'),ha='right',va='center',fontsize=8,clip_on=False)
        ax.text(a+.5,-.10,format(a,'03b'),ha='center',va='bottom',fontsize=8,clip_on=False)
        for b in range(8):
            first=(a|b)>=4
            ax.add_patch(Rectangle((b,a),1,1,color=pale if first else '#F9E2D6',ec='white',lw=1))
            for i,d in enumerate(f'{a:03b}{b:03b}'):
                y=a+.814-i*.125
                for l,r in ([(.18,.82)] if d=='1' else [(.18,.45),(.55,.82)]):
                    ax.plot([b+l,b+r],[y,y],color=(teal if first else rust) if i%3==0 else ink,lw=1.55,solid_capstyle='butt')
    T(.665,.742,'48 filled',15,teal,True)
    T(.665,.696,'16 rotation triples\n48 × 4 = 192 positions',9.4,muted)
    T(.665,.624,'16 remaining',14,rust,True)
    T(.665,.574,'5 rotation triples\nand one fixed address\n16 × 4 = 64 positions',9.4,muted)
    T(.665,.469,'Rows give the lower\ntrigram and columns\nthe upper. A 1 means\na solid line. Color marks\nlines 1 and 4.',9.4,muted)
    T(.07,.343,'The grid follows binary order. Each trigram uses weights 4, 2, 1 from the bottom up.',9,muted)
    rule(.313)
    T(.07,.28,'The 21 linear gates split into three groups',13,ink,True)
    for j,(n,c,cap) in enumerate([(1,ink,'1 coarse'),(4,blue,'4 middle'),(16,teal,'16 fine')]):
        base=[.07,.211,.424][j]
        for i in range(n):
            fig.add_artist(Rectangle((base+i*.031,.214),.024,.021,transform=fig.transFigure,facecolor=c))
        T(base,.192,cap,9,c,True)
    T(.07,.133,'Each gate excludes 16 addresses. After centering, the 21 patterns form an orthogonal basis.\nThe middle read selects four patterns. Weighting these by s gives 1 + 4s + 16. The pictured\ngate is the single coarse pattern. Its middle signal vanishes, as do those of all 16 fine patterns.',9.8,muted)
    save('hexagram-gate.png')
    page(3,'Does the 192 boundary improve forecasts?')
    T(.07,.832,'The three-neighbor model estimates binding energy from three evaluated masses. The test adds\none fitted coefficient for the expected middle contrast of a face-first fill. Error is the mean absolute\ndifference from AME2020 in MeV per nucleus. Lower values are better.',10,muted)
    scores={(r['sample'],r['model']):float(r['mae_MeV']) for r in data('scores.csv')}
    for x,s in zip([.07,.54,.714,.909],['Comparison','Cases','Shell only','With gate']):
        T(x,.76,s,9.4,ink,True,'left' if x==.07 else 'right')
    rule(.743)
    for j,(key,label,n) in enumerate([('primary','All eligible tests',1728),('through192','Target A ≤ 192',1410),('center184_200','Centered at A = 184 to 200',133),('center192','Centered at A = 192',7),('later','Later evaluation check',46)]):
        y=.719-.033*j
        T(.07,y,label,10)
        for x,s in zip([.54,.714,.909],[str(n),f"{scores[key,'shell']:.6f}",f"{scores[key,'face']:.6f}"]):T(x,y,s,10,ink,False,'right')
    T(.07,.526,'The local fit favored the opposite sign from a binding bonus for silence. Constraining\nthe term to reward silence left the seven centered forecasts unchanged. Their target is A = 194\nbecause the four masses span A = 190, 192, 192 and 194.',9.6,muted)
    rule(.467)
    T(.07,.433,'A second test along eight constant N − Z chains',12.3,ink,True)
    rows=[r for r in data('boundary.csv') if r['direction']=='alpha']
    ax=fig.add_axes([.133,.216,.785,.173])
    vals=[float(r['excess']) for r in rows]
    ax.bar(range(8),vals,color=[teal if v>0 else rust for v in vals],width=.66)
    ax.axhline(0,color=ink,lw=.8)
    ax.set_xticks(range(8),[r['central'] for r in rows])
    ax.tick_params(labelsize=8.5,colors=muted,length=0)
    ax.set_ylabel('Local excess (MeV)',color=muted,fontsize=9)
    for sp in ax.spines.values():sp.set_visible(False)
    ax.set_ylim(-1.53,1.57)
    for i,v in enumerate(vals):ax.text(i,v+(.16 if v>0 else -.16),f'{v:+.3f}',fontsize=8,ha='center',va='center')
    T(.07,.138,'Each chain adds two protons and two neutrons per step. The bars compare the bend in binding\nenergy at 192 with the mean bend at 188 and 196. The eight values average +0.018 MeV. Only\nthree exceed both neighboring bends. These differences do not measure lifetimes.',9.8,muted)
    save('mass-results.png')
