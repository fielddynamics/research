"""All-element scores, signed Ru gap and a paired comparison."""
from collections import defaultdict
from atoms import PARENT, EV, MODELS
import numpy as np
from pathlib import Path
import csv

def read(path):
    with Path(path).open() as fp:
        return list(csv.DictReader(fp))

def write(path, rows):
    with open(path, 'w', newline='') as fp:
        wr = csv.DictWriter(fp, fieldnames=rows[0].keys(),lineterminator="\n")
        wr.writeheader()
        wr.writerows(rows)

def load(paths):
    out = defaultdict(dict)
    for p in paths:
        for t in read(p):
            q = int(t.get("charge",1))
            if q < 0:
                continue
            key = int(t["Z"]), t["model"], q
            assert t["configuration"] not in out[key]
            en = float(t["total_Ha"])
            assert np.isfinite(en) and float(t["residual_Ha"]) <= 2e-8
            out[key][t["configuration"]] = en
    return out

def predict(rows, name, z, truth):
    b, i = rows[z,name,0], rows[z,name,1]
    cb, ci = min(b,key=b.get), min(i,key=i.get)
    delta = (b[truth]-b[cb])*EV
    return cb,ci,(i[ci]-b[cb])*EV,delta


def report():
    new = ("states.csv", "fine.csv")
    old = (("main.csv", "ions.csv"), ("fine.csv", "ions_fine.csv"))
    rows = [load([path]+[PARENT/t for t in saved]) for path,saved in zip(new,old)]
    refs = {int(t["Z"]):t for t in read(PARENT/"results.csv") if t["model"]=="KL"}
    assert set(refs)==set(range(1,84))
    scores, snapshots, gaps = [], [], []
    names = ("X","PZ81","KL","pole_h1","RPA","FKL")
    for z,ref in refs.items():
        truth = ref["reference"]
        ie = float(ref["reference_eV"])
        snap = dict(Z=z,atom=ref["atom"],NIST_IE_eV=ie,reference=truth,
                    candidates=int(ref["candidate_count"]),madelung_exception=int(ref["exception"]))
        for model in names:
            for r in rows:
                for charge in (0,1):
                    assert r[z,model,charge].keys() == rows[0][z,"KL",charge].keys()
            a, b = (predict(r,model,z,truth) for r in rows)
            scores.append(dict(Z=z,atom=ref["atom"],model=model,reference=truth,
                               predicted=a[0],cation=a[1],hit=int(a[0]==truth),
                               exception=int(ref["exception"]),candidates=int(ref["candidate_count"]),
                               penalty_eV=a[3],NIST_IE_eV=ie,IE_eV=a[2],error_eV=a[2]-ie,
                               fine_IE_eV=b[2],change_eV=b[2]-a[2],stable=int(a[:2]==b[:2])))
            for key,value in (("IE_eV",a[2]),("error_eV",a[2]-ie),("hit",int(a[0]==truth))):
                snap[model+"_"+key] = round(value,7)
            if z==44:
                def gap(r):
                    d=r[z,model,0]
                    return (next(v for k,v in d.items() if k.endswith("4d8"))-d[truth])*EV
                gaps.append(dict(model=model,E_d8_minus_d7s_eV=gap(rows[0]),
                                 fine_gap_eV=gap(rows[1]),ionization_eV=a[2],IE_error_eV=a[2]-ie))
        snapshots.append(snap)
    write("scores.csv",scores)
    write("elements.csv",snapshots)
    write("ruthenium.csv",gaps)
    print("model   MAE     RMSE    bias    hits  contested  exceptions  refined MAE  max grid change   switches")
    for model in names:
        group = [t for t in scores if t["model"]==model]
        err = np.array([t["error_eV"] for t in group])
        hits = sum(t["hit"] for t in group)
        n_contested = sum(t["hit"] for t in group if t["candidates"]>1)
        exceptions = sum(t["hit"] for t in group if t["exception"])
        drift = np.array([t["change_eV"] for t in group])
        print(f"{model:8} {np.mean(abs(err)):.6f} {np.mean(err**2)**.5:.6f} {err.mean():+.6f}",
              hits,n_contested,exceptions,round(np.mean(abs(err+drift)),7),round(max(abs(drift)),7),
              sum(1-t["stable"] for t in group))
    for t in scores:
        if t["model"]=="FKL" and t["atom"] in ("Ru","Ce","Pt"):
            print("FKL",t["atom"],t["predicted"][-22:],t["penalty_eV"],t["IE_eV"],t["error_eV"])
    print("Post-hoc MAE by range, H-Ar / K-Xe / H-Xe / Cs-Bi")
    for m in ("KL","FKL","PZ81"):
        errors = np.array([abs(t["error_eV"]) for t in scores if t["model"]==m])
        print(m,*[round(q.mean(),7) for q in (errors[:18],errors[18:54],errors[:54],errors[54:])])
    for base in ("PZ81","KL"):
        errs = (np.array([abs(t["error_eV"]) for t in scores if t["model"]=="FKL"])-
                np.array([abs(t["error_eV"]) for t in scores if t["model"]==base]))
        print("Cs-Bi fraction of signed MAE change",errs[54:].sum()/errs.sum())
        print("FKL vs",base,"wins",sum(errs<0),"MAE difference",errs.mean())
        print("H-Ar, K-Xe, Cs-Bi paired MAE differences",*[np.mean(q) for q in (errs[:18],errs[18:54],errs[54:])])
    print("Ru E(d8)-E(d7s), eV", [(g["model"], round(g["E_d8_minus_d7s_eV"],6)) for g in gaps])

if __name__=="__main__":
    report()
