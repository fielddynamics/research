"""Generate energies without opening the reference table."""
import os
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key] = "1"
import argparse
import csv
import multiprocessing as mp
from radial import Grid, solve, configurations, fill, label, MODELS, EV, BOHR


def task(arg):
    z, model, points, box, scope = arg
    grid = Grid(z,points,box)
    result = []
    def compute(charge, cfg, guess=None):
        try:
            state = solve(grid,cfg,model,guess)
        except RuntimeError:
            try:
                state = solve(grid,cfg,model,limit=140,mix=.12)
            except RuntimeError as e:
                print(str(e), flush=True)
                result.append([z,model,charge,label(cfg),"nan","","","","failed",""])
                return None
        if not cfg:
            outer, energy, radius = "", "", ""
        else:
            (spin,n,l),(e,u) = state.outer()
            outer = f"{n}{'spdf'[l]}"
            energy = e*EV
            radius = grid.r@(u*u)*BOHR*100
        result.append([z,model,charge,label(cfg),state.total,outer,energy,radius,
                       state.iterations,state.residual])
        return state.v
    if scope == "box":
        initial = compute(0,fill(z))
        compute(-1,fill(z+1),initial)
    else:
        initial = None
        for cfg in configurations(z):
            nxt = compute(0,cfg,initial)
            if initial is None:
                initial = nxt
        if z<=18:
            compute(1,fill(z-1))
            compute(-1,fill(z+1),initial)
    return result


def run(scope, jobs):
    points, box, elements = {
        'main': (800,55., range(1,84)),
        'fine': (1400,55., range(1,84)),
        'box': (1100,90.,range(1,19))
    }[scope]
    args = [(z,model,points,box,scope) for z in elements for model in MODELS]
    with mp.Pool(jobs) as pool:
        rows = pool.map(task,args,chunksize=2)
    with open(scope+'.csv','w',newline='') as f:
        wr = csv.writer(f,lineterminator='\n')
        wr.writerow("Z model charge configuration total_Ha outer eigen_eV mean_r_pm steps residual_Ha".split())
        for block in rows:
            wr.writerows(block)
    print(scope, sum(map(len,rows)), 'SCF states')


if __name__=='__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('scope',choices=['main','fine','box'])
    ap.add_argument('--jobs',type=int,default=3)
    a = ap.parse_args()
    run(a.scope,a.jobs)
