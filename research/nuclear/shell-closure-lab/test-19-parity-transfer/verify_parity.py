"""Test 19. Transfer the fixed even-even training results to the three odd lattices."""
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "test-17-element-transfer"))
import verify_transfer as tr

m = tr.m
f = m.f
ORDER = ["even-odd", "odd-even", "odd-odd"]


def valence(z,n,ends):
    def d(x):
        return abs(x[:,None]-ends).min(axis=1)
    return sum(f.fill.share(d((z+i)//2),d((n+j)//2))
               for i in (0,1) for j in (0,1))/4


def stencils(z,n):
    index = {k:i for i,k in enumerate(zip(z,n))}
    centers = sorted((p+2,q-2) for p,q in index if
                     all((p+2+i,q-2+j) in index for i,j in m.a.STENCIL))
    D = np.zeros((len(centers),len(index)),int)
    for row,(p,q) in zip(D,centers):
        for (i,j),s in m.a.STENCIL.items():
            row[index[p+i,q+j]] = s
    for x in (z,n,z+n):
        assert not (D@np.eye(len(np.unique(x)),dtype=int)[np.unique(x,return_inverse=True)[1]]).any()
    return np.array(centers), D


def summarize(rows, tags):
    scores = {}
    for label in ORDER+["pooled","away"]:
        part = [r for r in rows if label=="pooled" or r['parity']==label or
                (label=="away" and r['away'])]
        y = np.array([r["measured"] for r in part])
        err = {k:np.array([r[k] for r in part])-y for k in tags}
        scores[label] = dict(count=len(part), MAE={k:abs(x).mean() for k,x in err.items()},
                             RMSE={k:m.rms(x) for k,x in err.items()},
                             bias={k:x.mean() for k,x in err.items()})
    return scores


def diagnostics(z,n,obs,pred,shapes,slopes,contrasts,masses):
    # Post-score checks. No change to parameters, selection or primary metrics.
    region = []
    for name,rows in [('six',contrasts),('local',masses)]:
        Z = np.array([r['Z'] for r in rows])
        def absolute(tag):
            return np.array([abs(r[tag]-r['measured']) for r in rows])
        diff = absolute('constant')-absolute('valence')
        for lo,hi in tr.BANDS+[(21,120),(41,120),(1,120)]:
            x = diff[(Z>=lo)&(Z<=hi)]
            region.append(dict(metric=name,low=lo,high=hi,count=len(x),better=sum(x>1e-8),
                          worse=sum(x< -1e-8),mean_gain_keV=1000*x.mean(),median_gain_keV=1000*np.median(x)))
    f.write(HERE/'regions.csv',region)
    # Keep exactly the Test 03 zinc-offset baseline for every direct prediction.
    # No new offset to compensate for the sharing term.
    matched = (z+n>=4)&(z+n<=208)&np.isfinite(pred['FRDM2012']+pred['HFB14'])
    odd = z%2+n%2>0
    out = {}
    for label,mask in [('odd',odd),('odd_matched',odd&matched),('matched',matched)]:
        direct = {k:pred['zero']+shapes[k]*(slopes(z) if k=='valence' else 1.)
                  for k in ['zero','constant','fixed','valence']}
        if 'matched' in label:
            direct.update({k:pred[k] for k in ['FRDM2012','HFB14']})
        out[label] = dict(count=sum(mask), MAPE_percent={
            tag:100*abs((x[mask]-obs[mask])/obs[mask]).mean() for tag,x in direct.items()})
    return out


def draw(scores):
    import matplotlib.pyplot as plt
    fig,axes = plt.subplots(1,2,figsize=(11.5,5.2))
    fig.subplots_adjust(left=.137,right=.97,bottom=.27,top=.74,wspace=.24)
    text = '#16324a'
    green = '#00776d'
    grey = '#607389'
    fig.text(.05,.92,'Does shell distance transfer to odd inventories?',fontsize=18,
             color=text,weight='bold')
    fig.text(.05,.86,'Test 19    /    AME2020    /    Coefficients learned on even-even nuclei only',
             fontsize=11,color=grey)
    for i,(metric,label) in enumerate([('six','Six-mass comparison'),('local','Missing binding from neighbors')]):
        ax=axes[i]
        for j,group in enumerate(ORDER+['pooled']):
            v = scores[metric][group]['MAE']
            x,y = 1000*v['constant'],1000*v['valence']
            ax.plot([x,y],[j,j],lw=3,color='#b4c5d2')
            for value,color,direction in [(x,grey,1),(y,green,-1)]:
                ax.scatter(value,j,color=color,s=60,zorder=3)
                ax.annotate(f'{value:.1f}',(value,j),xytext=(direction*8,0),textcoords='offset points',
                            ha='right' if direction<0 else 'left',va='center',color=color,fontsize=10)
        ax.set_yticks(range(4),['Even Z, odd N','Odd Z, even N','Odd Z, odd N','Pooled'] if i==0 else [])
        ax.set(ylim=(3.6,-.6),xlabel='Mean absolute error (keV)')
        ax.set_xlim((345,490) if i==0 else (275,445))
        ax.tick_params(length=0,pad=6,colors=text)
        ax.set_title(label,color=text,fontsize=12,weight='bold',pad=12)
        ax.spines[:].set_visible(False)
        ax.grid(axis='x',color='#e6ebef',zorder=-1)
        ax.axhline(2.5,color='#d9e1e6',lw=.8)
    fig.text(.05,.12,'●  Valence distance',color=green,weight='bold')
    fig.text(.28,.12,'●  Constant parabolic sharing',color=grey,weight='bold')
    fig.text(.05,.055,'Lower is better. The 1,084 comparisons and 1,810 recoveries share measurements. Most of the recovery gain occurs at low Z.',fontsize=9,color=text)
    for ext in ['pdf','png']:
        fig.savefig(HERE/('parity-transfer.'+ext),dpi=165)


def run():
    t = tr.Trial()
    c = np.array([t.select(j)[1]['valence'] for j in range(len(tr.BANDS))])
    _,z,n,names,obs,pred = f.masses({})
    C = .75*f.fill.XI
    ends = f.fill.P
    shapes = dict(zero=np.zeros(len(z)), constant=pred['constant']-pred['zero'],
                  valence=valence(z,n,ends), fixed=C*valence(z,n,ends))
    for step,tag in [(-1,'earlier'),(1,'later')]:
        shifted = ends.copy()
        shifted[1:-1] += step
        shapes[tag] = valence(z,n,shifted)
    np.testing.assert_allclose(shapes['valence'][(z%2+n%2)==0],t.shapes['valence'])
    def slopes(Z):
        band = np.searchsorted([b for a,b in tr.BANDS],Z)
        return c[band]
    contrasts, masses = [], []
    for group, (pz,pn) in zip(ORDER, [(0,1),(1,0),(1,1)]):
        mask = (z%2==pz) & (n%2==pn)
        Z,N,Y,B = z[mask],n[mask],obs[mask],pred['previous'][mask]
        labels = np.asarray(names)[mask]
        assert not (set(zip(Z,N)) & set(t.keys))
        centers,D = stencils(Z,N)
        gram = D.T @ D
        count = gram.diagonal().copy()
        active = count>0
        W = -gram/np.maximum(1,count[:,None])
        np.fill_diagonal(W,0.)
        y = D@Y
        pure = ~(D[:,Z==N]!=0).any(axis=1)
        pred6,pred1 = {},{}
        for tag,all_values in shapes.items():
            x = all_values[mask]
            trainable = tag in ('valence','earlier','later')
            pred6[tag] = D@B+(D@x)*(slopes(centers[:,0]) if trainable else 1.)
            pred1[tag] = B+W@(Y-B)+(x-W@x)*(slopes(Z) if trainable else 1.)
            if not trainable:
                np.testing.assert_allclose(pred1[tag][active],
                      (Y-D.T@(y-pred6[tag])/np.maximum(1,count))[active],atol=1e-9)
        for i,(p,q) in enumerate(centers):
            contrasts.append(dict(parity=group,Z=p,N=q,away=int(pure[i]),coefficient=slopes(p),
                 measured=y[i],**{k:v[i] for k,v in pred6.items()}))
        for i in np.flatnonzero(active):
            masses.append(dict(parity=group,isotope=labels[i],Z=Z[i],N=N[i],
                 neighbor_sets=count[i],away=int(Z[i]!=N[i]),coefficient=slopes(Z[i]),
                 measured=Y[i],**{k:v[i] for k,v in pred1.items()}))
    f.write(HERE/'comparisons.csv',contrasts)
    f.write(HERE/'recovery.csv',masses)
    scores = dict(six=summarize(contrasts,shapes),local=summarize(masses,shapes))
    def win(key):
        def improves(e):
            return e['valence']<min(e['constant'],e['zero'])
        return all(improves(x[key]['MAE']) for x in scores.values())
    wins = sum(win(k) for k in ORDER)
    direct = diagnostics(z,n,obs,pred,shapes,slopes,contrasts,masses)
    if '--plot' in sys.argv:
        draw(scores)
    f.record(HERE,dict(direct=direct,coefficients=c,sites=sum(z%2+n%2>0),scores=scores,
                       groups_won=wins,passed=win('pooled') and wins>=2))
    for name,s in scores.items():
        for label,row in s.items():
            print(name,label,row['count'],f.clean(row['MAE']))
        print('RMSE',f.clean(s['pooled']['RMSE']))


if __name__=='__main__':
    run()
