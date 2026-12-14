"""Matched model ablation. Refit on the same mass support, using archived physical surfaces."""
from pathlib import Path
import sys, csv
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
S=ROOT/'studies'
sys.path.insert(0,str(S/'tetrix-voids/masses'))
from benchmark import g,inp,masks,measure,shared,transfer,sig

def load(f):
    with (S/f).open() as fp:return list(csv.DictReader(fp))
def save(f,rows):
    with (ROOT/'synthesis'/f).open('w',newline='') as fp:
        w=csv.DictWriter(fp,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)
def surface(name):
    a=np.full((93,93),np.nan)
    for r in front:
        i,j=int(r['p']),int(r['n'])
        a[i,j]=a[j,i]=float(r[name])
    assert np.isfinite(a).all()
    return a
front=load('tetrix-origin/stage_surfaces.csv')
gates=load('tetrix-mev/power.csv')
assert [int(r['A']) for r in gates]==list(range(257))
power=np.array([float(r['face']) for r in gates])
groups=[]; detail=[]; coeff=[]
for mode in ['proton','neutron','later']:
    if mode=='later':
        z,n,y,tr=transfer()
        keep=np.max(z+n,axis=1)<=256
        z,n,y,tr=z[keep],n[keep],y[keep],tr[keep]
        folds=[('2016',tr,~tr)]
        use=~tr
    else:
        u=inp.main&(inp.Z+inp.N<=256)
        z,n=inp.z[u],inp.n[u]
        y=inp.b[u]@sig
        use=np.ones(len(y),bool)
        folds=list(masks(z if mode=='proton' else n,use))
    assert use.sum()==(46 if mode=='later' else 1728)
    A=z+n
    bulk=np.column_stack([(-(n-z)**2/A)@sig,(-abs(n-z))@sig])
    share=measure(z,n,shared())
    offset=(z*n/4)@sig
    mass_slope=(A**3/24)@sig
    gate=-power[A]@sig
    def field(k):return measure(z,n,surface('prefix_'+k))
    final=field('contacts_equal')
    cols={
        'reference':[share], 'refit_shell':[share], 'offset':[share,offset],
        'smooth':[share,offset,mass_slope], 'no_contacts':[share,offset,field('plain_equal')],
        'completed':[share,offset,final], 'completed_gate':[share,offset,final,gate],
        'up':[share,offset,field('contacts_up_131721')], 'down':[share,offset,field('contacts_down_131721')]}
    errors={k:np.full(len(y),np.nan) for k in cols}
    for band,tr,te in folds:
        c=g.fit(bulk[tr],y[tr])
        fixed=np.array([23.29,g.fit(bulk[tr,1:2],y[tr]-23.29*bulk[tr,0])[0]]) if mode!='later' else c
        for name,values in cols.items():
            X=np.column_stack(values)
            b=fixed if name=='reference' else c
            r=y-bulk@b
            beta=g.fit(X[tr],r[tr])
            errors[name][te]=X[te]@beta-r[te]
            coeff.append(dict(split=mode,band=band,model=name,train=tr.sum(),test=te.sum(),
                  symmetry=b[0],wigner=b[1],shell=beta[0],offset=beta[1] if len(beta)>1 else '',
                  feature=beta[2] if len(beta)>2 else '',gate=beta[3] if len(beta)>3 else ''))
    prior=load('tetrix-mev/'+('later.csv' if mode=='later' else 'predictions.csv'))
    if mode!='neutron':
        ref={(int(r['Z']),int(r['N'])):float(r['shell'])-float(r['measured_D']) for r in prior}
        np.testing.assert_allclose(errors['reference'][use],[ref[a,b] for a,b in zip(z[use,0],n[use,0])],atol=1e-8)
    for i in np.flatnonzero(use):
        detail.append(dict(split=mode,Z=z[i,0],N=n[i,0],A=A[i,0],observed=y[i],**{k:v[i] for k,v in errors.items()}))
    for label,mask in [('all',use)]+([] if mode=='later' else [('target_to_192',A[:,0]<=192),('center192',A[:,0]==194),('center184_200',(A[:,0]>=186)&(A[:,0]<=202))]):
        for name,e in errors.items():
            a=abs(e[mask]); d=a-abs(errors['completed'][mask])
            assert np.isfinite(a).all()
            groups.append(dict(split=mode,sample=label,model=name,n=len(a),mae=a.mean(),median=np.median(a),change_vs_completed_keV=d.mean()*1000,better=(d< -1e-9).sum(),worse=(d>1e-9).sum()))
            if label in ('all','center192') and mode!='neutron':print(mode,label,name,round(a.mean(),6))
save('matched.csv',groups);save('matched_errors.csv',detail);save('matched_fits.csv',coeff)
