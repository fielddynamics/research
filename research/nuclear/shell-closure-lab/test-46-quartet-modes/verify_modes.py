"""Occupancy, balanced signed configurations and equal-power phase bounds."""
import sys
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import json
import math
import numpy as np
import sympy as sp

HERE=Path(__file__).resolve().parent
LAB=HERE.parent
sys.path.insert(0,str(LAB/'test-45-hexagram-return'))
import verify_return as h
from verify_return import save
if not __debug__:
    raise RuntimeError('Run without -O to check.')


def integer_form(A):
    scale=math.lcm(*(int(t.q) for t in A))
    B=np.array(A*scale,dtype=np.int64)
    assert scale*100000<2**62
    return lambda X: [F(int(q),scale) for q in ((X@B)*X).sum(axis=1)]


def evaluate(M,K,rows):
    m,k,pre=[integer_form(A)(rows) for A in (M,K,K+h.common)]
    raw=(rows*rows).sum(axis=1)
    assert all(0<=a<=b<=c<=r for a,b,c,r in zip(m,k,pre,raw))
    for tag,den in [('contrast',k),('including_common',pre),('input',raw)]:
        yield tag,[a/b if b else None for a,b in zip(m,den)]


def summary(vals,target):
    support=[v for v in vals if v is not None]
    top=max(support,default=None)
    return dict(count=len(vals),undefined=len(vals)-len(support),
                zero=support.count(0),pure=support.count(1),
                meets_or_exceeds=sum(t>=target for t in support),
                maximum=str(top),max_weight=float(top) if support else '',
                nearest=str(min(support,key=lambda v:abs(v-target))) if support else '')


def phase_bound(i,missing,K,M):
    B=h.base(i)[:,[j for j in range(4) if j!=missing]]
    D,N=B.T*K*B,B.T*M*B
    # Bound the ratio of forms by the triangle inequality on each cross term.
    d=sp.trace(D)-2*sum(abs(D[a,b]) for a,b in combinations(range(3),2))
    n=sp.trace(N)+2*sum(abs(N[a,b]) for a,b in combinations(range(3),2))
    if not i:
        return None
    assert d>0
    if missing==0 and N.rank()==3:
        # The three negative cross terms cannot all be maximized together.
        pair=[j for j in range(3) if j!=i-1]
        assert N[pair[0],pair[1]]==-sp.Rational(2,9)
        assert all(N[i-1,j]==-sp.Rational(1,9) for j in pair)
        assert sp.trace(N)==sp.Rational(10,9)
        n=sp.Rational(29,18)
    return n/d


def sample(i,n):
    signs=[tuple(1 if j in plus else -1 for j in range(4))
           for plus in combinations(range(4),2)]
    for active in combinations(range(4),n):
        one=np.zeros(64,dtype=np.int64)
        labels=np.zeros((6**n,64),dtype=np.int64)
        slots=[[h.words.index((i,a,b)) for b in range(4)] for a in active]
        for slot in slots:
            one[slot]=1
        for j,vals in enumerate(product(signs,repeat=n)):
            for slot,v in zip(slots,vals):
                labels[j,slot]=v
        assert (labels.sum(axis=1)==0).all() and ((labels**2).sum(axis=1)==4*n).all()
        yield active,one,labels


def inverse_loss(K,M,target):
    # Parent 1, omit 0. The phase on the third active quartet is free.
    B=h.base(1)
    u=sp.Matrix([0,1,1,0])
    v=sp.Matrix([0,0,0,1])
    c=sp.Symbol('c',real=True)
    def form(A):
        G=B.T*A*B
        return u.dot(G*u)+v.dot(G*v)+2*c*u.dot(G*v)
    w=sp.cancel(form(M)/form(K))
    assert sp.cancel(w-10*(1-c)/(48+10*c))==0
    for budget in (1,2):
        required=sp.Rational(target.numerator,target.denominator)/(63*budget)
        x,=sp.solve(w-required,c)
        assert -1<x<1 and sp.simplify(w.subs(c,x))==required
        print('Loss in P, budget',budget,'cosine',x,'degrees',math.degrees(math.acos(x)))


def run():
    data=json.loads((LAB/'test-44-oxygen-screening/results.json').read_text())
    target=F(data['ideal_weight'])
    detail=[]
    aggregate=[]
    bounds=[]
    alternatives=[]
    gap_eV=F(str(data['shortfall']))*10**6
    for label,(K,M) in h.projections().items():
        if label=='P':
            inverse_loss(K,M,target)
        for n in (3,4):
            batch={'scalar':[],'signed':[]}
            for i in range(4):
                parent=np.array(h.base(i),dtype=np.int64).sum(axis=1)
                for active,one,labels in sample(i,n):
                    batch['scalar'].append(one)
                    batch['signed'].extend(labels)
                    if n==3:
                        batch.setdefault('missing_contrast',[]).append(4*one-3*parent)
                        miss=next(j for j in range(4) if j not in active)
                        bound=phase_bound(i,miss,K,M)
                        if i==0:
                            bound=sp.Rational(8,15)+sp.sqrt(31)/30 if label=='Q' else 0
                        bounds.append(dict(register=label,parent=i,missing=miss,
                                           upper=str(bound),value=float(bound)))
                    for norm,vals in evaluate(M,K,np.stack([one])):
                        detail.append(dict(register=label,parent=i,active=''.join(map(str,active)),
                                           norm=norm,weight=str(vals[0])))
            for source,rows in batch.items():
                for norm,vals in evaluate(M,K,np.stack(rows)):
                    if norm=='contrast':
                        for term,scale in [('return',1),('loss',63)]:
                            for budget in (1,2):
                                need=target/(budget*scale)
                                near=min((v for v in vals if v is not None),key=lambda v:abs(v-need))
                                err=gap_eV*(1-near/need)
                                alternatives.append(dict(register=label,n=n,source=source,
                                    term=term,budget=budget,target=float(need),closest=str(near),
                                    trial_minus_observed_eV=float(err)))
                    aggregate.append(dict(register=label,n=n,source=source,norm=norm,
                                          **summary(vals,target)))
    save(HERE/'conventions.csv',alternatives)
    save(HERE/'aggregate.csv',aggregate)
    save(HERE/'placements.csv',detail)
    save(HERE/'phases.csv',bounds)
    for label in ('Q','P'):
        cap=max(r['value'] for r in bounds if r['register']==label)
        assert abs(cap-({'Q':5/6,'P':10/19}[label]))<1e-9
        assert all(r['meets_or_exceeds']==0 for r in aggregate)
    if '--plot' in sys.argv:
        plot(data,aggregate,bounds)


def plot(data,aggregate,bounds):
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    ink,gray,blue,green,red='#112d42','#465e70','#3064a6','#067970','#ae4027'
    fig=plt.figure(figsize=(9,10.8),facecolor='white')
    def label(x,y,message,size=11,color=ink,bold=False,align='left'):
        fig.text(x,y,message,fontsize=size,color=color,va='center',ha=align,
                 fontweight='bold' if bold else 'normal')
    def band(y,height,color):
        fig.add_artist(Rectangle((.06,y),.88,height,color=color,zorder=-1))
    label(.06,.953,'FIELD DYNAMICS    /    NUCLEAR SHELL CLOSURE LAB                                  TESTS  44 – 46',10,green,True)
    label(.06,.906,'Four helium nuclei and the oxygen gap',23,ink,True)
    label(.06,.864,'The measured energy is close to a simple fraction. Can the 64-address read produce it?',11,gray)
    band(.738,.092,'#edf4f6')
    q4=data['Q4']
    q3=(data['shortfall']+q4)/2
    for x,title,value in [(.08,'Four helium-4 atoms',4*data['B_alpha']),(.38,'Oxygen-16',data['B_oxygen']),(.655,'Gain over four helium',q4)]:
        label(x,.802,title,10,gray,True)
        label(x,.766,f'{value:.6f} MeV',14,green if x>.6 else ink,True)
    label(.06,.704,'01     What does the fourth helium add?',14,ink,True)
    for y,title,value,color in [(.654,'Three He → C',q3,blue),(.613,'C + He → O',q4-q3,green)]:
        label(.06,y,title,11,color,True)
        fig.add_artist(Rectangle((.28,y-.011),.432*value/q3,.022,color=color))
        label(.94,y,f'{value:.6f} MeV',11,color,True,'right')
    label(.06,.563,f'The second gain is smaller by {1000*data["shortfall"]:.3f} keV. One sixty-fourth of the first is {1000*q3/64:.3f} keV.',11)
    label(.06,.533,'The difference of 838 eV exceeds the mass uncertainty bound of 0.593 eV.',10,gray)
    label(.06,.473,'02     Which modes can carry the shortfall?',14,ink,True)
    label(.06,.438,'Fraction of carbon contrast power in the modes that return 1/64 after three projections',10,gray)
    ax=fig.add_axes([.32,.238,.60,.157])
    for reg,dy,color in [('Q',.15,blue),('P',-.15,green)]:
        vals=[next(a['max_weight'] for a in aggregate if a['source']==source and a['n']==3
                   and a['register']==reg and a['norm']=='contrast') for source in ('scalar','signed')]
        vals.append(max(b['value'] for b in bounds if b['register']==reg))
        for row,v in zip([2,1,0],vals):
            ax.barh(row+dy,v,height=.24,color=color)
            ax.text(v+.016,row+dy,f'{100*v:.1f}%',va='center',fontsize=9,color=color)
    required=data['required_weight']
    ax.axvline(required,color=red,linestyle='--',lw=1.4)
    ax.text(required,2.55,f'Required   {required:.2%}',color=red,ha='right',fontsize=10,weight='bold')
    ax.set(xlim=(0,1.02),ylim=(-.5,2.45),xticks=[0,.25,.5,.75,1],
           xticklabels=['0','25%','50%','75%','100%'],yticks=[2,1,0],
           yticklabels=['Equal quartets','Balanced signs','Free phases¹'])
    ax.tick_params(length=0,pad=6,labelcolor=gray)
    ax.set_axisbelow(True)
    ax.grid(axis='x',color='#e4ebed')
    for spine in ax.spines.values():
        spine.set_visible(False)
    label(.06,.187,'Q    13 modes',10,blue,True)
    label(.28,.187,'P    17 modes',10,green,True)
    label(.51,.187,'¹ Upper bound at equal quartet power.',9,gray)
    band(.078,.083,'#eef5f2')
    label(.08,.134,'The selected modes exist, but these loads excite too little of them.',11,green,True)
    label(.08,.102,'A loss model fits with a free phase. The mass gap alone cannot select an impedance.',10)
    label(.06,.043,'AME2020 atomic masses  •  Exploratory comparison using one carbon gain as the energy scale.',9,gray)
    for ext in ['pdf','png']:
        fig.savefig(HERE/('oxygen-modes.'+ext),dpi=180)
    plt.close(fig)


if __name__=='__main__':
    run()
