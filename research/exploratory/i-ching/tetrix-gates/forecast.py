"""Retrospective test of one added geometry coefficient. Run with python -B."""
import numpy as np
from lab import benchmark as g
from hexagrams import curves
P=curves()
def feat(c):
    x=g.inputs(c)
    a=c.sum(axis=2)
    assert np.all(a<=256)
    for k,t in P.items():x[k]=-t[a]@g.SIGNS
    return x
models=['shell',*P,'penalty']
coefs=[]
def predict(c,obs,folds,year=False):
    x=feat(c)
    out={k:np.full(len(obs),np.nan) for k in models}
    for band,tr,te in folds:
        if year:
            B=np.stack([x['sym']/g.AA,x['wig']],axis=1)
            base=B@g.lad(B[tr],obs[tr])
        else:
            base=x['sym']+x['wig']*g.lad(x['wig'][tr,None],(obs-x['sym'])[tr])[0]
        for k in models:
            X=np.column_stack([x['share']]+([x['face' if k=='penalty' else k]] if k!='shell' else []))
            beta=g.lad(X[tr],(obs-base)[tr])
            if k=='penalty' and beta[1]<0:
                # Convex profiled absolute loss is minimized on the boundary.
                beta=np.array([g.lad(X[tr,:1],(obs-base)[tr])[0],0.])
            out[k][te]=(base+X@beta)[te]
            coefs.append(dict(fold=band,model=k,ntrain=tr.sum(),ntest=te.sum(),
                           shell=beta[0],energy_penalty=beta[1] if len(beta)>1 else ''))
    return out
def primary():
    b,targets,names=g.source()
    c=g.corners(targets,set(b))
    h=np.all(c==c[:,:1,:]-np.array([[0,0],[2,0],[0,2],[2,2]]),axis=(1,2))
    assert h.sum()==1732
    print('primary cases before depth cutoff',len(c[h]),'above 256',sum(c[h,0].sum(axis=1)>256))
    c=c[h&(c[:,0].sum(axis=1)<=256)]
    z,n=c[:,0].T
    y=np.array([[b[tuple(p)] for p in row] for row in c])@g.SIGNS
    pred=predict(c,y,g.folds(c,np.ones(len(c),bool)))
    assert all(np.isfinite(f).all() for f in pred.values())
    g.write('predictions.csv',[dict(isotope=names[tuple(t)],Z=t[0],N=t[1],A=sum(t),midpoint=sum(t)-2,
        measured_D=y[i],**{k:f[i] for k,f in pred.items()}) for i,t in enumerate(c[:,0])])
    a=z+n
    for label,q in [('primary',a>0),('through192',a<=192),('center192',a==194),('target192',a==192),
                    ('center184_200',(a>=186)&(a<=202)),('center64',a==66),('center128',a==130)]:
        score(label,pred,y,q)
    # Remove all training stencils that touch the test interval in A, across all Z.
    test=(a>=186)&(a<=202)
    tr=(a<182)|(a>206)
    assert not set(c[tr].sum(2).flat)&set(c[test].sum(2).flat)
    alt=predict(c,y,[('mass_band',tr,test)])
    score('mass_holdout_184_200',alt,y,test)
    score('mass_holdout_center192',alt,y,a==194)
def score(label,pred,y,q):
    ref=abs(pred['shell'][q]-y[q])
    for k,f in pred.items():
        err=f[q]-y[q]
        d=abs(err)-ref
        scores.append(dict(sample=label,model=k,n=len(err),mae_MeV=abs(err).mean(),mean_error=err.mean(),
            change_keV=d.mean()*1000,improve=sum(d< -1e-9),worse=sum(d>1e-9)))
    print(label,len(ref),*[f"{r['mae_MeV']:.6f}" for r in scores[-len(models):]])
def temporal():
    old,new=[{(int(t['Z']),int(t['N'])):float(t['mass_excess_keV'])/1000 for t in g.read(g.LAB/f)}
             for f in ['test-91-boundary-transfer/ame2016.csv','data/ame2020_mass_excess.csv']]
    def square(z,n,i=2,j=2):
        return [(z,n),(z-i,n),(z,n-j),(z-i,n-j)]
    a=[square(*t) for t in sorted(old) if min(t)>=2 and sum(t)>=16 and all(u in old for u in square(*t))]
    b=[]
    for k in sorted(set(new)-set(old)):
        for d in [(2,2),(2,-2),(-2,2),(-2,-2)]:
            t=square(*k,*d)
            if all(u in old for u in t[1:]):
                b.append(t);break
    assert (len(a),len(b))==(1915,46)
    a,b=[[r for r in rows if max(map(sum,r))<=256] for rows in (a,b)]
    y=np.array([[-(old[u] if u in old else new[u]) for u in row] for row in a+b])@g.SIGNS
    c=np.array(a+b)
    tr=np.arange(len(c))<len(a)
    pred=predict(c,y,[('2016',tr,~tr)],True)
    score('later',pred,y,~tr)
    score('later_Age16',pred,y,(~tr)&(c[:,0].sum(1)>=16))
    g.write('later.csv',[dict(Z=t[0],N=t[1],measured_D=y[i],**{k:f[i] for k,f in pred.items()})
             for i,t in enumerate(c[:,0]) if not tr[i]])
if __name__=='__main__':
    scores=[]
    print('Sample size',*models)
    primary()
    temporal()
    g.write('coefficients.csv',coefs)
    g.write('scores.csv',scores)
