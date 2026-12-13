"""Mass diagnostics. Read only the earlier lab's fixed samples."""
import csv
from decimal import Decimal
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from clock import angles, projectors, Q

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
STENCIL = [(-1,1,1), (-1,0,-1), (0,1,-1), (1,-1,-1), (1,0,1), (0,-1,1)]


def read(path):
    with (LAB/path).open() as f:
        return list(csv.DictReader(f))


def nuclear():
    masses = read("data/ame2020_mass_excess.csv")
    sigma = {(int(r["Z"]),int(r["N"])): Decimal(r["sigma_keV"])
             for r in read("data/ame2020-sigma.csv")}
    m, s = {"empty": Decimal(0)}, {"empty": Decimal(0)}
    for r in masses:
        z, n = int(r["Z"]), int(r["N"])
        key = r["element"]+str(z+n)
        m[key], s[key] = -Decimal(r["mass_excess_keV"]), sigma[z,n]

    def fourth(path):
        return sum(a*m[k] for a,k in zip([1,-4,6,-4,1],path))

    def bound(path):
        return sum(a*s[k] for a,k in zip([1,4,6,4,1],path))

    path = ["empty","He4","Be8","C12","O16"]
    alpha = [float(m[k]-i*m["He4"]) for i,k in enumerate(path)]
    windows = read("test-83-unified-response/windows.csv")
    paths = [r["path"].split() for r in windows]
    residuals = [fourth(p) for p in paths]
    np.testing.assert_allclose([float(r["c4"])*1000 for r in windows],
                               list(map(float,residuals)), atol=1e-7, rtol=0)
    return dict(alpha_relative_keV=alpha, fourth_keV=float(fourth(path)),
                oxygen_sigma_upper_keV=float(bound(path)),
                paths=len(paths), outside_3sigma=sum(abs(d)>3*bound(p)
                for d,p in zip(residuals,paths)))


def compare():
    # Same pair-prefix rule as Test 82. For angular quadrature treat a
    # filled address as one unit of integrated inventory, density 1/w.
    rows = [r for r in read("test-13-mixed-asymmetry/asymmetry.csv")
            if int(r["transfer"])]
    sites = [(int(r["Z"])//2,int(r["N"])//2) for r in rows]
    y = np.array([float(r["observed"])-float(r["previous"]) for r in rows])
    prior = np.array([float(r["constant"])-float(r["previous"]) for r in rows])
    columns = {}
    for label,w in [("uniform",np.ones(64)/64),("angle",angles())]:
        p0,p1,p2,_ = projectors(w)
        prefix = np.vstack([np.zeros(64), np.cumsum((Q-p0)/np.sqrt(w),axis=1).T])
        for sign in [1,-1]:
            def power(p,q):
                u = prefix[p%64]+sign*prefix[q%64]
                return u@(p2-p1)@u/(u@u) if u@u > 1e-14 else 0.
            columns[label+("+" if sign>0 else "-")] = np.array([
                sum(a*power(p+i,q+j) for i,j,a in STENCIL) for p,q in sites])
    out = {}
    for label,mask in [("transfer",np.ones(len(y),bool)),
                       ("matched",np.array([bool(int(r["matched"])) for r in rows]))]:
        b = y[mask]
        floors = {}
        for key,col in columns.items():
            v = col[mask]
            use = abs(v)>1e-10
            knots = np.r_[0., b[use]/v[use]]
            floors[key] = float(np.abs(knots[:,None]*v-b).mean(axis=1).min())
        # More permissive control. Compute primal and dual L1 bounds.
        A = np.array(list(columns.values())).T[mask]
        dual = linprog(-b, A_eq=A.T, b_eq=np.zeros(A.shape[1]),
                       bounds=(-1,1), method="highs")
        primal = linprog(np.r_[np.zeros(4),np.ones(len(b))],
                         A_ub=np.block([[A,-np.eye(len(b))],[-A,-np.eye(len(b))]]),
                         b_ub=np.r_[b,-b],bounds=(None,None),method="highs")
        if not dual.success or not primal.success:
            raise RuntimeError("L1 optimization failed")
        np.testing.assert_allclose(primal.fun,-dual.fun,rtol=0,atol=1e-6)
        out[label] = dict(n=len(b), baseline=float(np.abs(b).mean()),
                          sharing=float(np.abs(b-prior[mask]).mean()),
                          single_floors=floors, joint_floor=float(primal.fun/len(b)))
    return out


if __name__ == "__main__":
    print(nuclear())
    print(compare())
