"""Extra diagnostics following the main comparison in TASK.md."""
import csv
import numpy as np
from forecast import (source, forecasts, ladder, rectangles, theory, bulk, fit_lad,
                      table, DATA, H2, H4)


def extra():
    b,targets,names = source()
    z,n = np.array(targets).T
    a = z+n
    y,pred,ok,shell,_ = forecasts(b,targets)
    with (DATA/'FRDM2012.csv').open() as f:
        flag = {(int(r['Z']),int(r['N'])):int(r['source_experimental_flag'])
                for r in csv.DictReader(f)}
    available = {k:v for k,v in b.items() if flag.get(k)==1}
    known = np.array([all((i-j,k-j) in available for j in (2,4,6,8)) for i,k in targets])
    train = known & np.array([t in available for t in targets])
    proxy = known & np.array([flag.get(t)==0 for t in targets])
    assert not any(train&proxy)
    # All training targets and their inputs are historical-flag 1.
    # None of the proxy targets may appear as an input, even to each other.
    assert not {targets[i] for i in np.flatnonzero(proxy)}.intersection(available)
    past = np.diff(ladder(b,targets),n=2,axis=1)
    offsets = np.array([4,2,0])
    model = theory(z[:,None]-offsets,n[:,None]-offsets,bulk(max(a)))
    X = np.column_stack([np.diff(model[k],n=2,axis=1) for k in ['contact','shell']])
    X = np.column_stack([X,past@H2/2])
    coeff = fit_lad(X[train],(y-pred['repeat'])[train])
    print('proxy train size, test size, coefficients',train.sum(),proxy.sum(),coeff)
    scores,records = [],[]
    for block in ('overall','proxy'):
        bank = available if block=='proxy' else b
        use = proxy if block=='proxy' else np.ones(len(y),bool)
        diagonal = pred['repeat']+X@coeff if block=='proxy' else pred['walsh']
        near = rectangles(bank,targets)
        mask = np.isfinite(near).all(1)
        prev = np.array([[bank.get((i-j,k-h),np.nan) for j,h in [(3,3),(3,1),(1,3),(1,1)]]
                         for i,k in targets])
        mixed = prev @ H4[-1]
        valid = mask & np.isfinite(mixed)
        corner = near@np.array([-1,1,1])
        base = np.where(mask,pred['rect_contact'],diagonal)
        methods = dict(capacity=pred['capacity'],repeat=pred['repeat'],diagonal=diagonal,
                       rectangle_repeat=np.where(mask,pred['rect_contact'],pred['repeat']),
                       rectangle_diagonal=base,
                       previous_mixed=np.where(valid,corner+mixed,base),
                       inverse_mass=np.where(valid,corner+mixed*(a-4)/(a-2),base))
        for label,m in [('all',use),('rectangles',use&mask),('both',use&valid),
                        ('A192',use&(a<=192)),('shell',use&shell),('other',use&~shell)]:
            if not m.any():
                continue
            for key,x in methods.items():
                err=abs(x[m]-y[m])
                scores.append(dict(sample=block,group=label,model=key,n=m.sum(),
                    MAE=err.mean(),RMSE=np.mean(err**2)**.5,median=np.median(err),
                    wins_vs_repeat=sum(err+1e-9<abs(pred['repeat'][m]-y[m])),
                    within_1_MeV=sum(err<=1)))
        for i in np.flatnonzero(use):
            records.append(dict(sample=block,isotope=names[i],Z=z[i],N=n[i],
                    rectangle=int(mask[i]),shifted=int(valid[i]),observed=y[i],
                    **{k:v[i] for k,v in methods.items()}))
    table('extra_scores.csv',scores)
    table('extra_forecasts.csv',records)
    return scores


if __name__=='__main__':
    for s in extra():
        if s['group'] in ('all','both','rectangles','A192'):
            print(s['sample'],s['group'],s['model'],s['n'],round(s['MAE'],4),s['within_1_MeV'])
