"""Run Lattice 09 with new local correlation callbacks. No NIST inputs."""
import os
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key] = "1"
import csv
import argparse
import multiprocessing as mp
from functools import lru_cache
from pathlib import Path
import sys
import numpy as np
from lindhard import Table
PARENT = Path(__file__).resolve().parent.parent/"09-orbitals-radial-scf"
sys.path.insert(0, str(PARENT))
import radial
from radial import Grid, solve, configurations, fill, label, EV
from ions import candidates

MODELS = ("FKL", "RPA", "pole_h1")


@lru_cache(None)
def correlation(name, path="gas.npz"):
    if name == "pole_h1":
        # Control: keep the one-pole density dependence but set h=1 at all spins.
        def isotropic(d):
            n = np.maximum(d.sum(axis=0),1e-32)
            f = .5*(3*np.pi**2*n)**(2/3)
            p = 4*np.pi*n
            om = np.sqrt(f*f+p)
            a = p/(om*(om+f))
            e = -.25*om*a*a
            v = e+f*a*a*(3-a)/6-p*a*(2-a)/(8*om)
            return e, np.stack((v, v))
        return isotropic
    return Table(path, name)


def run_one(task):
    z, name, points, path = task
    fun = correlation(name, path)
    grid = Grid(z, points, 55.)
    rows = []
    trials = (list(configurations(z)), [fill(z-1)] if z<=18 else candidates(z))
    for charge, choices in enumerate(trials):
        start = None
        for cfg in choices:
            try:
                state = solve(grid, cfg, fun, start)
            except RuntimeError:
                state = solve(grid, cfg, fun, limit=230, mix=.14)
            if start is None:
                start = state.v
            rows.append([z, name, charge, label(cfg), state.total,
                         state.iterations, state.residual])
    return rows


def run(names, points, path, jobs, atoms, output):
    tasks = [(z, name, points, path) for z in atoms for name in names]
    with mp.Pool(jobs) as pool, open(output,"w",newline="") as fp:
        wr = csv.writer(fp,lineterminator="\n")
        wr.writerow("Z model charge configuration total_Ha steps residual_Ha".split())
        for i, rows in enumerate(pool.imap(run_one, tasks), 1):
            wr.writerows(rows)
            fp.flush()
            if i%40==0 or i==len(tasks):
                print(i,"of",len(tasks),"atom/model pairs",flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--points",type=int,default=800)
    p.add_argument("--table",default="gas.npz")
    p.add_argument("--jobs",type=int,default=3)
    p.add_argument("--models",nargs="+",default=MODELS,choices=MODELS)
    p.add_argument("--atoms",type=int,nargs="+",default=range(1,84))
    p.add_argument("--output",default="states.csv")
    args = p.parse_args()
    run(args.models,args.points,args.table,args.jobs,args.atoms,args.output)
