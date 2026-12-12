"""From AME2020 mass excesses to an exact polynomial cancellation test."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'test-30-origin-neighbors'))
import verify_neighbors as nb
from verify_isotope_benchmark import table

if not __debug__:
    raise RuntimeError('Run without -O to enable verification.')


def contrast(z,n):
    d=n-z
    w=F(d-2,2*d)
    assert w*(d+4)**2+(1-w)*(d-4)**2==d*d
    out={}
    for offset,c in [(-2,-w),(0,F(1)),(2,w-1)]:
        for k,v in nb.stencil(z+offset,n-offset,1).items():
            out[k]=out.get(k,0)+c*F(v)
    return {k:v for k,v in out.items() if v}


def check(row):
    for axis in [lambda z,n:z,lambda z,n:n,lambda z,n:z+n,lambda z,n:n-z]:
        group={}
        for k,c in row.items():
            x=axis(*k)
            group[x]=group.get(x,0)+c
        assert all(v==0 for v in group.values())
    for j in range(9):
        for i in range(9-j):
            if i+j<=5 or j%2==0:
                assert sum(c*(z+n)**i*(n-z)**j for (z,n),c in row.items())==0,(i,j,next(iter(row.items())))
    assert sum(c*(z+n)**3*(n-z)**6 for (z,n),c in row.items())!=0


def run():
    names,fields,mass,sigma=nb.load_fields()
    mk={k:F(r['mass_excess_keV']) for k,r in nb.read('ame2020_mass_excess').items()}
    sk={(int(r['Z']),int(r['N'])):F(r['sigma_keV']) for r in nb.lab.read('data/ame2020-sigma.csv')}
    def score(row):
        exact=-sum(c*mk[k] for k,c in row.items())
        upper=sum(abs(c)*sk[k] for k,c in row.items())
        r={field:1000*sum(float(c)*fields[field][k] for k,c in row.items())
           for field in ['raw','Y','liquid','full_residual','aa_up','aa_down','ac_up','ac_down']}
        assert abs(r['raw']-float(exact))<1e-6
        r.update(sigma_ind=sum(float(c*sk[k])**2 for k,c in row.items())**0.5,
                 sigma_upper=float(upper),raw_fraction=str(exact),upper_fraction=str(upper))
        return r

    rows={}
    centers=[]
    for z,n in sorted(names):
        if z%2 or n%2 or n-z<4 or not all((z+i,n-i) in names for i in (-2,2)):
            continue
        row=contrast(z,n)
        if not row.keys()<=mass.keys():
            continue
        rows[z,n]=row
        centers.append(dict(center=names[z,n],A=z+n,D=n-z,**score(row)))
    series=[]
    audit=[]
    selected={}
    for z,n in rows:
        path=[(z+i,n+i) for i in (0,2,4,6)]
        if not all(k in rows for k in path):
            continue
        row=nb.combine(*zip([-1,3,-3,1],[rows[k] for k in path]))
        check(row)
        rec=dict(chain=' '.join(names[k] for k in path),D=n-z,**score(row))
        rec['error_floor_keV']=abs(rec['Y'])/8
        rec['weight_norm']=float(sum(map(abs,row.values())))
        rec['binding_floor_keV']=abs(rec['Y'])/rec['weight_norm']
        series.append(rec)
        if z==28 and n in (34,36,38):
            selected[n-z]=row
        if (z,n)==(28,34):
            for k,c in sorted(row.items()):
                audit.append(dict(nucleus=names[k],Z=k[0],N=k[1],mass_weight=str(-c),
                                  excess_keV=float(mk[k]),sigma_keV=float(sk[k])))
    ref=next(r for r in series if r['chain']=='Ni-62 Zn-66 Ge-70 Se-74')
    assert all(ref[key]>3*ref['sigma_upper'] for key in
               ['raw','Y','liquid','full_residual','aa_up','aa_down','ac_up','ac_down'])
    # Same proton counts. Second difference of T/(D^2-4) times 480.
    combo=nb.combine(*[(F(480*c,d*d-4),selected[d]) for d,c in [(6,1),(8,-2),(10,1)]])
    for j in range(0,11,2):
        for i in range(11-j):
            assert sum(c*(z+n)**i*(n-z)**j for (z,n),c in combo.items())==0
    assert sum(c*(z+n)**5*(n-z)**6 for (z,n),c in combo.items())!=0
    joint=score(combo)
    joint['norm']=float(sum(map(abs,combo.values())))
    joint['binding_floor_keV']=abs(joint['Y'])/joint['norm']
    assert abs(joint['Y']-sum(a*r['Y'] for a,r in zip([15,-16,5],
                                  [x for x in series if x['chain'].startswith('Ni-')][:3])))<1e-6
    table(HERE/'combined.csv',[dict(nucleus=names[k],Z=k[0],N=k[1],mass_weight=str(-c),
                                   excess_keV=float(mk[k]),sigma_keV=float(sk[k]))
                               for k,c in sorted(combo.items())])
    report=dict(combined=joint,masses=len(combo),centers=len(centers),chains=len(series),example=ref,
                above_three_sd_bounds=int(sum(abs(r['Y'])>3*r['sigma_upper'] for r in series)))
    for name,data in [('centers',centers),('sequences',series),('weights',audit)]:
        table(HERE/(name+'.csv'),data)
    (HERE/'results.json').write_text(json.dumps(report,indent=2)+'\n')
    print(report)
    return centers,series,ref



def plot(centers,series,ref):
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    ink,gray,teal,red='#122947','#465f75','#007665','#a93c23'
    plt.rcParams.update({'pdf.fonttype':42,'font.family':'DejaVu Sans'})
    fig=plt.figure(figsize=(8.5,11))
    ax=fig.add_axes([0,0,1,1],xlim=(0,1),ylim=(0,1))
    ax.axis('off')
    def txt(x,y,s,size=10,c=ink,b=False,ha='left'):
        ax.text(x,y,s,fontsize=size,color=c,weight='bold' if b else 'normal',ha=ha,va='center')
    def box(x,y,w,h,c):
        ax.add_patch(Rectangle((x,y),w,h,color=c,lw=0))
    txt(.065,.95,'NUCLEAR SHELL CLOSURE LAB     /     TEST 32',10,teal,True)
    txt(.065,.902,'What changes with each quartet?',23,ink,True)
    txt(.065,.855,'Move right by two protons and two neutrons, the inventory of one helium-4 nucleus.',10.5)
    txt(.065,.831,'Move down by two neutrons. Each cell compares nearby masses at fixed total count.',10.5)
    txt(.065,.778,'01    Departure from a smooth local trend',14,ink,True)
    txt(.935,.778,'keV per pair',10,gray,False,'right')
    txt(.065,.731,'N − Z',10,gray,True)
    for j,name in enumerate(['Nickel','Zinc','Germanium','Selenium']):
        txt(.263+j*.19,.731,name,10,gray,True,'center')
    cases=[]
    for i,d in enumerate([6,8,10]):
        r=next(q for q in series if q['chain'].startswith('Ni-') and q['D']==d)
        cases.append(r)
        y=.67-i*.095
        txt(.097,y,str(d),14,ink,True,'center')
        for j,label in enumerate(r['chain'].split()):
            x=.263+j*.19
            v=next(q['Y'] for q in centers if q['center']==label)
            box(x-.091,y-.044,.182,.088,'#e1f3ef' if v>0 else '#fcebe4')
            txt(x,y+.016,label,10,ink,False,'center')
            txt(x,y-.014,f'{v:+.2f}',14,teal if v>0 else red,True,'center')
    txt(.065,.401,'The reference uses the two same-mass neighbors, interpolated in squared neutron excess.',9,gray)
    txt(.065,.351,'02    Each row tests the same binding rule',14,ink,True)
    txt(.065,.312,'Combine the four cells with weights −1, +3, −3, +1. This removes any quadratic trend.',10)
    for i,r in enumerate(cases):
        x=.203+i*.294
        txt(x,.277,'N − Z = '+str(r['D']),9,gray,True,'center')
        txt(x,.244,f"{r['Y']:+.2f} keV",14,teal if r['Y']>0 else red,True,'center')
        txt(x,.215,f"Mass SD ≤ {r['sigma_upper']:.2f} keV",9,gray,False,'center')
    box(.065,.075,.87,.104,ink)
    txt(.085,.153,'A limit on one family of packing formulas',11,'white',True)
    txt(.085,.124,'After the specified charge correction, a symmetric polynomial through degree ten',10,'white')
    txt(.085,.101,'plus separate terms in Z, N, A and N − Z must miss at least one mass by 39.39 keV.',10,'white')
    txt(.065,.045,'AME2020   /   Central values only. These comparisons do not establish intact helium clusters.',8.5,gray)
    for ext in ['pdf','png']:
        fig.savefig(HERE/('alpha-steps.'+ext),dpi=180)
    plt.close(fig)


if __name__=='__main__':
    data=run()
    if '--plot' in sys.argv:
        plot(*data)
