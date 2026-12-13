"""Test the spin signature for every frozen occupancy pair and for actual errors."""
import re
from collections import defaultdict
from separate import PARENT, TEN, np, load, read, write, EV


def cfg(s):
    return {nl:int(k) for nl,k in re.findall(r"(\d[spdf])(\d+)",s)}


def unpaired(c):
    return sum(min(k, 2*(2*"spdf".index(nl[1])+1)-k) for nl,k in c.items())


def all_pairs(fine):
    fd = "fine.csv" if fine else "states.csv"
    rows = load([fd,TEN/fd,PARENT/("fine.csv" if fine else "main.csv"),
                 PARENT/("ions_fine.csv" if fine else "ions.csv")])
    out = []
    for z in range(1,84):
        for a in rows[z,"FKL",0]:
            for b in rows[z,"FKL",1]:
                n,i = cfg(a),cfg(b)
                if not all(n.get(k,0)>=v for k,v in i.items()):
                    continue
                change = unpaired(i)-unpaired(n)
                assert abs(change)==1
                def value(m):
                    return EV*(rows[z,m,1][b]-rows[z,m,0][a])
                d1 = value("PF")-value("PZ81")
                d2 = value("FKL")-value("FP")
                orb = next(k for k in n if n[k]>i.get(k,0))
                out.append(dict(Z=z,neutral=a,ion=b,hole=orb,delta_unpaired=change,
                    spin_with_PZbase_eV=d1,spin_with_Fbase_eV=d2,spin_mean_eV=(d1+d2)/2))
    return out


def study(fine):
    print("fine",fine)
    scores = read("refined.csv" if fine else "elements.csv")
    pairs = all_pairs(fine)
    if not fine:
        write("pairs.csv",pairs)
    for key in ("spin_with_PZbase_eV","spin_with_Fbase_eV","spin_mean_eV"):
        x = np.array([r[key]*r["delta_unpaired"] for r in pairs])
        print(key,"negative",sum(x<0),"/",len(x),"range",x.min(),x.max())
    for m in ("PP","FP","PF","FF"):
        e = np.array([float(t[m+"_err_eV"]) for t in scores])
        print(m,"MAE H-Xe and Cs-Bi, median abs, adjacent-difference MAE",
              *[round(v,7) for v in (np.mean(abs(e[:54])),np.mean(abs(e[54:])),
                np.median(abs(e)),np.mean(abs(np.diff(e))))])
    groups = defaultdict(list)
    for r in scores:
        if r["same_choices"]=="0":
            print("occupancy switch", r["atom"])
            continue
        ds = unpaired(cfg(r["PP_ion"]))-unpaired(cfg(r["PP_neutral"]))
        groups[ds].append(r)
    for ds, group in sorted(groups.items()):
        shift = np.array([float(t["spin_eV"]) for t in group])
        print("delta u",ds,"count",len(group),"opposite signs",sum(ds*shift<0),
              "mean",shift.mean())
        for m in ("PP","FP","PF","FF"):
            e = np.array([float(t[m+"_err_eV"]) for t in group])
            print(m,"bias, MAE",round(e.mean(),6),round(np.mean(abs(e)),6))
        print("FKL-PZ81 mean, std",*[p([float(t["delta_eV"]) for t in group]) for p in (np.mean,np.std)])
    return pairs


if __name__=="__main__":
    first,second = study(False),study(True)
    assert len(first)==len(second)
    print("max paired drift",max(abs(a["spin_mean_eV"]-b["spin_mean_eV"]) for a,b in zip(first,second)))
