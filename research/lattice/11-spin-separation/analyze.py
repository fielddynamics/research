"""Two-factor decomposition of the signed ionization shift. No energy fitting."""
from separate import PARENT, TEN, np, EV, read, write, load
from compare import predict


def decompose(fine):
    fd = "fine.csv" if fine else "states.csv"
    rows = load([fd,TEN/fd,PARENT/("fine.csv" if fine else "main.csv"),
                 PARENT/("ions_fine.csv" if fine else "ions.csv")])
    refs = read(TEN/'elements.csv')
    models = dict(PP="PZ81",FP="FP",PF="PF",FF="FKL")
    out = []
    for ref in refs:
        z = int(ref["Z"])
        t = dict(Z=z,atom=ref['atom'],NIST_eV=float(ref["NIST_IE_eV"]))
        ie = {}
        occ = set()
        for tag,m in models.items():
            for q in (0,1):
                assert rows[z,m,q].keys()==rows[z,"PZ81",q].keys()
            neutral,ion,val,gap = predict(rows,m,z,ref['reference'])
            ie[tag] = val
            occ.add((neutral,ion))
            t[tag+"_IE_eV"] = val
            t[tag+"_err_eV"] = val-t["NIST_eV"]
            t[tag+"_hit"] = int(neutral==ref['reference'])
            t[tag+"_neutral"] = neutral
            t[tag+"_ion"] = ion
        t["same_choices"]=int(len(occ)==1)
        t["base_eV"]=.5*(ie["FP"]-ie["PP"]+ie["FF"]-ie["PF"])
        t["spin_eV"]=.5*(ie["PF"]-ie["PP"]+ie["FF"]-ie["FP"])
        t["interaction_eV"]=ie["FF"]-ie["PF"]-ie["FP"]+ie["PP"]
        t["delta_eV"]=ie["FF"]-ie["PP"]
        assert abs(t["base_eV"]+t["spin_eV"]-t["delta_eV"])<1.e-12
        out.append(t)
    write("refined.csv" if fine else "elements.csv",out)
    print("refinement",fine)
    for tag in models:
        error=np.array([r[tag+"_err_eV"] for r in out])
        print(tag,"MAE, bias, config",round(np.abs(error).mean(),6),round(error.mean(),6),
              sum(t[tag+"_hit"] for t in out))
    for lo,hi in [(1,83),(57,70),(1,56),(71,83)]:
        group=out[lo-1:hi]
        print(lo,hi,"equal choices",sum(t['same_choices'] for t in group))
        for key in ("delta_eV","base_eV","spin_eV","interaction_eV"):
            a=np.array([t[key] for t in group])
            print(key,round(a.mean(),7),round(a.std(),7))
    d = np.array([abs(t["FF_err_eV"])-abs(t["PP_err_eV"]) for t in out])
    print("La-Yb share of excess absolute error",d[56:70].sum()/d.sum())
    return out


if __name__=="__main__":
    main = decompose(False)
    fine = decompose(True)
    for tag in ("PP","FP","PF","FF"):
        n = sum(any(a[tag+k]!=b[tag+k] for k in ("_neutral","_ion")) for a,b in zip(main,fine))
        print(tag,"switches",n,"max drift",max(abs(t[tag+"_IE_eV"]-u[tag+"_IE_eV"]) for t,u in zip(main,fine)))
