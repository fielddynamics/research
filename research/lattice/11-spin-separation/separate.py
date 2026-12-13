"""Cross the unpolarized energy and spin increment. Reoptimize all orbitals."""
import os
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key] = "1"
import argparse
from functools import lru_cache
import multiprocessing as mp
from pathlib import Path
import sys
import numpy as np

TEN = Path(__file__).resolve().parent.parent/"10-lindhard-kl"
sys.path.insert(0,str(TEN))
from atoms import radial, Grid, configurations, fill, candidates, label, solve, EV, PARENT
from compare import read, write, load
from lindhard import Table

# First letter is zero-polarization baseline, second is spin increment.
MODELS = ("FP","PF")


def pz(d):
    n = np.maximum(d.sum(axis=0),1e-32)
    full, v = radial.xc(d,"PZ81")
    ex, vx = radial.xc(d,"X")
    return (full-ex)/n, v-vx


def pq_zero(rs):
    e, der = radial.pz(rs,False)
    return e, e-der/3


@lru_cache(None)
def cross(model,path):
    table = Table(path)
    # Evaluate the Chebyshev series at spin zero by summing terms at b=1.
    from numpy.polynomial import chebyshev as ch
    c = table.end+table.coeff.sum(axis=1)
    dc = ch.chebder(c)
    scale = 2/(table.hi-table.lo)
    def fq_zero(rs):
        x = (np.log(rs)-table.lo)*scale-1.
        a = (1+rs)**(-.75)
        e = a*ch.chebval(x,c)
        et = a*scale*ch.chebval(x,dc)-.75*rs/(1+rs)*e
        return e,e-et/3
    if model not in MODELS:
        raise ValueError(model)
    def hybrid(d):
        n = np.maximum(d.sum(axis=0),1e-32)
        rs = np.cbrt(3/(4*np.pi*n))
        p0, pv = pq_zero(rs)
        f0, fv = fq_zero(rs)
        if model=="FP":
            e,v = pz(d)
            return (e-p0)+f0,(v-pv)+fv
        e,v = table(d)
        return (e-f0)+p0,(v-fv)+pv
    return hybrid


def task(pair):
    z,name,fine = pair
    grid = Grid(z,1400 if fine else 800,55.)
    fn = cross(name,TEN/("refined.npz" if fine else "gas.npz"))
    rows = []
    for charge, choices in enumerate((list(configurations(z)),[fill(z-1)] if z<=18 else candidates(z))):
        ans = None
        for cfg in choices:
            try:
                st = solve(grid,cfg,fn,ans)
            except RuntimeError:
                st = solve(grid,cfg,fn,limit=210,mix=.14)
            if ans is None:
                ans = st.v
            rows.append(dict(Z=z,model=name,charge=charge,configuration=label(cfg),total_Ha=st.total,
                             steps=st.iterations,residual_Ha=st.residual))
    return rows


if __name__=="__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--fine",action="store_true")
    ap.add_argument("--jobs",type=int,default=3)
    args = ap.parse_args()
    with mp.Pool(args.jobs) as pool:
        tasks = [(z,m,args.fine) for z in range(1,84) for m in MODELS]
        data = [r for group in pool.map(task,tasks,chunksize=1) for r in group]
    write("fine.csv" if args.fine else "states.csv",data)
    print(len(data),"reoptimized configurations")
