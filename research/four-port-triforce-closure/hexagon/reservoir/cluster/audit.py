"""Cross-check the generated tables and the analytic response criterion."""
import csv
import numpy as np
import sympy as s


def read(name):
    with open(name+".csv") as f:
        return list(csv.DictReader(f))


x,r=s.symbols("x r",positive=True)
assert s.cancel(1/(1+x*r)-1/(1+x)+x*(r-1)/(1+x)**2
                -x**2*(r-1)**2/((1+x)**2*(1+x*r)))==0
assert sum(int(row["count"]) for row in read("jump"))==24**3
with np.load("covariances.npz") as archive:
    assert len(archive.files)==len(read("networks"))==54
    for row in read("networks"):
        g=round(100*float(row["mixing"]))
        k=int(row["cells"])
        key=f"{row['step']}_{k}_{g}_{row['drive']}"
        a=archive[key]
        assert a.shape==(21*k,21*k)
        assert np.isclose(a.trace()**2/(2*np.sum(a*a)),float(row["N_PR"]))
assert len(read("spread"))==176 and len(read("trajectories"))==64
for row in read("stationarity"):
    name=row["case"]
    a=np.array([float(t["weight"]) for t in read("weights") if t["case"]==name])
    eta=float(row["eta"])
    assert len(a)==42 and abs(a.sum()-2)<1e-10
    assert abs(eta-a@a/2)<1e-10
    q=a/eta
    coef=a@(q*q)/2
    assert coef>1
    for t in read("response"):
        if t["case"]!=name:
            continue
        load=float(t["x"])
        gap=load/(1+load)-float(t["b"])
        predicted=(load/(1+load))**2*(a@((q-1)**2/(1+load*q)))/2
        assert abs(gap-predicted)<1e-10
    print(name,"deep current coefficient",round(coef,9))
print("All table and response checks passed.")
