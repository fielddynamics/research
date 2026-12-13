"""Test 93. An occupied-background extension tested against Proof 32 and Test 86."""
from pathlib import Path
from itertools import product
import csv
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path.insert(0,str(LAB/'test-92-cube-reflection'))
import verify as previous
g,proof = previous.gate,previous.proof
OLD=LAB/'test-91-boundary-transfer'
MODELS = {
    'shell': (), 'bilinear': ('bilinear',),
    'cubic': ('cubic',), 'pi': ('pi',), 'flat': ('flat',),
    'raw': ('raw',), 'count': ('count',), 'inverse_A': ('inverse_A',),
    'inverse_A_cubic': ('inverse_A','cubic'),
    # Exploratory second pass after comparing six-target minimax directions.
    **{'bilinear_'+k: ('bilinear',k) for k in ('raw','cubic','count','flat','pi')},
}


def save(name,rows):
    with (HERE/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def kernels():
    m=previous.matrices()
    m['pi']=previous.first_visits(m['invariant'])
    m['count']=np.ones((64,64))/64
    m['cubic']=m.pop('invariant')
    return m


def table(k):
    """E[p,q] = (b_p * b_q)^T offdiag(K) (b_p + b_q)/2."""
    a=k-np.diag(np.diag(k))
    prefixes=np.pad(a.cumsum(0).cumsum(1),((1,0),(1,0)))
    p,q=np.indices(prefixes.shape)
    s=np.minimum(p,q)
    return (prefixes[s,p]+prefixes[s,q])/2


def surface(z,n,t):
    # Same adjacent-pair averaging and sector reset as Test 86.
    return sum(t[((z+i)//2)%64,((n+j)//2)%64] for i,j in product([0,1],repeat=2))/4


def features(cells,m):
    z,n=cells.transpose(2,0,1)
    x={tag:surface(z,n,table(k))@g.SIGNS for tag,k in m.items()}
    sh,bl=g.geom(z,n,m['cubic'])
    x.update(share=sh@g.SIGNS,bilinear=bl@g.SIGNS,
             inverse_A=(-abs(n-z)/(n+z))@g.SIGNS)
    return x


def fit_models(x,y,ref,train,test,band):
    pred,rows={},[]
    for key,extra in MODELS.items():
        labels=('share',)+extra
        a=np.column_stack([x[name] for name in labels])
        beta=g.lad(a[train],(y-ref)[train])
        pred[key]=ref[test]+a[test]@beta
        rows.append(dict(band=band,model=key,train=int(train.sum()),test=int(test.sum()),
                         share=beta[0],extra1=beta[1] if extra else '',
                         extra2=beta[2] if len(extra)>1 else ''))
    return pred,rows


def score(name,err,mask):
    out=[]
    baseline=np.abs(err['shell'][mask])
    for k,e in err.items():
        a=abs(e[mask])
        out.append(dict(sample=name,model=k,n=len(a),MAE=a.mean(),
                        delta_MAE=(a-baseline).mean(),median=np.median(a),
                        RMSE=np.sqrt(np.mean(a*a)),worst=a.max(),
                        within1=int((a<=1).sum()),better=int((a<baseline-1e-9).sum()),
                        worse=int((a>baseline+1e-9).sum())))
    return out


def chart(m):
    cells,names,h2,h1,vals,x,y,old,_=g.setup()
    z,n=cells[:,0,:].T
    labels=np.array([names[tuple(c)] for c in cells[:,0]])
    f=features(cells,m)
    np.testing.assert_allclose(f['share'],x['share'],atol=1e-12)
    fits=[]
    err={k:np.full(len(y),np.nan) for k in MODELS}
    for lo,tr,te in g.folds(cells,h2):
        if set(cells[tr,:,0].flat)&set(cells[te,:,0].flat):
            raise ValueError('Overlapping elements')
        w=g.lad(x['wig'][tr,None],(y-x['sym'])[tr])[0]
        ref=x['sym']+w*x['wig']
        pred,rows=fit_models(f,y,ref,tr,te,lo)
        fits.extend([dict(**r,wigner=w,symmetry=g.AA) for r in rows])
        for key,a in pred.items():
            err[key][te]=a-y[te]
    if not all(np.isfinite(v).all() for v in err.values()):
        raise ValueError('Missing forecasts')
    prev=g.read(LAB/'test-92-cube-reflection/errors.csv')
    for key,col in [('shell','shell'),('bilinear','invariant')]:
        np.testing.assert_allclose(err[key],[float(r[col]) for r in prev],rtol=0,atol=2e-8)
    six=np.isin(labels,proof.LINES)
    groups={'step2':h2,'step2_A192':h2&(z+n<=192),'all':z>0,'six':six,
            'equal':h2&(z==n),'other':h2&(z!=n)}
    for band in np.unique(z//10):
        groups[f'Z{10*band:03d}']=h2&(z//10==band)
    stats=[s for name,mask in groups.items() if mask.any() for s in score(name,err,mask)]
    records=[dict(isotope=iso,Z=z[i],N=n[i],A=z[i]+n[i],observed=vals[i,0],
                  stencil='h2' if h2[i] else 'h1' if h1[i] else 'tilted',
                  **{k:v[i] for k,v in err.items()}) for i,iso in enumerate(labels)]
    save('errors.csv',records)
    save('six.csv',[row for row in records if row['isotope'] in proof.LINES])
    ids=[list(labels).index(iso) for iso in proof.LINES]
    required=proof.pair(y[ids]-x['sym'][ids])[2]
    print('Si-S required above fixed symmetry',required)
    for k,v in err.items():
        print('Si-S',k,'predicted extra',required+proof.pair(v[ids])[2],
              'max six error',max(abs(v[ids])))
    return stats,fits


def transfer(m):
    def masses(path):
        return {(int(r['Z']),int(r['N'])):float(r['mass_excess_keV'])/1000 for r in g.read(path)}
    old=masses(OLD/'ame2016.csv')
    new=masses(LAB/'data/ame2020_mass_excess.csv')
    def square(key,i=2,j=2):
        z,n=key
        return [key,(z-i,n),(z,n-j),(z-i,n-j)]
    train=[square(k) for k in sorted(old) if min(k)>=2 and sum(k)>=16
           and all(t in old for t in square(k))]
    test=[]
    for k in sorted(set(new)-set(old)):
        for i,j in [(2,2),(2,-2),(-2,2),(-2,-2)]:
            pts=square(k,i,j)
            if all(t in old for t in pts[1:]):
                test.append(pts)
                break
    if (len(train),len(test))!=(1915,46):
        raise ValueError('Test 91 sample mismatch')
    cells=np.array(train+test)
    tr=np.arange(len(cells))<len(train)
    # The four-corner difference cancels all atomic mass reference terms.
    y=-np.array([[old[t] if t in old else new[t] for t in cell] for cell in train+test])@g.SIGNS
    z,n=cells.transpose(2,0,1)
    base=np.column_stack([(-(n-z)**2/(n+z))@g.SIGNS,(-abs(n-z))@g.SIGNS])
    a=g.lad(base[tr],y[tr])
    pred,rows=fit_models(features(cells,m),y,base@a,tr,~tr,'AME2016')
    err={k:v-y[~tr] for k,v in pred.items()}
    refs={(int(r['Z']),int(r['N'])):float(r['local_0_parabolic'])-float(r['B2020'])
          for r in g.read(OLD/'forecasts.csv') if r['local_0_parabolic']}
    np.testing.assert_allclose(err['shell'],[refs[t[0]] for t in test],rtol=0,atol=2e-7)
    save('transfer.csv',[dict(Z=t[0][0],N=t[0][1],neighbors=str(t[1:]),
                              **{k:v[i] for k,v in err.items()}) for i,t in enumerate(test)])
    return (score('AME2016_to_2020',err,np.ones(len(test),bool))+
            score('transfer_A16',err,np.array([sum(t[0])>=16 for t in test])),
            [dict(**r,wigner=a[1],symmetry=a[0]) for r in rows])


if __name__=='__main__':
    m=kernels()
    stats,fits=chart(m)
    later,more=transfer(m)
    save('scores.csv',stats+later)
    save('fits.csv',fits+more)
    for name in MODELS:
        print(name,*(f"{s['sample']}={s['MAE']:.7f}" for s in stats+later
              if s['model']==name and not s['sample'].startswith('Z')))
