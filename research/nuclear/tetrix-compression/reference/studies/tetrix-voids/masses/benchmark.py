"""Repeat the Test 86 element folds and Test 91 earlier-mass transfer."""
import numpy as np
import inputs as inp
from inputs import g,sig,frac

from itertools import product

def shared():
    L,f=frac(np.arange(93))
    v=L*f*(1-f)
    s=v[:,None]+v[None,:]
    return np.outer(v,v)/np.where(s>0,s,1)
def measure(z,n,t):
    y=sum(t[(z+i)//2,(n+j)//2] for i,j in product(range(2),repeat=2))/4
    return y@sig
def transfer():
    def masses(name):
        return {(int(r['Z']),int(r['N'])):float(r['mass_excess_keV'])/1000 for r in g.read(name)}
    old,new=masses('ame2016'),masses('ame2020_mass_excess')
    def square(k,i=2,j=2):
        z,n=k
        return [k,(z-i,n),(z,n-j),(z-i,n-j)]
    train=[square(k) for k in sorted(old) if min(k)>=2 and sum(k)>=16 and all(t in old for t in square(k))]
    test=[]
    for k in sorted(new.keys()-old.keys()):
        for i,j in product([2,-2],repeat=2):
            cell=square(k,i,j)
            if all(t in old for t in cell[1:]):
                test.append(cell)
                break
    assert (len(train),len(test))==(1915,46)
    cells=train+test
    z,n=np.array(cells).transpose(2,0,1)
    y=-np.array([[old[t] if t in old else new[t] for t in c] for c in cells])@sig
    return z,n,y,np.arange(len(y))<len(train)

def masks(by,main):
    for lo in np.unique((by[:,0]//10)*10):
        te=(by[:,0]//10)*10==lo
        tr=main&~np.any((by>=lo-4)&(by<=lo+9),axis=1)
        assert set(by[te].flat).isdisjoint(by[tr].flat)
        yield lo,tr,te
def evaluate(mode,z,n,y,main,surfs,stats,params):
    Z,N=z[:,0],n[:,0]
    bulk=np.column_stack([(-(n-z)**2/(n+z))@sig,(-abs(n-z))@sig])
    features={k:measure(z,n,t) for k,t in surfs.items()}
    features['constant']=((z*n)/4)@sig
    features['mass_slope']=((z+n)**3/24)@sig
    models={'baseline':['shell'],'smooth':['shell','constant','mass_slope']}
    for k in surfs:
        if k!='shell':
            models[k]=['shell',k]
            models['offset_'+k]=['shell','constant',k]
    if mode.endswith('transfer'):
        folds=[('old',main,~main)]
        groups={'later':~main}
    else:
        folds=list(masks(n if mode=='neutron' else z,main))
        groups={'primary':main,'all':Z>0,'through192':main&(Z+N<=192),'above192':main&(Z+N>192),
                'diagonal':main&(Z==N)&(Z%2==0),'Ne20_Ca40':main&(Z==N)&(Z%2==0)&(Z>=10)&(Z<=20)}
    err={key:np.full(len(y),np.nan) for key in models}
    for lo,tr,te in folds:
        c=np.array([23.29,float(inp.fits[lo]['W'])]) if mode=='original' else g.fit(bulk[tr],y[tr])
        res=y-bulk@c
        for key,names in models.items():
            X=np.column_stack([features[k] for k in names])
            if mode.startswith('joint'):
                par=g.fit(np.column_stack([bulk,X])[tr],y[tr])
                c,w=par[:2],par[2:]
                res=y-bulk@c
            else:
                w=g.fit(X[tr],res[tr])
            params.append(dict(mode=mode,lo=lo,model=key,train=tr.sum(),test=te.sum(),sym=c[0],W=c[1],
                               share=w[0],extra=w[1] if len(w)>1 else '',extra2=w[2] if len(w)>2 else '',extra3=w[3] if len(w)>3 else ''))
            err[key][te]=X[te]@w-res[te]
    if mode=='original':assert np.max(abs(err['baseline']-inp.base))<1e-7
    if mode=='alternative':assert abs(abs(err['baseline'][main]).mean()-.28676702707)<1.e-8
    if mode=='transfer':assert abs(abs(err['baseline'][~main]).mean()-.433718)<1e-6
    for k,e in err.items():
        for group,use in groups.items():
            ae=abs(e[use])
            assert np.isfinite(ae).all()
            gain=abs(err['baseline'][use])-ae
            stats.append(dict(mode=mode,model=k,sample=group,n=use.sum(),MAE=ae.mean(),gain_keV=1000*gain.mean(),
                  RMSE=np.sqrt(np.mean(ae**2)),median=np.median(ae),better=(gain>1e-8).sum(),worse=(gain< -1e-8).sum(),
                  within_MeV=(ae<1).sum()))
    use=~main if mode.endswith('transfer') else Z>0
    g.save('errors_'+mode,[dict(Z=Z[i],N=N[i],A=Z[i]+N[i],observed_delta=y[i],**{k:e[i] for k,e in err.items()})
                          for i in np.flatnonzero(use)])
def run():
    vals=g.read('full_surfaces')
    surfs={'shell':shared()}
    for k in list(vals[0])[2:]:
        t=np.zeros((93,93))
        for row in vals:
            i,j=int(row['p']),int(row['n'])
            t[i,j]=t[j,i]=float(row[k])
        surfs[k]=t
    stats,params=[],[]
    for mode in ['original','alternative','neutron','joint']:
        evaluate(mode,inp.z,inp.n,inp.b@sig,inp.main,surfs,stats,params)
    for mode in ('transfer','joint_transfer'):
        evaluate(mode,*transfer(),surfs,stats,params)
    g.save('scores',stats)
    g.save('coefficients',params)
    print('MAE original, alternative, neutron, joint, later, joint later, alternative through 192, alternative six')
    for key in dict.fromkeys(r['model'] for r in stats):
        matched=[r for r in stats if r['model']==key]
        cells=[r for r in matched if r['sample'] in ['primary','later']]
        cells+=[r for r in matched if r['mode']=='alternative' and r['sample'] in ['through192','Ne20_Ca40']]
        print(key,*['%.6f'%r['MAE'] for r in cells])
if __name__=='__main__':run()
