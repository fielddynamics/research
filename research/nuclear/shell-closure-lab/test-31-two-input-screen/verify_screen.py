"""Exact interval checks of a two-input equilibrium read against Test 30."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
import json
from math import isqrt
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'test-30-origin-neighbors'))
import verify_neighbors as nb
from verify_isotope_benchmark import table

if not __debug__:
    raise RuntimeError('Run without -O to enable verification.')

PAIRS={'CO':(6,10),'FeNi':(26,38),'NiZn':(28,36)}
# Unit step, equal A. Integer weights before division by four.
ST={}
for name,(z,n) in PAIRS.items():
    row=nb.combine((4,nb.stencil(z+2,n-2,1)),(-4,nb.stencil(z,n,1)))
    assert all(c==int(c) for c in row.values())
    ST[name]={k:int(c) for k,c in row.items()}

# h=1 gives measured signs (+,+,-). Each range lists two responses
# which require opposite signs of a common multiplicative scale.
CASES=[
    (0,F(0),F(1),{'FeNi':1,'NiZn':1}),
    (1,F(0),F(66,100),{'FeNi':1,'NiZn':1}),
    (1,F(66,100),F(667,1000),{'CO':-1,'FeNi':1}),
    (1,F(667,1000),F(1),{'CO':-1,'NiZn':-1})]


@lru_cache(None)
def root_bounds(A,D,t):
    # Exact rational endpoints enclosing sqrt(1+4(A^2-tD^2)).
    scale=10**22
    v=1+4*(A*A-t*D*D)
    i=isqrt(v.numerator*scale**2//v.denominator)
    low,high=F(i,scale),F(i+1,scale)
    assert 1<low and low**2<=v<high**2
    return low,high


@lru_cache(None)
def change_bounds(A,D,t):
    # Enclose (mu(t)-mu(0))/t, including its finite limit at t=0.
    def change(p,q):
        return -8*D**2/((1+p)*(1+q)*(p+q))
    p0,p1=root_bounds(A,D,F(0))
    q0,q1=root_bounds(A,D,t)
    return change(p0,q0),change(p1,q1)


def interval(tag,power,t0,t1):
    low=high=F(0)
    for (z,n),c in ST[tag].items():
        A,D=z+n,abs(z-n)
        # Each change is nonincreasing as t increases.
        l=change_bounds(A,D,t1)[0]
        h=change_bounds(A,D,t0)[1]
        assert l<=h
        a=F(c*A**power,4)
        low+=a*(l if a>0 else h)
        high+=a*(h if a>0 else l)
    return low,high


def certify():
    out=[]
    for case,(power,start,stop,signs) in enumerate(CASES):
        assert len({s*(1 if tag!='NiZn' else -1) for tag,s in signs.items()})==2
        stack=[(start,stop)]
        spans=[]
        while stack:
            a,b=stack.pop()
            bounds={tag:interval(tag,power,a,b) for tag in signs}
            if all((l>0 if signs[tag]>0 else h<0) for tag,(l,h) in bounds.items()):
                spans.append((a,b))
                for tag,(l,h) in bounds.items():
                    # Outward round rational bounds onto a 10^-19 grid.
                    lo=l*10**19//1
                    hi=-((-h*10**19)//1)
                    assert lo>0 or hi<0
                    out.append(dict(case=case,power=power,left=str(a),right=str(b),pair=tag,
                                    low_times_1e19=lo,high_times_1e19=hi))
            else:
                assert b-a>F(1,2**28), (case,a,b)
                mid=(a+b)/2
                stack.extend([(mid,b),(a,mid)])
        assert spans[0][0]==start and spans[-1][1]==stop
        assert all(a[1]==b[0] for a,b in zip(spans,spans[1:]))
    assert CASES[0][1:3]==(0,1)
    assert CASES[1][1]==0 and CASES[-1][2]==1
    assert all(x[2]==y[1] for x,y in zip(CASES[1:],CASES[2:]))
    table(HERE/'intervals.csv',out)
    return dict(Counter(x['case'] for x in out))


def measured():
    names,fields,mass,sigma=nb.load_fields()
    checks=[]
    def apply(row,values):
        return float(sum(v*values[k] for k,v in row.items())/4)
    for tag,st in ST.items():
        # Verify zero marginals on all three coordinates.
        for axis in (lambda k:k[0],lambda k:k[1],sum):
            assert all(sum(v for k,v in st.items() if axis(k)==t)==0 for t in {axis(k) for k in st})
        independent=sum((v*sigma[k]/4)**2 for k,v in st.items())**.5
        upper=sum(abs(v)*sigma[k]/4 for k,v in st.items())
        q=PAIRS[tag]
        u=(q[0]+2,q[1]-2)
        r=dict(pair=tag,start=names[q],end=names[u],sigma_ind=independent,sigma_upper=upper)
        for field in ['raw','Y','liquid','with_contact','full_residual',
                      'aa_up','aa_down','ac_up','ac_down']:
            r[field]=apply(st,fields[field])
            assert (1 if tag!='NiZn' else -1)*r[field]>upper
        assert abs(r['raw']+apply(st,mass))<1e-9
        assert abs(r['Y']-r['full_residual'])<1e-9
        for power in (0,1):
            l,h=interval(tag,power,F(1),F(1))
            assert h-l<F(1,10**18)
            def product(k):
                s=(1+16*k[0]*k[1])**0.5
                return sum(k)**power*(1-2/(1+s))
            direct=sum(c*product(k) for k,c in st.items())/4
            assert abs(float(l)-direct)<1e-13 and l*h>0
            r['product_sign_'+str(power)]=1 if l>0 else -1
        checks.append(r)
    table(HERE/'changes.csv',checks)
    return checks


def run():
    data=measured()
    report=dict(inequalities=certify(),max_error_floor_MeV=min(abs(r['Y']) for r in data),
                raw_floor_MeV=min(abs(r['raw']) for r in data))
    (HERE/'results.json').write_text(json.dumps(report,indent=2)+'\n')
    print(report)
    return data



def plot(data):
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    rows=nb.lab.read('test-30-origin-neighbors/neighbors.csv')
    series=nb.lab.read('test-30-origin-neighbors/mixed.csv')
    ink,gray,teal,blue,pale='#122947','#465f75','#007665','#2858a5','#eef4f8'
    plt.rcParams.update({'pdf.fonttype':42,'font.family':'DejaVu Sans'})
    fig=plt.figure(figsize=(8.5,11))
    ax=fig.add_axes([0,0,1,1],xlim=(0,1),ylim=(0,1))
    ax.axis('off')
    def txt(x,y,s,size=10,c=ink,b=False,ha='left'):
        ax.text(x,y,s,fontsize=size,color=c,weight='bold' if b else 'normal',ha=ha,va='center')
    def box(x,y,w,h,c):
        ax.add_patch(Rectangle((x,y),w,h,color=c,lw=0))
    txt(.065,.95,'NUCLEAR SHELL CLOSURE LAB     /     TESTS 30 + 31',10,teal,True)
    txt(.065,.902,'How much does one neutron change?',23,ink,True)
    txt(.065,.862,'Compare the binding gained by adding a proton before and after adding a neutron.',11)
    txt(.065,.818,'01    Neighboring nuclei',14,ink,True)
    txt(.935,.818,'Binding increments in MeV',9,gray,False,'right')
    for x,names in [(.065,['O-16','F-17','O-17','F-18']),(.515,['Zn-64','Ga-65','Zn-65','Ga-66'])]:
        r={q['quantity']:q for q in rows if q['anchor']==names[0] and q['step']=='1'}
        box(x,.532,.42,.26,pale)
        for i,label in enumerate(names):
            u,v=x+.074+.272*(i%2),.746-.106*(i//2)
            txt(u,v,label,12,ink,True,'center')
        for i,k in enumerate(['add_p','p_after_n','add_n','n_after_p']):
            u=x+.21 if i<2 else x+.074+.272*(i%2)
            v=.746-.106*i if i<2 else .693
            c=teal if i<2 else gray
            txt(u,v,('p  →  ' if i<2 else 'n  ↓  ')+f"{float(r[k]['measured']):.4f}",9,c,i<2,'center')
        txt(x+.21,.588,f"Change   +{float(r['joint']['measured']):.4f} MeV",13,teal,True,'center')
        txt(x+.21,.556,f"Test 02 baseline   +{float(r['joint']['baseline']):.4f} MeV",9,gray,False,'center')
    txt(.065,.492,'02    Hold the total count at 64',14,ink,True)
    txt(.065,.456,'Use four neighbors around each center and subtract the Test 02 charge contribution.',10)
    chart=fig.add_axes([.15,.26,.39,.15])
    labels=['Fe-64','Ni-64','Zn-64']
    vals=[next(r for r in series if r['center']==l and r['step']=='1') for l in labels]
    y=[float(v['Y'])*1000 for v in vals]
    chart.errorbar(range(3),y,yerr=[float(v['sigma_upper'])*1000 for v in vals],
                   color=blue,lw=1.8,capsize=4,marker='o')
    chart.set(xticks=range(3),xticklabels=labels,ylim=(-255,-145),xlim=(-.32,2.32),
              yticks=[-240,-210,-180,-150])
    chart.tick_params(length=0,labelsize=9,colors=gray,pad=5)
    chart.set_axisbelow(True)
    chart.spines[:].set_visible(False)
    chart.grid(axis='y',color='#d7e3eb')
    for i,v in enumerate(y):
        chart.text(i,v+15,f'{v:.1f}',ha='center',color=blue,size=9,weight='bold')
    txt(.15,.43,'Mixed difference in keV per pair',9,gray)
    txt(.59,.403,f'+{y[1]-(y[0]+y[2])/2:.2f} keV',17,blue,True)
    txt(.59,.375,'Nickel above the flank average',9,ink,True)
    txt(.59,.332,'Iron and zinc differ by 0.12 keV.',10)
    txt(.59,.309,'Mass uncertainties prevent a',10)
    txt(.59,.286,'claim of exact equality.',10)
    txt(.065,.213,'Bars bound one standard deviation from mass uncertainties alone. The center mass cancels.',9,gray)
    box(.065,.078,.87,.108,ink)
    txt(.085,.161,'03    What a candidate theory must reproduce',11,'white',True)
    txt(.085,.133,'The same comparison rises from C-16 to O-16, rises from Fe-64 to Ni-64, then',10,'white')
    txt(.085,.108,'falls from Ni-64 to Zn-64. Neither tested saturation rule gets all three signs.',10,'white')
    txt(.065,.045,'AME2020   /   Ground-state differences constrain binding. They cannot establish a capture mechanism.',8.5,gray)
    for ext in ['pdf','png']:
        fig.savefig(HERE/('origin-neighbors.'+ext),dpi=180)
    plt.close(fig)


if __name__=='__main__':
    data=run()
    if '--plot' in sys.argv:
        plot(data)
