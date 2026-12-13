"""Independent finite-amplitude test of the one-level energy obstruction."""
from itertools import combinations
from pathlib import Path
import csv
import numpy as np
from scipy.optimize import root

S = np.array([[1,1,1], [1,-1,-1], [-1,1,-1], [-1,-1,1]],float)
T = S/2
edges = list(combinations(range(4),2))
labels = np.diag(np.arange(4))
for k,(i,j) in enumerate(edges):
    labels[i,j] = labels[j,i] = 4+k


def solve(t, direction):
    outer = t*T@direction
    def values(mid):
        x = np.r_[outer,mid][labels]@T
        r = np.linalg.norm(x,axis=1)
        # Subtract the leading term only after enforcing the nonlinear balance.
        E = np.sum(r*r/2-r+np.log1p(r))
        d = (r/(1+r))[:,None]*x@T.T
        residual = np.array([d[i,j]+d[j,i] for i,j in edges])
        return E,residual
    guess = np.array([(outer[i]+outer[j])/6 for i,j in edges])
    sol = root(lambda mid:values(mid)[1],guess,tol=1e-11)
    E,residual = values(sol.x)
    err = max(abs(residual))/t
    if err>1e-10:
        raise RuntimeError(sol.message)
    return E,err


def run():
    rows = []
    target = (np.sqrt(6)-2)/3
    for t in (1.,10.,100.,1000.,1e4,1e5,1e6):
        axis,a = solve(t,np.eye(3)[0])
        diagonal,b = solve(t,np.ones(3)/np.sqrt(3))
        rows.append([t,axis,diagonal,(diagonal-axis)/t,target,max(a,b)])
    if abs(rows[-1][3]-target)>1e-5:
        raise AssertionError("Large-amplitude directional gap differs from theorem")
    with Path(__file__).with_name("refinement.csv").open("w",newline="") as f:
        writer=csv.writer(f,lineterminator="\n")
        writer.writerow(["amplitude","axis","diagonal","gap_over_amplitude",
                         "limit","max_scaled_balance_residual"])
        writer.writerows(rows)
    print("PASS 14 nonlinear minimizations. Final scaled gap",rows[-1][3])


if __name__=="__main__":
    run()
