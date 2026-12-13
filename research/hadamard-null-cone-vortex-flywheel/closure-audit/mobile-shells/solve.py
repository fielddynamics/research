"""Generate raw eigenpairs using only the two lattice operators and a unit source."""
import sys
from pathlib import Path
import numpy as np
from diamond import Ball,canonical

CASES=[(80,24),(120,24),(160,24),(200,24),(240,24),(160,16),(200,20)]
def compute(n,R,out):
    h=R/n
    a=Ball(n)
    g=a.green()
    es,s,sres=a.solve(h,g,2)
    b=Ball(n,True)
    idx=a.lookup(canonical(b.p,False)[0])
    ep,p,pres=b.solve(h,g[idx],1)
    print("grid",n,R,"sites",a.m.sum(),"energies",es,ep,"residual",max(*sres,*pres),flush=True)
    np.savez(out/f"ball-{n}-{R}.npz",n=n,R=R,points=a.p,m=a.m,green=g,es=es,s=s,sres=sres,
             pp=b.p,pm=b.m,idx=idx,ep=ep[0],p=p[:,0],pres=pres[0])

if __name__=="__main__":
    out=Path(sys.argv[1])
    out.mkdir(parents=True,exist_ok=True)
    for n,R in (CASES if len(sys.argv)==2 else [tuple(map(int,key.split(','))) for key in sys.argv[2:]]):
        compute(n,R,out)
