"""Smaller step control and diagnostic mixture. Run after transfer.py."""
import csv
import numpy as np
from forecast import DATA,HERE,source,table,blocked,fit_lad


def local():
    b,_,_ = source()
    with (DATA/'FRDM2012.csv').open() as f:
        flag={(int(x['Z']),int(x['N'])):int(x['source_experimental_flag']) for x in csv.DictReader(f)}
    history = {k:v for k,v in b.items() if flag.get(k)==1}
    with (HERE/'extra_forecasts.csv').open() as f:
        rows=list(csv.DictReader(f))
    records,scores = [],[]
    for sample,bank in [('overall',b),('proxy',history)]:
        sub=[r for r in rows if r['sample']==sample]
        def vals(key):
            return np.array([float(r[key]) for r in sub])
        z=vals('Z').astype(int)
        n=vals('N').astype(int)
        observed=vals('observed')
        def unit_step(i,k):
            # Equate adjacent unit-step mixed differences. The common middle mass cancels.
            return (bank.get((i-1,k),np.nan)+bank.get((i,k-1),np.nan)
                    -bank.get((i-2,k-1),np.nan)-bank.get((i-1,k-2),np.nan)+bank.get((i-2,k-2),np.nan))
        gk = np.array([unit_step(i,k) for i,k in zip(z,n)])
        ok = np.isfinite(gk)
        shared = ok & (vals('shifted')==1)
        second = vals('inverse_mass')
        direct = np.where(ok,gk,second)
        mix = direct.copy()
        if sample=='overall':
            X=(second-gk)[shared,None]
            residual=(observed-gk)[shared]
            shift,log=blocked(z[shared],X,residual,'mix')
            table('mix_fits.csv',log)
            mix[shared] += shift
            # Proxy blend may train only on rows with *all* inputs and target flagged.
            dest=[(i,k) for i,k in zip(z,n)]
            offsets=[(0,0),(1,0),(0,1),(2,1),(1,2),(2,2),(2,0),(0,2),(3,3),(3,1),(1,3),(1,1)]
            hist=np.array([all((i-d,k-e) in history for d,e in offsets) for i,k in dest])
            assert (hist<=shared).all()
            coefficient=fit_lad((second-gk)[hist,None],(observed-gk)[hist])[0]
            print('historical mix trained',hist.sum(),'weight',coefficient)
        else:
            mix[shared] += coefficient*(second-gk)[shared]
        predictions = dict(capacity=vals('capacity'),repeat=vals('repeat'),
                           diagonal=vals('diagonal'),step2_path=second,
                           unit_first=direct,combined=mix)
        for key,mask in [('all',np.ones(len(z),bool)),('both',shared),('unit',ok),
                         ('through192',z+n<=192),('symmetric',z==n)]:
            if not mask.any():
                continue
            for name,p in predictions.items():
                err=abs(p-observed)[mask]
                scores.append(dict(sample=sample,group=key,model=name,n=len(err),MAE=err.mean(),
                       median=np.median(err),RMSE=np.mean(err**2)**.5,
                       within_1_MeV=sum(err<=1),wins_vs_repeat=sum(err+1e-8<abs(vals('repeat')-observed)[mask])))
        for i,r in enumerate(sub):
            route = ('unit' if ok[i] else 'step2' if int(r['shifted']) else
                     'rectangle' if int(r['rectangle']) else 'diagonal')
            records.append(dict(sample=sample,isotope=r['isotope'],Z=z[i],N=n[i],
                        route=route,both=int(shared[i]),observed=observed[i],
                        **{k:v[i] for k,v in predictions.items()}))
    table('local_scores.csv',scores)
    table('local_forecasts.csv',records)
    return scores


if __name__=='__main__':
    for r in local():
        if r['group'] in ('all','both','through192'):
            print(r['sample'],r['group'],r['n'],r['model'],round(r['MAE'],6),r['within_1_MeV'])
