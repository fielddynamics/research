"""Test 86. Single missing binding from three lighter neighbors."""
import csv
from pathlib import Path
from itertools import product
import numpy as np
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
AA = 23.29
XI = 17*.51099895069/4
EDGES = np.array([0,1,4,10,14,25,41,63,92])
SIGNS = np.array([1.,-1.,-1.,1.])


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def write(name,rows):
    with (HERE/name).open('w',newline='') as fp:
        out=csv.DictWriter(fp,fieldnames=rows[0],lineterminator='\n')
        out.writeheader()
        for row in rows:
            out.writerow({k:round(float(x),11) if isinstance(x,(float,np.floating)) else x
                          for k,x in row.items()})


def source():
    raw=read(LAB/'data/ame2020_mass_excess.csv')
    m={(int(r['Z']),int(r['N'])):float(r['mass_excess_keV'])/1000 for r in raw}
    b={(z,n):z*m[1,0]+n*m[0,1]-v for (z,n),v in m.items() if z>0}
    symbols={int(r['Z']):r['element'] for r in raw}
    # Reconstruct the Test 85 availability list. No diagonal mass values enter.
    targets=sorted((z,n) for z,n in b if all((z-i,n-i) in b or
                   (z-i,n-i)==(0,0) for i in [2,4,6,8]))
    names={k:symbols[k[0]]+str(sum(k)) for k in b}
    return b,targets,names


def corners(targets,available):
    steps=[(i,j) for i,j in product(range(5),repeat=2) if 0<i+j<=4]
    pairs=[(a,b) for a,b in product(steps,repeat=2) if a[0]*b[1]>a[1]*b[0]]
    pairs.sort(key=lambda ab:(sum(map(sum,ab)),sum(x*x for p in ab for x in p),ab))
    order=[((2,0),(0,2)),((1,0),(0,1))]+pairs
    cells=[]
    for z,n in targets:
        for (i,j),(u,v) in order:
            points=[(z,n),(z-i,n-j),(z-u,n-v),(z-i-u,n-j-v)]
            if all(k in available for k in points[1:]):
                cells.append(points)
                break
        else:
            raise ValueError((z,n))
    return np.array(cells)


def projector():
    turn=np.eye(4)[:,[0,2,3,1]]
    rot=np.kron(turn,np.kron(turn,turn))
    Q=(np.eye(64)+rot+rot.T)/3
    P=np.ones((4,4))/4
    mid=np.kron(np.eye(4),np.kron(np.eye(4)-P,P))
    return Q@mid


def occupancy(p):
    j=np.maximum(1,np.searchsorted(EDGES,p))
    k=p-EDGES[j-1]
    capacity=EDGES[j]-EDGES[j-1]
    return k*(1-k/capacity)


def geom(z,n,K):
    # G[p,q] is the inner product of the projected prefixes for a projector K.
    G=np.pad(K.cumsum(0).cumsum(1),((1,0),(1,0)))
    sh=np.zeros_like(z,dtype=float)
    mid=sh.copy()
    for i,j in product([0,1],repeat=2):
        p,q=(z+i)//2,(n+j)//2
        x,y=occupancy(p),occupancy(q)
        sh += x*y/np.where(x+y==0,1,x+y)/4
        mid += G[p%64,q%64]/4
    return sh,mid


def inputs(cells):
    z,n=cells.transpose(2,0,1)
    a=z+n
    sym=-AA*(n-z)**2/a
    wig=-abs(n-z)
    smooth=(sym-17.23*a**(2/3)-.697*z*(z-1)/a**(1/3)
            +12*(1-z%2-n%2)/np.sqrt(a))
    contact=XI*((z==n)&(z%2==0))
    sh,mid=geom(z,n,projector())
    return {key:v@SIGNS for key,v in dict(sym=sym,wig=wig,smooth=smooth,
            contact=contact,share=sh,mid=mid).items()}


def midpoint(z,n,h):
    M=z+n-h
    return 2*AA*h*h/M*(1-(n-z)**2/(M*M-h*h))


def lad(X,y):
    # Absolute loss via the dual. Check the attained primal objective.
    opt=linprog(-y,A_eq=X.T,b_eq=np.zeros(X.shape[1]),bounds=(-1,1),method='highs')
    if not opt.success:
        raise RuntimeError(opt.message)
    w=-opt.eqlin.marginals
    np.testing.assert_allclose(np.sum(abs(y-X@w)),-opt.fun,rtol=1e-9,atol=1e-6)
    return w


def folds(cells,h2):
    z=cells[:,0,0]
    for band in np.unique(z//10):
        lo=10*int(band)
        test=z//10==band
        train=h2 & ~np.any((cells[:,:,0]>=lo-4)&(cells[:,:,0]<=lo+9),axis=1)
        assert set(cells[train,:,0].flat).isdisjoint(cells[test,:,0].flat)
        yield lo,train,test


def fit(cells,h2,x,y):
    pred={'zero':np.zeros(len(y)),'sym':x['sym'],'smooth':x['smooth'],
          'contact':x['smooth']+x['contact']}
    fits=[]
    for lo,tr,te in folds(cells,h2):
        for tag,base in [('basic','sym'),('physics','smooth')]:
            wigner=lad(x['wig'][tr,None],(y-x[base])[tr])[0]
            ref=x[base]+wigner*x['wig']
            for label,cols in [('null',[]),('shell',['share']),('middle',['mid']),
                               ('both',['share','mid']),('fixed',['share'])]:
                out=pred.setdefault(tag+'_'+label,np.full(len(y),np.nan))
                coefs={}
                if cols:
                    X=np.column_stack([x[k] for k in cols])
                    beta=np.array([.75*XI]) if label=='fixed' else lad(X[tr],(y-ref)[tr])
                    coefs=dict(zip(cols,beta))
                    out[te]=ref[te]+X[te]@beta
                else:
                    out[te]=ref[te]
                fits.append(dict(Z_lo=lo,Z_hi=lo+9,train=tr.sum(),test=te.sum(),
                                 baseline=tag,model=label,W=wigner,
                                 shell=coefs.get('share',0),middle=coefs.get('mid',0)))
    assert all(np.isfinite(v).all() for v in pred.values())
    return pred,fits


def evaluate(groups,y,pred):
    rows=[]
    for group,mask in groups.items():
        if not mask.any():
            continue
        for model,f in pred.items():
            err=f[mask]-y[mask]
            a=abs(err)
            baseline=pred['basic_null' if model.startswith('basic') else 'physics_null']
            diff=a-abs(baseline[mask]-y[mask])
            rows.append(dict(sample=group,model=model,n=len(err),MAE=a.mean(),
                             median=np.median(a),RMSE=np.sqrt(np.mean(err**2)),bias=err.mean(),
                             within_200keV=(a<=.2).sum(),within_1MeV=(a<=1).sum(),
                             better=(diff < -1e-9).sum(),worse=(diff>1e-9).sum()))
    return rows


def setup():
    b,targets,names=source()
    cells=corners(targets,set(b))
    z,n=cells[:,0,:].T
    h2=np.all(cells[:,0,:]-cells[:,3,:]==[2,2],axis=1)&(cells[:,1,1]==n)&(cells[:,2,0]==z)
    h1=np.all(cells[:,0,:]-cells[:,3,:]==[1,1],axis=1)
    values=np.array([[b[tuple(i)] for i in row] for row in cells])
    y=values@SIGNS
    x=inputs(cells)
    pred,fits=fit(cells,h2,x,y)
    return cells,names,h2,h1,values,x,y,pred,fits


def run():
    cells,names,h2,h1,values,x,y,pred,fits=setup()
    z,n=cells[:,0,:].T
    shell=(abs(np.array([z-2,n-2])[:,:,None]-2*EDGES[1:8])<=1).any(axis=(0,2))
    groups={'primary':h2,'all':z>0,'unit':h1,'tilted':~(h2|h1),
            'primary192':h2&(z+n<=192),'all192':z+n<=192,
            'even_even':h2&(z%2==0)&(n%2==0),'equal':h2&(z==n),
            'delta_one':h2&(abs(z-n)==1),'away':h2&(abs(z-n)>=2),
            'shell':h2&shell,'other':h2&~shell,'active':h2&(abs(x['mid'])>1e-10)}
    for band in np.unique(z//10):
        groups[f'Z{10*band:03d}']=h2&(z//10==band)
    stats=evaluate(groups,y,pred)
    write('scores.csv',stats)
    write('fits.csv',fits)
    rows=[]
    for i,points in enumerate(cells):
        t,u,v,w=[names[tuple(k)] for k in points]
        rows.append(dict(isotope=t,Z=z[i],N=n[i],A=z[i]+n[i],fold=10*(z[i]//10),
                    stencil='h2' if h2[i] else 'h1' if h1[i] else 'tilted',
                    plus_1=u,plus_2=v,minus=w,observed=values[i,0],D_observed=y[i],
                    D_sym=x['sym'][i],delta_D=y[i]-x['sym'][i],
                    D_wigner_per_W=x['wig'][i],D_share=x['share'][i],D_middle=x['mid'][i],
                    **{model:values[i,1]+values[i,2]-values[i,3]+f[i] for model,f in pred.items()}))
    write('forecasts.csv',rows)
    return stats


if __name__=='__main__':
    for r in run():
        if r['sample'] in ['primary','all','equal','active']:
            print(r['sample'],r['n'],r['model'],round(r['MAE'],6),r['better'],r['worse'])
