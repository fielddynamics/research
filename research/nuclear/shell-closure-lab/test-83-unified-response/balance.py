"""Four equal-status slots, terminal determinant and mixed mass differences."""
import csv
from itertools import combinations
from math import comb
import numpy as np
from response import HERE, WORDS, weights, action
from matter import read


def subset_means(U):
    """Average result of retaining each principal subset, including empty."""
    return np.array([np.mean([np.linalg.det(U[np.ix_(s,s)])
                              for s in combinations(range(4),m)])
                     for m in range(5)])


def thirds(values):
    return np.diff(values,n=3)


def leakage(U):
    B=np.eye(4)-U
    inv=np.linalg.inv(B)
    return np.linalg.det(B)*np.trace(inv.T@(np.eye(4)-U.T@U)@inv)/4


def table():
    mass, sig = {}, {}
    errors={(int(row['Z']),int(row['N'])):float(row['sigma_keV'])/1000
            for row in read('data/ame2020-sigma.csv')}
    for row in read('data/ame2020_mass_excess.csv'):
        z,n=int(row['Z']),int(row['N'])
        key=row['element']+str(z+n)
        mass[key]=-float(row['mass_excess_keV'])/1000
        sig[key]=errors[z,n]
    mass['empty']=sig['empty']=0.
    return mass,sig


def check_path(keys, mass, sigma):
    vals=np.array([mass[k] for k in keys])
    err=np.array([sigma[k] for k in keys])
    a,b=thirds(vals)
    # Bound on each linear form's standard deviation for arbitrary covariance.
    s0,s1=abs(np.diff(np.eye(5),n=3,axis=0))@err
    gap=abs(b)-abs(a)
    return dict(path=' '.join(keys), P0=a, P1=b, c4=b-a,
                even_sum=a+b, excess=gap, outside=int(gap>1e-10),
                conservative_3sigma=int(gap>3*(s0+s1)+1e-10))


def compare():
    mass,sig=table()
    oxygen=check_path(['empty','He4','Be8','C12','O16'],mass,sig)
    oxygen['ratio']=oxygen['P1']/oxygen['P0']
    oxygen['sigma_bound_sum']=sum(i*sig[k] for k,i in
                                  zip(['He4','C12','O16'],[2,2,1]))
    rows=[]
    for row in read('test-63-walsh-binding/windows.csv'):
        item=check_path(row['path'].split(),mass,sig)
        np.testing.assert_allclose([item[k] for k in ('P0','P1')],
                                   [float(row[k]) for k in ('P0','P1')],atol=1e-8,rtol=0)
        rows.append(item)
    with (HERE/'windows.csv').open('w',newline='') as fp:
        out=csv.DictWriter(fp,fieldnames=list(rows[0]),lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
    return dict(oxygen=oxygen,windows=len(rows),
                outside=sum(r['outside'] for r in rows),
                conservative_3sigma=sum(r['conservative_3sigma'] for r in rows))


def cluster_packing():
    """One alpha per primary tile with constant density on its four children."""
    w=weights()
    costs=[]
    for m in range(5):
        best=np.inf
        arrangements=[]
        for subset in combinations(range(16),m):
            x=np.zeros(64)
            for t in subset:
                sl=slice(4*t,4*t+4)
                x[sl]=1/w[sl].sum()
            e=action(x,w)
            if e<best-1e-10:
                best=e
                arrangements=[]
            if abs(e-best)<1e-10:
                arrangements.append(subset)
        assert len(arrangements)==comb(4,m)
        assert all(j%5==0 for subset in arrangements for j in subset)
        costs.append(float(best))
    return costs
