"""Enumerate one valence hole in every candidate neutral for K through Bi."""
from sweep import MODELS, Grid, solve, configurations, label, csv, mp


def candidates(z):
    if 21<=z<=30 or 39<=z<=48 or 71<=z<=80:
        n = 4 if z<=30 else (5 if z<=48 else 6)
        active = [(n,0),(n-1,2)]
    elif 57<=z<=70:
        active = [(6,0),(4,3),(5,2)]
    else:
        n,l = max(next(configurations(z)),key=lambda nl:(nl[0],nl[1]))
        active = [(n,l)]
    result = {}
    for cfg in configurations(z):
        for nl in active:
            if nl not in cfg:
                continue
            trial = cfg.copy()
            trial[nl] -= 1
            out = {a:k for a,k in trial.items() if k}
            result[label(out)] = out
    return list(result.values())


def job(pair):
    z,model,points = pair
    grid = Grid(z,points,55.)
    rows, guess = [],None
    for cfg in candidates(z):
        try:
            state = solve(grid,cfg,model,guess)
        except RuntimeError:
            state = solve(grid,cfg,model,limit=210,mix=.14)
        rows.append((z,model,label(cfg),state.total,state.iterations,state.residual))
        if guess is None:
            guess = state.v
    return rows


def run(points,filename):
    with mp.Pool(3) as pool:
        runs = pool.map(job, [(z,m,points) for z in range(19,84) for m in MODELS],chunksize=2)
    with open(filename,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow("Z model configuration total_Ha steps residual_Ha".split())
        for rows in runs:
            w.writerows(rows)
    print(sum(map(len,runs)), "positive-ion calculations")


if __name__ == "__main__":
    import sys
    if "--fine" in sys.argv:
        run(1400, "ions_fine.csv")
    else:
        run(800, "ions.csv")
