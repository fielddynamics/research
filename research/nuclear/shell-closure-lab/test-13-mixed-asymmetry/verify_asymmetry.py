"""Test 13. Six measured masses cancel separate-species and bulk contributions."""
from pathlib import Path
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'test-11-three-faces'))
import verify_faces as f

import csv
import hashlib

STENCIL={(-2,2):1,(-2,0):-1,(0,2):-1,(2,-2):-1,(2,0):1,(0,-2):1}


def design(keys):
    bases=[k for k in keys if k[0]%2==k[1]%2==0]
    lookup={k:i for i,k in enumerate(keys)}
    centers=sorted({(z+2,n-2) for z,n in bases if
        all((z+2+i,n-2+j) in lookup for i,j in STENCIL)})
    ix=np.array([[lookup[z+i,n+j] for i,j in STENCIL] for z,n in centers])
    w=np.array(list(STENCIL.values()))
    axes=np.array([(z,n,z+n) for z,n in bases]).T
    columns=np.column_stack([np.eye(len(np.unique(a)))[np.unique(a,return_inverse=True)[1]] for a in axes])
    D=np.zeros((len(ix),len(keys)),int)
    D[np.arange(len(ix))[:,None],ix]=w
    D=D[:,[lookup[k] for k in bases]]
    assert not np.any(D@columns)
    rank=np.linalg.matrix_rank(D)
    nuisance=np.linalg.matrix_rank(columns)
    assert rank==len(centers)
    return centers,ix,w,dict(rows=len(bases),stencils=len(ix),rank=rank,
         nuisance=nuisance,extra_null=len(bases)-rank-nuisance,
         absent_centers=sum(c not in lookup for c in centers))


def uncertainties(keys):
    file=HERE.parent/'data/ame2020-sigma.csv'
    raw=file.read_bytes().replace(b'\r\n',b'\n')
    assert hashlib.sha256(raw).hexdigest()=='a06898b868e8068d521d9f39861991cb3e38405a4a147ace823e37eeca68a5f6'
    with file.open() as fp:
        sig={(int(r['Z']),int(r['N'])):float(r['sigma_keV'])/1000 for r in csv.DictReader(fp)}
    return np.array([sig[k] for k in keys])


def read(folder,keys,labels):
    with (HERE.parent/folder/'masses.csv').open() as fp:
        rows=list(csv.DictReader(fp))
    assert [(int(r['Z']),int(r['N'])) for r in rows]==keys
    return {m:np.array([float(r[m]) for r in rows]) for m in labels}


def independent(rows):
    """Indices of pivots over F_1009 certify lower bounds over Q."""
    basis={}
    for i,row in enumerate(rows):
        x=row.copy()%1009
        while x.any():
            j=int(np.argmax(x!=0))
            if j not in basis:
                basis[j]=(x*pow(int(x[j]),-1,1009))%1009
                yield i
                break
            x=(x-x[j]*basis[j])%1009


def complete(keys,obs,sig):
    even=sorted(k for k in keys if not (k[0]%2 or k[1]%2))
    lookup={k:i for i,k in enumerate(even)}
    idx=[keys.index(k) for k in even]
    rows=[]
    sites=[]
    # Anchor the first occupied vertex, so the center itself need not be measured.
    for step in range(1,1+max(z for z,n in even)//4):
        for z,n in even:
            c=(z+2*step,n-2*step)
            sites6=[(c[0]+step*i,c[1]+step*j) for i,j in STENCIL]
            if all(k in lookup for k in sites6):
                r=np.zeros(len(even),dtype=int)
                r[[lookup[k] for k in sites6]]=list(STENCIL.values())
                rows.append(r)
                sites.append((2*step,*c))
    axes=np.array([(z,n,z+n) for z,n in even]).T
    A=np.column_stack([np.eye(len(np.unique(a)),dtype=int)[np.unique(a,return_inverse=True)[1]] for a in axes])
    D=np.array(rows)
    assert not (D@A).any()
    pivots=list(independent(D))
    nuisance=len(list(independent(A)))
    assert pivots[:400]==list(range(400)) and len(pivots)+nuisance==len(even)
    assert sites[399][0]==2 and sites[400][0]>2
    extra=[]
    for i in pivots[400:]:
        width,z,n=sites[i]
        x=D[i]*sig[idx]
        extra.append(dict(width=width,Z=z,N=n,observed=D[i]@obs[idx],
                          sigma_ind=np.linalg.norm(x),sigma_max=sum(abs(x))))
    f.write(HERE/'completion.csv',extra)
    return dict(all_widths=len(D),rank=len(pivots),nuisance_rank=nuisance)


def run():
    for m,n in [(3,3),(4,8),(12,10)]:
        *_,r=design([(2*i,2*j) for i in range(m) for j in range(n)])
        assert r['extra_null']==0 and r['rank']==(m-2)*(n-2)
    keys,z,n,_,obs,pred=f.masses({})
    pred.update(read('test-11-three-faces',keys,['gate_3','gate_average','tile','same']))
    pred.update(read('test-12-dynamic-throat',keys,['full_3','isolated_3']))
    centers,ix,w,ranks=design(keys)
    sig=uncertainties(keys)
    common=(z+n>=4)&(z+n<=208)&np.isfinite(pred['FRDM2012']+pred['HFB14'])
    match=common[ix].all(axis=1)
    tin=np.isin(z,[48,50,52]) & np.isin(n,[80,82,84])
    transfer=(~tin[ix] & (z[ix]!=n[ix])).all(axis=1)
    masks=dict(all=np.ones(len(ix),bool),matched=match,transfer=transfer,transfer_matched=transfer&match)
    target=obs[ix]@w
    results={tag:x[ix]@w for tag,x in pred.items()}
    np.testing.assert_allclose(results['zero'],results['previous'],atol=1e-9)
    errors={k:dict(count=int(sel.sum()),MAE={tag:abs(y[sel]-target[sel]).mean()
         for tag,y in results.items() if np.isfinite(y[sel]).all()}) for k,sel in masks.items()}
    baseline=results['previous']
    rows=[dict(Z=Z,N=N,transfer=int(transfer[i]),matched=int(match[i]),observed=target[i],
           residual=target[i]-baseline[i],sigma_ind=np.linalg.norm(sig[ix[i]]),
           sigma_max=sum(sig[ix[i]]),**{tag:v[i] for tag,v in results.items()})
           for i,(Z,N) in enumerate(centers)]
    f.write(HERE/'asymmetry.csv',rows)
    checks=[]
    for Z,N in [(50,82),(82,126)]:
        for i,j in [(-2,-2),(-2,2),(2,-2),(2,2)]:
            pos=[keys.index(k) for k in [(Z+i,N+j),(Z+i,N),(Z,N+j),(Z,N)]]
            val=(obs-pred['previous'])[pos]@[1,-1,-1,1]
            checks.append(dict(Z=Z,N=N,dZ=i,dN=j,residual=val,sigma_ind=np.linalg.norm(sig[pos]),
                               sigma_max=sig[pos].sum()))
        np.testing.assert_allclose(checks[-3]['residual']-checks[-2]['residual'],
                                   rows[centers.index((Z,N))]['residual'],atol=1e-10)
    f.write(HERE/'corner-errors.csv',checks)
    e=errors['transfer']['MAE']
    threshold=min(e['smooth'],e['constant'])
    f.record(HERE,dict(completion=complete(keys,obs,sig),ranks=ranks,scores=errors,beats_controls={k:x<threshold for k,x in e.items()}))
    print(ranks,f.clean(errors['transfer']),f.clean(errors['transfer_matched']))


if __name__=='__main__':
    run()
