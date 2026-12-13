"""Test 85. Reproduce with Python 3.10+, NumPy and SciPy."""
from pathlib import Path
import csv
import numpy as np
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
DATA = HERE.parent/'data'
XI = 17*0.51099895069/4
BOUNDARIES = np.array([0,1,4,10,14,25,41,63,92])
H2 = np.array([[1,1],[1,-1]])
H4 = np.kron(H2,H2)


def table(name,rows):
    with (HERE/name).open('w',newline='') as f:
        out = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        out.writeheader()
        for row in rows:
            out.writerow({k:('' if np.isnan(x) else round(float(x),10))
                          if isinstance(x,(float,np.floating)) else x for k,x in row.items()})


def source():
    with (DATA/'ame2020_mass_excess.csv').open() as f:
        data = {(int(r['Z']),int(r['N'])):r for r in csv.DictReader(f)}
    m = {k:float(r['mass_excess_keV'])/1000 for k,r in data.items()}
    b = {(z,n):z*m[1,0]+n*m[0,1]-v for (z,n),v in m.items() if z>0}
    b[0,0] = 0.
    targets = sorted((z,n) for z,n in b if all((z-j,n-j) in b for j in (2,4,6,8)))
    assert len(targets)==1957
    return b,targets,[data[t]['element']+str(sum(t)) for t in targets]


def bulk(limit):
    # Test 01, including the extension above A=208. Work in total MeV.
    a = np.arange(1,limit+1)
    w = np.cumsum(1-2/(1+np.sqrt(1+4*a*a)))/a
    w /= w[63]
    d = w[127]-1
    g = np.minimum(w,2-w)
    g[64:] = np.minimum(g[64:],2-1.5*d-w[:-64])
    g[128:] = np.minimum(g[128:],2-2.25*d-w[:-128])
    return np.r_[0.,a*8.756*g]


def variance(p):
    j = np.maximum(1,np.searchsorted(BOUNDARIES,p))
    left,right = BOUNDARIES[j-1],BOUNDARIES[j]
    return (p-left)*(right-p)/(right-left)


def theory(z,n,env):
    # Existing models from Tests 01-03. z,n are nonempty here.
    a = z+n
    aa,ac = 23.25,.0304*23.25
    k = 4*aa/a+ac/a**(1/3)
    z0 = (4*aa+ac/a**(1/3))/(2*k)
    contact = XI*((z==n)&(z%2==0))
    charge = env[a]-k*(z-z0)**2+contact
    shell = -XI*sum(variance(u//2)+variance((u+1)//2) for u in [z,n])/2
    drop = (15.56*a-17.23*a**(2/3)-.697*z*(z-1)/a**(1/3)
            -23.29*(n-z)**2/a+12*(1-z%2-n%2)/np.sqrt(a))
    return dict(sst=env[a],charge=charge,shell=shell,drop=drop,
                contact=drop+contact,hybrid=charge+shell,drop_shell=drop+contact+shell)


def ladder(b,targets):
    # The four preceding nuclei are the only measured regressors.
    return np.array([[b[z-j,n-j] for j in (8,6,4,2)] for z,n in targets])


def rectangles(b,targets):
    return np.array([[b.get((z-j,n-k),np.nan) for j,k in [(2,2),(2,0),(0,2)]]
                     for z,n in targets])


def fit_lad(X,y):
    # Dual of minimum absolute loss, with primal/dual objective check.
    rs = linprog(-y,A_eq=X.T,b_eq=np.zeros(X.shape[1]),bounds=(-1,1),method='highs')
    if not rs.success:
        raise RuntimeError(rs.message)
    coef = -rs.eqlin.marginals
    np.testing.assert_allclose(abs(y-X@coef).sum(),-rs.fun,atol=1e-6,rtol=1e-9)
    return coef


def blocked(z,X,y,label):
    out = np.full(len(z),np.nan)
    fits = []
    for band in np.unique(z//10):
        test = (z//10==band)
        # A window ending in [lo,hi] uses proton numbers from lo-8 to hi.
        lo,hi = int(band)*10,int(band)*10+9
        train = (z<lo-8)|(z>hi+8)
        used = lambda mask:set((z[mask,None]-np.arange(0,9,2)).ravel())
        assert not used(test).intersection(used(train))
        coef = fit_lad(X[train],y[train])
        out[test] = X[test]@coef
        fits.append(dict(model=label,Z_min=lo,Z_max=hi,train=train.sum(),test=test.sum(),
                         **{f'b{i}':coef[i] if i<len(coef) else np.nan for i in range(4)}))
    assert np.isfinite(out).all()
    return out,fits


def forecasts(b,targets):
    z,n = np.array(targets).T
    a = z+n
    y = np.array([b[t] for t in targets])
    env = bulk(int(a.max()))
    prior = ladder(b,targets)
    repeat = 2*prior[:,3]-prior[:,2]
    past = np.diff(prior,n=2,axis=1)
    pred = dict(repeat=repeat,capacity=repeat+(133*past[:,0]-2*past[:,1])/131)
    # Relative second differences predicted by smooth and shell models.
    offsets = np.array([4,2,0])
    models = theory(z[:,None]-offsets,n[:,None]-offsets,env)
    curves = {k:np.diff(v,n=2,axis=1).ravel() for k,v in models.items()}
    for key in ['sst','charge','hybrid','drop','contact','drop_shell']:
        pred[key] = repeat+curves[key]
    base = np.column_stack([curves['contact'],curves['shell']])
    wave = past@H2/2
    fits = []
    for name,X in [('scaled',base),('walsh',np.column_stack([base,wave])),
                   ('raw',np.column_stack([base,past]))]:
        correction,log = blocked(z,X,y-repeat,name)
        pred[name] = repeat+correction
        fits.extend(log)
    # A basis change alone must not buy accuracy. Verify predictions too.
    np.testing.assert_allclose(pred['raw'],pred['walsh'],atol=1e-5,rtol=0)
    # Alternative, changed input geometry. Read the mixed Walsh coefficient.
    near = rectangles(b,targets)
    ok = np.isfinite(near).all(1)
    base_rect = near@np.array([-1,1,1])
    block = theory(z[:,None]-[2,2,0,0],n[:,None]-[2,0,2,0],env)
    mixed = {k:v@H4[-1] for k,v in block.items()}
    np.testing.assert_allclose(mixed['shell'],0,atol=1e-11)
    np.testing.assert_allclose(mixed['hybrid'],mixed['charge'],atol=1e-10)
    pred['rect_zero'] = base_rect
    for key in ['charge','drop','contact']:
        pred['rect_'+key] = base_rect+mixed[key]
    for key in ['zero','charge','drop','contact']:
        pred['fallback_'+key] = np.where(ok,pred['rect_'+key],repeat)
    center = np.array([z-2,n-2])
    shell = (np.abs(center[:,:,None]-2*BOUNDARIES[1:8])<=1).any(axis=(0,2))
    return y,pred,ok,shell,fits


def run():
    b,targets,names = source()
    y,pred,ok,shell,fits = forecasts(b,targets)
    z,n = np.array(targets).T
    a = z+n
    allrows = np.ones(len(y),bool)
    groups = {'all':allrows,'through192':a<=192,'matched':ok,
              'matched192':ok&(a<=192),'shell':shell,'other':~shell,
              'even_even':(z%2==0)&(n%2==0),'above192':a>192,'missing':~ok,
              'N=Z':z==n,'no_zinc_window':np.array([
                  not any((i-j,k-j)==(30,34) for j in (0,2,4,6,8)) for i,k in targets])}
    for band in np.unique(z//10):
        groups[f'Z{band*10:03d}'] = (z//10==band)
    stats = []
    for label,mask in groups.items():
        for key,p in pred.items():
            err = abs(y-p)[mask]
            if not len(err) or not np.isfinite(err).all():
                continue
            stats.append(dict(group=label,model=key,n=len(err),MAE=err.mean(),
                              median=np.median(err),RMSE=np.sqrt(np.mean(err**2)),
                              within_1_MeV=sum(err<=1),wins_vs_repeat=sum(err+1e-9<abs(y-pred['repeat'])[mask])))
    table('scores.csv',stats)
    table('fits.csv',fits)
    table('forecasts.csv',[dict(isotope=name,Z=z[i],N=n[i],A=a[i],shell=int(shell[i]),
          rectangle=int(ok[i]),observed=y[i],**{k:v[i] for k,v in pred.items()}) for i,name in enumerate(names)])
    return stats


if __name__=='__main__':
    for row in run():
        if row['group'] in ('all','matched','through192'):
            print(row['group'],row['model'],row['n'],round(row['MAE'],5),row['within_1_MeV'])
