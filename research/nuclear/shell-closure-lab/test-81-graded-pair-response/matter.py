"""Exact response spaces, plus exploratory scoring on the existing Test 13 sample."""
from pathlib import Path
import csv
import json
import numpy as np
from core import R, orbit_rows
from null_bridge import transported

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
C_XI = 17*0.51099895069/4
STENCIL = [(-1,1,1),(-1,0,-1),(0,1,-1),(1,-1,-1),(1,0,1),(0,-1,1)]


def read(path):
    with (LAB/path).open() as fp:
        return list(csv.DictReader(fp))


def inputs():
    rows = read('test-13-mixed-asymmetry/asymmetry.csv') + read('test-13-mixed-asymmetry/completion.csv')
    sites = np.array([(int(r['Z'])//2, int(r['N'])//2, int(r.get('width',2))//2)
                      for r in rows])
    mass = {(int(r['Z']),int(r['N'])):float(r['mass_excess_keV'])/1000
            for r in read('data/ame2020_mass_excess.csv')}
    # The stencil removes the free hydrogen and neutron reference masses.
    obs = [-sum(s*mass[2*(p+d*i),2*(q+d*j)] for i,j,s in STENCIL) for p,q,d in sites]
    np.testing.assert_allclose(obs,[float(r['observed']) for r in rows],atol=1e-9,rtol=0)
    return sites, rows, np.array(obs)


def endpoints(p,q,d):
    # For a wider stencil, sum its two d x d rectangles with opposite signs.
    for i in range(d):
        for j in range(d):
            yield p+i,q-d+j,1
            yield p-d+i,q+j,-1


def designs(sites):
    W,depth,_ = orbit_rows()
    U = W.sum(2)
    # The second component is twice the real part of a winding cross product.
    X = np.zeros((len(sites),2,21,21),dtype=np.int64)
    Y = np.zeros_like(X)
    for row,(p,q,d) in enumerate(sites):
        for i,j,sign in endpoints(p,q,d):
            a,b = i%64,j%64
            outer = sign*np.outer(U[a],U[b])
            rel = 3*sign*(W[a]@W[b].T)-outer
            X[row,0]+=outer
            X[row,1]+=(i+j)*outer
            Y[row,0]+=rel
            Y[row,1]+=(i+j)*rel
    return X,Y,depth


def modular_rank(mat, prime=1009):
    """Each nonzero minor mod prime is nonzero over Q."""
    pivots = {}
    for row in mat.reshape(len(mat),-1):
        x = row%prime
        while x.any():
            k = int(np.argmax(x!=0))
            if k not in pivots:
                pivots[k] = x * pow(int(x[k]),-1,prime) % prime
                break
            x = (x - x[k]*pivots[k])%prime
    return len(pivots)


def incidence_bound(sites,joint):
    """Rank upper bound by identifying the endpoints of each contrast."""
    rot=R.argmax(axis=0)
    def orbit(i):
        a=i%64
        return (a,rot[a],rot[rot[a]])
    def node(i,j):
        x,y=orbit(i),orbit(j)
        return min(zip(x,y)) if joint else (min(x),min(y))
    parent={}
    def root(x):
        parent.setdefault(x,x)
        while parent[x]!=x:
            x=parent[x]
        return x
    for p,q,d in sites:
        assert d==1
        x,y=root(node(p,q-1)),root(node(p-1,q))
        parent[x]=y
    return len(parent)-len({root(x) for x in parent})


def exact_ranks(sites,X,Y):
    out={}
    for joint,M in [(False,X),(True,np.concatenate((X,Y),axis=2))]:
        lower=modular_rank(M[:400,0])
        upper=incidence_bound(sites[:400],joint)
        assert lower==upper
        out['joint' if joint else 'separate']=lower
    Z=np.concatenate((X,Y),axis=2)
    out['joint_load']=modular_rank(Z[:400])
    out['joint_load_extended']=modular_rank(Z)
    return out


def blocked(F, p, target, eligible):
    """Outer blocks of ten proton numbers. Purge all shared proton rows."""
    pred=np.zeros(len(target))
    for b in np.unique(p[eligible]//5):
        test=eligible & (p//5==b)
        train=eligible & ((p<p[test].min()-2)|(p>p[test].max()+2))
        assert np.min(abs(p[test,None]-p[train]))>2
        # Diagnostic OLS without intercept. No model choice on validation folds.
        beta=np.linalg.lstsq(F[train],target[train],rcond=1e-11)[0]
        pred[test]=F[test]@beta
    return pred


def score(sites,rows,obs,X,Y,depth):
    def get(k):
        return np.array([float(r[k]) for r in rows[:400]])
    target=obs[:400]-get('previous')
    eligible=get('transfer')==1
    matched=eligible & (get('matched')==1)
    assert (eligible.sum(),matched.sum())==(357,303)
    np.testing.assert_allclose(target,get('residual'),atol=2e-10)
    pred={'baseline':np.zeros(400),'prior_constant':get('constant')-get('previous')}
    x=X[:400,0].diagonal(axis1=1,axis2=2)
    y=Y[:400,0].diagonal(axis1=1,axis2=2)
    for s in (1,0,-1):
        pred['grade_'+str(s)] = C_XI*x@np.where(depth==2,s,1)/192
    p,q=sites[:400,:2].T
    for h in (1,2,3):
        for s in (1,0,-1):
            M=transported(s,1,h)
            pred[f'null_{h}_{s}']=C_XI*(M[p%64,(q-1)%64]-M[(p-1)%64,q%64])
    # Three depth sums for the invariant part, three for the real winding part.
    depth_map=np.eye(3,dtype=int)[depth-1]
    small=np.column_stack([x@depth_map,y@depth_map])
    load=(p+q-1)[:,None]
    for label,design in [('depth3',small[:,:3]),('joint6',small),
                         ('joint_load12',np.column_stack([small,load*small]))]:
        pred['blocked_'+label]=blocked(design,p,target,eligible)
    scores={}
    for label,fit in pred.items():
        scores[label]={'mae_357':float(np.mean(abs((fit-target)[eligible]))),
                       'mae_303':float(np.mean(abs((fit-target)[matched]))),
                       'nonzero_357':int((abs(fit[eligible])>1e-10).sum())}
    with (HERE/'responses.csv').open('w',newline='') as fp:
        writer=csv.writer(fp,lineterminator='\n')
        writer.writerow(['Z','N','transfer','residual_MeV',*pred])
        for i in range(400):
            values=['' if label.startswith('blocked') and not eligible[i]
                    else round(float(fit[i]),10) for label,fit in pred.items()]
            writer.writerow([2*p[i],2*q[i],int(eligible[i]),round(float(target[i]),10),*values])
    return scores


if __name__=='__main__':
    sites,rows,obs=inputs()
    X,Y,depth=designs(sites)
    results={'ranks':exact_ranks(sites,X,Y),'scores':score(sites,rows,obs,X,Y,depth)}
    text=json.dumps(results,indent=2)+'\n'
    (HERE/'results.json').write_text(text)
    print(text)
