"""Apply the Lattice 09 closed-shell response test to the new models."""
from atoms import Grid, solve, fill, MODELS, correlation, radial
from response import response, shell_strengths
from compare import read,write
from atoms import PARENT
import numpy as np

if __name__=="__main__":
    a = shell_strengths()
    refs = {int(t["Z"]):t for t in read(PARENT/"polarizabilities.csv")}
    rows = []
    for name in MODELS:
        for z,r in refs.items():
            predicted = []
            for n,table in [(800,"gas.npz"),(1400,"refined.npz")]:
                fn = correlation(name,table)
                g = Grid(z,n)
                st = solve(g,fill(z),fn)
                predicted.append(response(g,st,fn,a)[1]*radial.BOHR**3)
            ref = float(r["ref_A3"])
            rows.append(dict(Z=z,atom=r["atom"],model=name,NIST_A3=ref,
                             alpha_A3=predicted[1],change_A3=predicted[1]-predicted[0],
                             APE_percent=abs(predicted[1]/ref-1)*100))
        print(name,"MAPE (%)",np.mean([t["APE_percent"] for t in rows if t["model"]==name]))
    write("dipole.csv",rows)
