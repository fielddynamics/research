"""Test 18. One omitted binding per prediction. Compare global and local interpolation."""
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "test-17-element-transfer"))
import verify_transfer as tr

m = tr.m
f = m.f


def weights(t):
    P = m.projector(t.D)
    local = t.D[:400].T @ t.D[:400]
    result = {}
    for name, matrix in (("global",P), ("local",local)):
        ok = matrix.diagonal()>1e-10
        W = -matrix/np.where(ok,matrix.diagonal(),1.)[:,None]
        np.fill_diagonal(W,0.)
        W[~ok] = 0.
        assert not W.diagonal().any()
        np.testing.assert_allclose(W[ok]@t.U,t.U[ok],atol=1e-9)
        result[name] = (ok,W)
    assert result["global"][0].sum()==655 and result["local"][0].sum()==653
    assert np.all(~result["local"][0] | result["global"][0])
    return result


def predictions(t,W,ok):
    # Relative to baseline g, b_hat(i) = g(i) + sum_{j!=i} W(i,j) * (b(j)-g(j)).
    def predict(g):
        return g+W@(t.obs-g)
    pred = {"additive":predict(np.zeros(len(ok)))}
    pred.update({k:predict(t.base+x) for k,x in t.corr.items()})
    for tag in ("selected","valence"):
        pred[tag] = np.zeros(len(ok))
    for j,(lo,hi) in enumerate(tr.BANDS):
        test = (lo<=t.z)&(t.z<=hi)
        choice, coef, _, train = t.select(j)
        assert not t.D[train][:,test].any()
        # A deliberately altered test band cannot affect either selection or fit.
        saved = t.y.copy()
        t.y[~train] += 10000.
        second, alternative, _, _ = t.select(j)
        t.y = saved
        assert second==choice and alternative==coef
        for tag,k in (("selected",choice),("valence","valence")):
            shift = t.corr[k] if k in t.corr else coef[k]*t.shapes[k]
            pred[tag][test] = predict(t.base+shift)[test]
    for v in pred.values():
        v[~ok] = np.nan
    return pred


def verify_refits(t,pred,ok):
    X = t.U[:,list(m.a.independent(t.U.T))]
    # Include extremes of the grid and all sites added by wider contrasts.
    check = np.unique(np.r_[np.flatnonzero(ok)[::41],np.flatnonzero(ok & ~t.D[:400].any(axis=0)),
                            np.flatnonzero(ok)[-1]])
    for i in check:
        sel = np.arange(len(t.z))!=i
        y = t.obs-t.base-t.corr['constant']
        fit,_,rank,_ = np.linalg.lstsq(X[sel],y[sel],rcond=None)
        assert rank==260
        estimate = t.base[i]+t.corr['constant'][i]+X[i]@fit
        np.testing.assert_allclose(estimate,pred['constant'][i],rtol=0,atol=1e-8)
    return len(check)


def run():
    t = tr.Trial()
    t.near_mass = np.isin(t.z,2*f.fill.P[1:]) | np.isin(t.n,2*f.fill.P[1:])
    methods = weights(t)
    summary = {}
    output = [dict(isotope=name,Z=z,N=n,observed=B,transfer=int(not bad))
              for name,z,n,B,bad in zip(t.names,t.z,t.n,t.obs,t.bad)]
    common = methods['local'][0]
    for method,(ok,W) in methods.items():
        pred = predictions(t,W,ok)
        if method=='global':
            summary['explicit_refits'] = verify_refits(t,pred,ok)
        R = np.eye(len(ok))-W
        noise = W*t.sigma
        errnoise = R*t.sigma
        for i,row in enumerate(output):
            row.update({method+'_'+k:v[i] for k,v in pred.items()})
            row[method+'_count'] = int((t.D[:400,i]!=0).sum()) if method=='local' else int(ok[i])
            for tag,matrix in (('prediction',noise),('error',errnoise)):
                row[method+'_'+tag+'_sigma_ind'] = np.linalg.norm(matrix[i]) if ok[i] else np.nan
                row[method+'_'+tag+'_sigma_max'] = abs(matrix[i]).sum() if ok[i] else np.nan
        scores = {}
        for label, mask in [('all',ok),('common',common),('transfer',ok & ~t.bad),
                            ('closure',ok & t.near_mass),('interior',ok & ~t.near_mass)]:
            def metric(v):
                e = v[mask]-t.obs[mask]
                return dict(MAE=abs(e).mean(),RMSE=m.rms(e),median=np.median(abs(e)),max=max(abs(e)))
            scores[label] = dict(count=mask.sum(),models={k:metric(v) for k,v in pred.items()})
        summary[method] = scores
        print(method, f.clean(scores['all']))
    checks = {}
    for method,group,metric in [('global','all','MAE'),('global','all','RMSE'),('local','common','MAE')]:
        scores = summary[method][group]['models']
        checks[method+'_'+metric] = scores['selected'][metric] < min(
            scores[k][metric] for k in ('zero','constant'))-1e-10
    summary.update(criteria=checks,passed=all(checks.values()))
    f.write(HERE/'predictions.csv',output)
    f.record(HERE,summary)
    print(checks)


if __name__=='__main__':
    run()
