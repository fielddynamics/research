"""Four successive alpha-separation energies, no fitted energy scale."""
import csv
import sys
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / 'data'
MAGIC = {2, 8, 20, 28, 50, 82, 126}


def load(name, col, unit=1):
    with (DATA/name).open() as f:
        return {(int(r['Z']), int(r['N'])): float(r[col])/unit for r in csv.DictReader(f)}


def save(filename, rows):
    with (HERE/filename).open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        for r in rows:
            writer.writerow({k: round(v, 10) if isinstance(v, float) else v for k,v in r.items()})


def analyze(m, alpha):
    # Linear offsets, including the choice of alpha reference, cancel in J and score.
    a,b,c,d = (x-y+alpha for x,y in zip(m, m[1:]))
    jump = (c+d-a-b)/2
    u,v = b-a,d-c
    norm = jump**2+(u*u+v*v)/2
    mean = (a+b+c+d)/4
    assert abs(norm-sum((g-mean)**2 for g in [a,b,c,d])) < 1e-9
    assert abs(2*jump-(2*m[2]-m[0]-m[4])) < 1e-9
    assert abs((b-2*c+d)-(-jump+u/2+3*v/2)) < 1e-9
    return dict(g1=a,g2=b,g3=c,g4=d,left=u,right=v,jump=jump,
                shape=jump**2/norm if norm else None,third=b-2*c+d)


def run():
    with (DATA/'ame2020_mass_excess.csv').open() as f:
        names = {(int(r['Z']),int(r['N'])):r['element']+str(int(r['Z'])+int(r['N']))
                 for r in csv.DictReader(f)}
    m = load('ame2020_mass_excess.csv','mass_excess_keV',1000)
    sd = load('ame2020-sigma.csv','sigma_keV',1000)
    names[0,0] = 'empty'
    m[0,0] = sd[0,0] = 0
    models = {x:load(x+'.csv','mass_excess_MeV') for x in ['FRDM2012','HFB14']}
    rows, controls = [], []
    for z,n in sorted(names):
        path = [(z-i,n-i) for i in [8,6,4,2,0]]
        if z%2 or n%2 or not all(k in m for k in path):
            continue
        vals = analyze([m[k] for k in path],m[2,2])
        assert vals['shape'] is not None
        e = [sd[k] for k in path]
        row = dict(end=names[z,n],mid=names[path[2]],A=z+n,D=n-z,
                   magic=int(any(i in MAGIC for i in path[2])),multiple16=int((z+n)%16==0),
                   **vals,sd_left_max=e[0]+2*e[1]+e[2],sd_right_max=e[2]+2*e[3]+e[4],
                   sd_jump_max=e[0]/2+e[2]+e[4]/2,path=' '.join(names[k] for k in path))
        rows.append(row)
        if z+n==64:
            for name,model in dict(AME2020=m,**models).items():
                if all(k in model for k in path):
                    controls.append(dict(end=row['end'],model=name,
                                         **analyze([model[k] for k in path],m[2,2])))
    rows.sort(key=lambda r:-r['shape'])
    for i,r in enumerate(rows):
        r['rank']=i+1
    assert len(rows)==516 and sum(r['path'].startswith('empty') for r in rows)==1
    groups=[]
    for flag in (0,1):
        for mult in (0,1):
            group=[r for r in rows if r['magic']==flag and r['multiple16']==mult]
            groups.append(dict(mid_magic=flag,multiple16=mult,n=len(group),
                               median_shape=median(r['shape'] for r in group),
                               high=sum(r['shape']>.99 for r in group),
                               median_jump=median(r['jump'] for r in group)))
    save('gains.csv',rows)
    save('controls.csv',controls)
    save('groups.csv',groups)
    print(groups)
    return rows


def plot(rows):
    import matplotlib.pyplot as plt
    ink,gray,teal,rust = '#132942','#456076','#00756a','#a34420'
    plt.rcParams.update({'pdf.fonttype':42,'font.family':'DejaVu Sans'})
    fig=plt.figure(figsize=(8.5,10))
    def label(x,y,s,size=10,c=ink,b=False,ha='left'):
        fig.text(x,y,s,fontsize=size,color=c,weight='bold' if b else 'normal',ha=ha,va='center')
    label(.07,.952,'NUCLEAR SHELL CLOSURE LAB     /     TEST 34',10,teal,True)
    label(.07,.90,'Where does the binding gain change?',22,ink,True)
    label(.07,.854,'Each point gives the extra binding in MeV relative to the preceding nucleus plus helium-4.',10)
    label(.07,.828,'The dashed line separates the first two additions from the last two. All plots use the same scale.',10)
    for j,(key,start,path) in enumerate([
            ('O16','Empty reference','He-4 Be-8 C-12 O-16'),
            ('Ge64','Cr-48','Fe-52 Ni-56 Zn-60 Ge-64'),
            ('Zn64','Ti-48','Cr-52 Fe-56 Ni-60 Zn-64')]):
        r=next(t for t in rows if t['end']==key)
        g=[r['g'+str(i)] for i in range(1,5)]
        h=.755-.202*j
        label(.07,h,start+'  →  '+path.split()[-1],13,ink,True)
        label(.93,h,'Change in mean gain   '+f"{r['jump']:+.3f} MeV".replace('-','−'),11,teal if j==0 else rust,True,'right')
        ax=fig.add_axes([.112,h-.141,.81,.119])
        ax.spines[:].set_visible(False)
        ax.set(xticks=range(4),xticklabels=path.split(),ylim=(-1,11.7),xlim=(-.4,3.4),yticks=[0,4,8])
        ax.tick_params(axis='both',length=0,labelsize=10,colors=gray)
        ax.grid(axis='y',color='#dce6ea',lw=.7)
        ax.axvline(1.5,ls='--',lw=1,c=gray)
        ax.plot(range(4),g,lw=1.7,c=ink,marker='o')
        for i,v in enumerate(g):
            ax.text(i,v+1,f'{v:.3f}'.replace('-','−'),color=ink,weight='bold',fontsize=10,ha='center')
    label(.07,.135,'What the midpoint tells us',13,teal,True)
    label(.07,.102,'Of 516 sequences, 20 put over 99% of the variation into the change between pairs.',10)
    label(.07,.078,'Nineteen have a magic proton or neutron count at the midpoint. The exception passes through Be-8.',9.6)
    label(.07,.038,'AME2020    /    Exploratory shape comparison. The first helium gain is zero by definition.',9,gray)
    for ext in ['pdf','png']:
        fig.savefig(HERE/('four-gains.'+ext),dpi=170)
    plt.close(fig)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O to check the identities.')
    data=run()
    if '--plot' in sys.argv:
        plot(data)
