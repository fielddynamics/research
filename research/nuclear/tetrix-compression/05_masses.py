"""Controlled comparisons using the archived reference surfaces, mass data and folds."""
from common import *
import sys
sys.path.insert(0,str(ROOT/'reference/studies/tetrix-voids/masses'))
from benchmark import g,inp,masks,measure,shared,transfer,sig

def read(f):
    with open(f) as s:return list(csv.DictReader(s))
front=np.full((93,93),np.nan)
for row in read('reference/studies/tetrix-origin/stage_surfaces.csv'):
    i,j=int(row['p']),int(row['n'])
    front[i,j]=front[j,i]=float(row['prefix_contacts_equal'])
assert np.all(np.isfinite(front))
states=np.load('02-packing/state.npz')
work={key:np.array([float(r['work']) for r in read('04-resonance/summary.csv') if r['model']==key]) for key in ('base','reverse','flat','local')}
prior={(r['split'],r['model']):float(r['mae']) for r in read('reference/frozen.csv') if r['sample']=='all'}
statistics=[];errors=[];fits=[]
for cap in (256,255):
    for split in ['proton','neutron','later']:
        if split=='later':
            z,n,y,tr=transfer()
            keep=(z+n).max(axis=1)<=cap
            z,n,y,tr=z[keep],n[keep],y[keep],tr[keep]
            use=~tr;folds=[('AME2016',tr,use)]
        else:
            keep=inp.main&((inp.z+inp.n).max(axis=1)<=cap)
            z,n=inp.z[keep],inp.n[keep]; y=inp.b[keep]@sig
            use=np.ones(len(y),bool)
            folds=list(masks(z if split=='proton' else n,use))
        A=z+n
        bulk=np.column_stack([(-(n-z)**2/A)@sig,(-abs(n-z))@sig])
        common=[measure(z,n,shared()),(z*n/4)@sig]
        final=measure(z,n,front)
        slope=(A**3/24)@sig
        features={'smooth':slope,'completed':final}
        if cap==256:
            for k,label in [('base','work'),('reverse','reverse'),('flat','flat'),('local','local')]:
                features[label]=work[k][A]@sig
                features[label+'_species']=(work[k][A]*((n-z)/A)**2)@sig
            # Post-comparison controls. No fitted shape parameters.
            x=A/256.
            features['imbalance']=(((n-z)/A)**2)@sig
            features['envelope']=((x*(1-x))**2*((n-z)/A)**2)@sig
            features['surface_symmetry']=((n-z)**2/A**(4/3))@sig
        else:
            for k in ['base','flat','reverse','local']:
                features[k+'_energy']=states[k+'_E'][A]@sig
        designs={k:common+[f] for k,f in features.items()}
        for k,f in features.items():
            if k!='completed':designs['plus_'+k]=common+[final,f]
        designs['smooth2']=common+[slope,(A.astype(float)**4/48)@sig]
        e={k:np.full(len(y),np.nan) for k in designs}
        for band,tr,te in folds:
            beta=g.fit(bulk[tr],y[tr])
            res=y-bulk@beta
            for k,X in designs.items():
                X=np.column_stack(X)
                units=np.max(np.abs(X[tr]),axis=0)
                b=g.fit(X[tr]/units,res[tr])/units
                e[k][te]=X[te]@b-res[te]
                fits.append(dict(cap=cap,split=split,band=band,model=k,train=sum(tr),test=sum(te),symmetry=beta[0],
                    wigner=beta[1],shell=b[0],offset=b[1],feature1=b[2],feature2=b[3] if len(b)==4 else ''))
        names={(int(r['Z']),int(r['N'])):r['element']+str(int(r['Z'])+int(r['N'])) for r in g.read('ame2020_mass_excess')}
        for i in np.flatnonzero(use):
            errors.append(dict(cap=cap,split=split,A=A[i,0],Z=z[i,0],N=n[i,0],nuclide=names[z[i,0],n[i,0]],D=y[i],**{k:r[i] for k,r in e.items()}))
        for group,sel in [('all',use)]+([] if split=='later' else [('through192',A[:,0]<=192),('center192',A[:,0]==194),('window',(A[:,0]>=186)&(A[:,0]<=202))]):
            for k,r in e.items():
                err=np.abs(r[sel])
                gain=np.abs(e['completed'][sel])-err
                assert np.isfinite(err).all()
                if group=='all' and k in ['smooth','completed'] and cap==256:
                    assert abs(err.mean()-prior[split,k])<1e-7
                statistics.append(dict(cap=cap,split=split,sample=group,model=k,n=len(err),mae=err.mean(),vs_completed_keV=1000*gain.mean(),
                    improved=sum(gain>1e-9),worse=sum(gain< -1e-9),bias=r[sel].mean(),median=np.median(err)))
        print(cap,split,use.sum(),flush=True)
    save('05-masses/errors%d.csv'%cap,[r for r in errors if r['cap']==cap])
save('05-masses/scores.csv',statistics)
save('05-masses/fits.csv',fits)
picked=[]
for Z,m in [(2,4),(4,8),(6,12),(8,16),(20,40),(28,56),(30,64),(50,132),(76,192),(78,192),(82,208)]:
    N=m-Z
    r=next((x for x in errors if x['split']=='proton' and x['cap']==256 and x['Z']==Z and x['N']==N),{})
    picked.append(dict(nuclide=names[Z,N],A=m,energy=states['base_E'][m],work=work['base'][m],
        species=work['base'][m]*((N-Z)/m)**2,**{k:r.get(k,'') for k in ('D','completed','work_species','plus_work_species','plus_work')}))
save('05-masses/targets.csv',picked)
