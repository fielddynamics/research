"""Sensitivity and the boundary-value extension of the primary h=2 comparison."""
import numpy as np
from gate import (AA, SIGNS, setup, source, inputs, write, folds, lad,
                  evaluate, projector)


def sensitivity(cells,h2,x,y):
    # Test 84 normalized even or opposite inventory. Fractional count is
    # evaluated by averaging the observable at neighboring pair counts.
    z,n=cells.transpose(2,0,1)
    mid=projector()
    C=np.eye(4)[:,[0,2,3,1]]
    R=np.kron(C,np.kron(C,C))
    Pi=(np.eye(64)+R+R.T)/3-np.ones((64,64))/64
    def gram(K):
        return np.pad(K.cumsum(0).cumsum(1),((1,0),(1,0)))
    def power(K,p,q,s):
        return K[p,p]+K[q,q]+2*s*K[p,q]
    probe={}
    for s,name in [(1,'aligned'),(-1,'opposed')]:
        P=np.zeros_like(z,float)
        for i in (0,1):
            for j in (0,1):
                p,q=((z+i)//2)%64,((n+j)//2)%64
                top=power(gram(mid),p,q,s)
                bot=power(gram(Pi),p,q,s)
                P+=np.divide(top,bot,out=np.zeros_like(top),where=bot>1e-10)/4
        assert P.min()>-1e-8 and P.max()<1+1e-8
        probe[name]=P@SIGNS
    pred={}
    log=[]
    for lo,tr,te in folds(cells,h2):
        X=np.column_stack([x['sym']/AA,x['wig']])
        coeff=lad(X[tr],y[tr])
        ref=X@coeff
        log.append(dict(Z_lo=lo,aa=coeff[0],W=coeff[1]))
        for model,terms in [('refitted',[]),('share',[x['share']]),
                            ('share_mid',[x['share'],x['mid']]),
                            ('share_aligned',[x['share'],probe['aligned']]),
                            ('share_opposed',[x['share'],probe['opposed']])]:
            out=pred.setdefault(model,np.full(len(y),np.nan))
            out[te]=ref[te]
            if terms:
                Xg=np.column_stack(terms)
                out[te]+=Xg[te]@lad(Xg[tr],(y-ref)[tr])
    write('sensitivity_fits.csv',log)
    write('sensitivity_predictions.csv',[dict(Z=int(z[i,0]),N=int(n[i,0]),D_obs=y[i],
          **{k:v[i] for k,v in pred.items()}) for i in np.flatnonzero(h2)])
    metrics=[]
    for model,f in pred.items():
        for group,mask in [('primary',h2),('equal',h2&(z[:,0]==n[:,0]))]:
            err=abs(f[mask]-y[mask])
            metrics.append(dict(sample=group,model=model,n=len(err),MAE=err.mean(),
                                median=np.median(err),RMSE=np.mean(err**2)**.5))
    write('sensitivity.csv',metrics)


def integrate():
    cells,names,h2,h1,values,x,y,pred,fits=setup()
    sensitivity(cells,h2,x,y)
    b,_,_=source()
    z=cells[:,0,0]
    records=[]
    summary=[]
    for side in (1,2,3,4):
        groups={k:[] for k in ['basic_null','basic_shell','basic_both']}
        for band in np.unique(z//10):
            lo=10*int(band)
            # For all squares tested in this fold exclude every proton count
            # in [lo - max(4,2*side), lo+9] from all training stencils.
            train=h2 & ~np.any((cells[:,:,0]>=lo-max(4,2*side))&
                               (cells[:,:,0]<=lo+9),axis=1)
            W=lad(x['wig'][train,None],(y-x['sym'])[train])[0]
            ref=x['sym']+W*x['wig']
            beta={}
            for k,cols in [('basic_shell',['share']),('basic_both',['share','mid'])]:
                beta[k]=lad(np.column_stack([x[c][train] for c in cols]),(y-ref)[train])
            for idx in np.flatnonzero(h2 & (z//10==band)):
                i,j=cells[idx,0]
                addr={(i-2*p,j-2*q) for p in range(side+1) for q in range(side+1)}
                if not addr.issubset(b):
                    continue
                assert set(cells[train,:,0].flat).isdisjoint(k[0] for k in addr)
                grid=np.array([[(u,v),(u-2,v),(u,v-2),(u-2,v-2)]
                         for u in range(i,i-2*side,-2) for v in range(j,j-2*side,-2)])
                fx=inputs(grid)
                whole=fx['sym'].sum()+W*fx['wig'].sum()
                share,middle=fx['share'].sum(),fx['mid'].sum()
                # Only these three boundary masses enter the prediction.
                r=2*side
                bound=b[i-r,j]+b[i,j-r]-b[i-r,j-r]
                f={'basic_null':bound+whole,
                   'basic_shell':bound+whole+beta['basic_shell'][0]*share,
                   'basic_both':bound+whole+beta['basic_both']@[share,middle]}
                # Interior masses enter only in this verification of the sum.
                obs=np.array([[b[tuple(t)] for t in cell] for cell in grid])@SIGNS
                assert abs(bound+obs.sum()-b[i,j])<1e-8
                for k in f:
                    groups[k].append(f[k]-b[i,j])
                    if side==1:
                        assert abs(f[k]-bound-pred[k][idx])<1e-7
                records.append(dict(endpoint=names[i,j],side=side,Z=i,N=j,
                                    observed=b[i,j],**f))
        for method,errors in groups.items():
            err=np.array(errors)
            summary.append(dict(side=side,n=len(err),model=method,MAE=abs(err).mean(),
                                bias=err.mean(),per_cell_bias=err.mean()/side**2,
                                RMSE=np.mean(err**2)**.5))
    write('integrated.csv',records)
    write('integration_scores.csv',summary)
    common={r['endpoint'] for r in records if r['side']==4}
    out=[]
    for m in range(1,5):
        for name in groups:
            e=np.array([r[name]-r['observed'] for r in records
                        if r['side']==m and r['endpoint'] in common])
            assert len(e)==len(common)
            out.append(dict(side=m,model=name,n=len(e),MAE=abs(e).mean(),
                            bias=e.mean(),RMSE=np.mean(e**2)**.5))
    write('matched_blocks.csv',out)


if __name__=='__main__':
    integrate()
