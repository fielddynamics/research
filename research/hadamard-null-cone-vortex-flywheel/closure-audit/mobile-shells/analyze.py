"""Score the eigenpairs after the solves. The exact reference functions enter here only."""
from pathlib import Path
import csv
import sys
import numpy as np
from scipy.sparse.linalg import cg
from diamond import Ball
from solve import CASES

def table(name,rows):
    with Path(name).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

def compare(source,n,R):
    h=R/n
    data=dict(np.load(source/f"ball-{n}-{R}.npz"))
    r=np.linalg.norm(data["points"],axis=1)*h
    m=data["m"]
    rp=np.linalg.norm(data["pp"],axis=1)*h
    pm=data["pm"]
    g=data["green"]/h
    x=h*data["pp"][:,0]
    idx=data["idx"]
    s,t=data["s"].T
    p=data["p"]
    s*=np.sign(s[0])
    t*=np.sign(t[0])
    p*=np.sign(p@x)
    es,et=data["es"]
    ep=float(data["ep"])
    target=[np.exp(-r)*np.sqrt(m),(2-r)*np.exp(-r/2)*np.sqrt(m),x*np.exp(-rp/2)*np.sqrt(pm)]
    f=[(a@b)**2/(b@b) for a,b in zip((s,t,p),target)]
    means=[(s*s)@r,(t*t)@r,(p*p)@rp]
    moment=(p*p)@((x/rp)**2)
    # First sign change in the angular mean of the second scalar eigenvector.
    r2=(data["points"]**2).sum(axis=1)
    averaged=np.bincount(r2,t*np.sqrt(m))/np.maximum(1,np.bincount(r2,m))
    shells=np.flatnonzero(np.bincount(r2))
    a=averaged[shells]
    nodes=np.flatnonzero(a[1:]*a[:-1]<0)
    assert len(nodes)>0
    i=nodes[0]
    radii=h*np.sqrt(shells[i:i+2])
    node=radii[0]+(radii[1]-radii[0])*a[i]/(a[i]-a[i+1])
    # Recover the site amplitudes and compare against a signed transfer of source
    # from four equal neighbours to three. This tests a derivative at zero drive.
    b=Ball(n,True)
    assert np.array_equal(b.p,data["pp"]) and np.array_equal(b.m,pm)
    ground=s[idx]/np.sqrt(m[idx])
    dipole=abs(p@(x*ground*np.sqrt(pm)))
    density=p*ground
    adj,info=cg(b.M,density,rtol=1.e-10)
    assert info==0 and np.linalg.norm(b.M@adj-density)<1.e-9
    j=b.lookup(np.array([[1,1,1]]))[0]
    leg=abs(np.pi/h*adj[j]/np.sqrt(pm[j]))
    # The response vector from one neighbour points along its tetrahedral sign vector.
    # Dropping (1,1,1) leaves -(1,1,1)/3 as the mean vector of the other three.
    three=leg/np.sqrt(3)
    scalar=abs(t@(g*s))
    assert scalar>0 and three>0
    if n==240 and R==24:
        # Enclosed probability and a kernel-smoothed display of the radial densities.
        from scipy.ndimage import gaussian_filter1d
        dx=.01
        radial=np.arange(0,14+dx/2,dx)
        prof={}
        for label,rr,amp in [("1s",r,s),("2s",r,t),("2p",rp,p)]:
            hist=np.bincount(np.rint(rr/dx).astype(int),amp**2,minlength=len(radial))
            prof[label]=gaussian_filter1d(hist,.13/dx)[:len(radial)]/dx
            prof["enclosed_"+label]=1-np.cumsum(hist)[:len(radial)]
        table("profiles.csv",[dict(radius=z,**{k:v[i] for k,v in prof.items()}) for i,z in enumerate(radial)])
    print(n,R,"means",means,"overlap squared",f,"node",node,"angular",moment,"three/h",three/h,flush=True)
    return dict(n=n,R=R,h=h,sites=m.sum(),E1=es,E2s=et,E2p=ep,gap_s=et-es,gap_p=ep-es,
                split=ep-et,mean1=means[0],mean2s=means[1],mean2p=means[2],node=node,
                node_low=radii[0],node_high=radii[1],node_count=len(nodes),cos2=moment,
                fidelity1=f[0],fidelity2s=f[1],fidelity2p=f[2],dipole=dipole,
                scalar_to_2s=scalar,three_to_2p=three,three_over_h=three/h,
                max_residual=max(*data["sres"],data["pres"]))

if __name__=="__main__":
    rows=[compare(Path(sys.argv[1]),n,R) for n,R in CASES]
    fixed=[r for r in rows if r["R"]==24]
    for key,goal in [('gap_s',.375),('gap_p',.375),('split',0),('mean1',1.5),('mean2s',6),('mean2p',5)]:
        assert np.all(np.diff([abs(r[key]-goal) for r in fixed])<0)
    assert min(fixed[-1][k] for k in ('fidelity1','fidelity2s','fidelity2p'))>.99
    assert np.all(np.diff([r['three_to_2p'] for r in fixed])<0)
    table('measurements.csv',rows)
