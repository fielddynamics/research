"""Three-neighbor MeV estimates with fixed geometric kernels and training-only slopes."""
import sys
from itertools import product
import numpy as np
from geometry import LAB, HERE, kernels, save
sys.path.insert(0,str(LAB/'test-86-three-neighbor'))
import gate as g

PRIMARY = 'occupied_tetra'
KERNELS = {k:np.array(v,float) for k,v in kernels().items()}
MODELS = {'shell':()}
for kind in ['occupied','bilinear']:
    for tag in KERNELS:
        key=kind+'_'+tag
        MODELS[key]=(key,)
MODELS['two_slopes']=('occupied_Y','occupied_T')


def table(k):
    # Test 93 shared-prefix energy with the diagonal removed.
    a=k-np.diag(np.diag(k))
    f=np.pad(a.cumsum(0).cumsum(1),((1,0),(1,0)))
    i,j=np.indices(f.shape)
    short=np.minimum(i,j)
    return (f[short,i]+f[short,j])/2


def features(cells):
    z,n=cells.transpose(2,0,1)
    data={}
    for tag,k in KERNELS.items():
        sh,bil=g.geom(z,n,k)
        data['bilinear_'+tag]=bil@g.SIGNS
        a=table(k)
        energy=sum(a[((z+i)//2)%64,((n+j)//2)%64]
                   for i,j in product([0,1],repeat=2))/4
        data['occupied_'+tag]=energy@g.SIGNS
    data['share']=sh@g.SIGNS
    return data


def predict(cells,y,trials,temporal=False):
    z,n=cells.transpose(2,0,1)
    base=np.column_stack([(-(n-z)**2/(n+z))@g.SIGNS,(-abs(n-z))@g.SIGNS])
    x=features(cells)
    fits=[]
    err={tag:np.full(len(cells),np.nan) for tag in MODELS}
    for band,tr,te in trials:
        if not temporal:
            assert set(cells[tr,:,0].flat).isdisjoint(cells[te,:,0].flat)
            a=[g.AA,g.lad(base[tr,1:],(y-g.AA*base[:,0])[tr])[0]]
        else:
            a=g.lad(base[tr],y[tr])
        ref=base@a
        for tag,extra in MODELS.items():
            X=np.column_stack([x[t] for t in ('share',)+extra])
            beta=g.lad(X[tr],(y-ref)[tr])
            err[tag][te]=ref[te]+X[te]@beta-y[te]
            fits.append(dict(band=band,model=tag,train=int(tr.sum()),test=int(te.sum()),
                             sym=a[0],wig=a[1],share=beta[0],
                             extra1=beta[1] if extra else '',extra2=beta[2] if len(extra)>1 else ''))
    return err,fits


def score(err,groups):
    rows=[]
    for label,mask in groups.items():
        if not mask.any():
            continue
        baseline=abs(err['shell'][mask])
        for tag,e in err.items():
            a=abs(e[mask])
            assert np.isfinite(a).all()
            rows.append(dict(sample=label,model=tag,n=len(a),MAE=a.mean(),
                             change=(a-baseline).mean(),RMSE=np.sqrt(np.mean(a*a)),
                             better=int((a<baseline-1e-9).sum()),worse=int((a>baseline+1e-9).sum())))
    return rows


def chart():
    b,targets,names=g.source()
    cells=g.corners(targets,set(b))
    z,n=cells[:,0,:].T
    h2=np.all(cells[:,0,:]-cells[:,3,:]==[2,2],axis=1)&(cells[:,1,1]==n)&(cells[:,2,0]==z)
    vals=np.array([[b[tuple(i)] for i in row] for row in cells])
    y=vals@g.SIGNS
    err,fits=predict(cells,y,g.folds(cells,h2))
    old=g.read(LAB/'test-86-three-neighbor/forecasts.csv')
    assert [(int(r['Z']),int(r['N'])) for r in old]==targets
    np.testing.assert_allclose(err['shell'],[float(r['basic_shell'])-float(r['observed']) for r in old],rtol=0,atol=2e-8)
    save('errors.csv',[dict(isotope=names[t],Z=t[0],N=t[1],step2=int(h2[i]),
         B_observed=vals[i,0],**{tag:e[i] for tag,e in err.items()}) for i,t in enumerate(targets)])
    samples={'standard':h2,'A192':h2&(z+n<=192),'full':z>0,'equal':h2&(z==n)}
    for band in np.unique(z//10):
        samples['Z'+str(band*10)]=h2&(z//10==band)
    return score(err,samples),fits


def transfer():
    # Reproduce the Test 91/93 split, using earlier masses at all three corners.
    old_dir=LAB/'test-91-boundary-transfer'
    def masses(path):
        return {(int(r['Z']),int(r['N'])):float(r['mass_excess_keV'])/1000 for r in g.read(path)}
    old=masses(old_dir/'ame2016.csv')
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
    assert (len(train),len(test))==(1915,46)
    cells=np.array(train+test)
    tr=np.arange(len(cells))<len(train)
    y=-np.array([[old[t] if t in old else new[t] for t in cell] for cell in train+test])@g.SIGNS
    err,fits=predict(cells,y,[('AME2016',tr,~tr)],temporal=True)
    refs={(int(r['Z']),int(r['N'])):float(r['local_0_parabolic'])-float(r['B2020'])
          for r in g.read(old_dir/'forecasts.csv') if r['local_0_parabolic']}
    np.testing.assert_allclose(err['shell'][~tr],[refs[t[0]] for t in test],rtol=0,atol=2e-7)
    save('transfer.csv',[dict(Z=t[0][0],N=t[0][1],neighbors=str(t[1:]),
               **{tag:e[i] for tag,e in err.items()}) for i,t in enumerate(test,len(train))])
    return score(err,{'transfer':~tr}),fits


if __name__=='__main__':
    scores,fits=chart()
    scores2,fits2=transfer()
    save('scores.csv',scores+scores2)
    save('fits.csv',fits+fits2)
    for row in scores+scores2:
        if row['sample'] in ['standard','A192','full','transfer'] and row['model'] in ['shell',PRIMARY]:
            print(row)
