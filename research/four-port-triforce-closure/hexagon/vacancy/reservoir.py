"""Uniform fixed-energy sphere sampling vs independent quadrature. No target-specific draws."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from pathlib import Path
import csv
if not __debug__:
    raise RuntimeError("Enable assertions")
rng=np.random.default_rng(51273)
here=Path(__file__).resolve().parent

def exact(n,t):
    # Integrate after s=u/N. For large N resolve the mass by integrating in u.
    def moment(j):
        fn=lambda u: u**j*np.exp(-t*u)*(n-1)/n*(1-u/n)**(n-2)
        return quad(fn,0,n,epsabs=2e-13,epsrel=2e-13)[0]
    z,m1,m2=map(moment,[0,1,2])
    return z,m1/z,m2/z-(m1/z)**2

def sample(n,count):
    # Generate independent uniform directions in R^(2N) and normalize to
    # squared radius 2N. Use rotational invariance to pick the first two axes.
    batches=[]
    while count:
        k=min(4096,count)
        v=rng.standard_normal((k,2*n))
        batches.append(n*np.sum(v[:,:2]**2,axis=1)/np.sum(v**2,axis=1))
        count-=k
    return np.concatenate(batches)

count=120000
max_z=0
with (here/'reservoir.csv').open('w',newline='') as file:
    out=csv.writer(file,lineterminator='\n')
    out.writerow('pairs load variance0 depletion_exact depletion_MC MC_SE vacancy_variance half_load cost_at_half'.split())
    for n in [2,3,4,8,24,64,128]:
        u=sample(n,count)
        z0,mean,var=exact(n,0)
        assert np.allclose([z0,mean,var],[1,1,(n-1)/(n+1)],atol=2e-12,rtol=0)
        half=brentq(lambda t:exact(n,t)[1]-.5,0,5)
        cost=-half*.5-np.log(exact(n,half)[0])
        for t in [0,.25,1,2,5]:
            Z,v,V=exact(n,t)
            w=np.exp(-t*u)
            est=(u*w).mean()/w.mean()
            se=np.std(w*(u-est),ddof=1)/w.mean()/np.sqrt(count)
            max_z=max(max_z,abs(est-v)/se)
            out.writerow([n,t,var,1-v,1-est,se,V,half,cost])
            if t==1:
                print(f"N={n:3d}  b(1)={1-v:.8f}  MC={1-est:.8f}  half-load={half:.8f}  cost(.5)={cost:.8f}")
# Independent fixed-seed numerical regression, not the mathematical proof.
assert max_z<6
print(f"{count} draws per N, max absolute standardized discrepancy {max_z:.3f}")
print("All sampling checks passed")
