"""Test 63. Walsh decomposition of four-slot binding windows. No energy fit."""
import csv
from decimal import Decimal as D, getcontext
from itertools import product
from math import comb,prod
from pathlib import Path
from statistics import median

getcontext().prec=64
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
def read(path):
    with (ROOT/path).open() as f:
        return list(csv.DictReader(f))
def write(name,rows):
    with (HERE/name).open("w",newline="") as f:
        out=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        out.writeheader()
        for row in rows:
            out.writerow({k:format(v.normalize(),"f") if isinstance(v,D) else v for k,v in row.items()})
def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))

bits=list(product([-1,1],repeat=4))
W=[[prod(v for i,v in enumerate(s) if mask>>i&1) for s in bits] for mask in range(16)]
assert all(dot(w,u)==16*int(i==j) for i,w in enumerate(W) for j,u in enumerate(W))
def walsh(B):
    values=[B[s.count(1)] for s in bits]
    coeff=[dot(w,values)/D(16) for w in W]
    assert all(dot(w,coeff)==v for w,v in zip(zip(*W),values))
    assert dot(values,values)==16*dot(coeff,coeff)
    r=[coeff[(1<<i)-1] for i in range(5)]
    assert all(c==r[i.bit_count()] for i,c in enumerate(coeff))
    assert sum(comb(4,i)*c*c for i,c in enumerate(r))==dot(coeff,coeff)
    return r

def run():
    masses=read("data/ame2020_mass_excess.csv")
    m={(int(r["Z"]),int(r["N"])):D(r["mass_excess_keV"])/1000 for r in masses}
    sd={r["element"]+str(int(r["Z"])+int(r["N"])): (int(r["Z"]),int(r["N"])) for r in masses}
    uncertainty={(int(r["Z"]),int(r["N"])):D(r["sigma_keV"])/1000 for r in read("data/ame2020-sigma.csv")}
    sd["empty"]=(0,0)
    m[0,0]=uncertainty[0,0]=D(0)
    base={r["isotope"].replace("-",""):D(r["smooth_contact_MeV"]) for r in read("test-02-shared-gates/shared-masses.csv")}
    base["empty"]=D(0)
    B={name:z*m[1,0]+n*m[0,1]-m[z,n] for name,(z,n) in sd.items()}
    ref={}
    for label in ["FRDM2012","HFB14"]:
        ref[label]={(int(r["Z"]),int(r["N"])) for r in read("data/"+label+".csv")}
    samples=read("test-34-four-gains/gains.csv")
    rows=[]
    for r in samples:
        names=r["path"].split()
        path=[sd[name] for name in names]
        assert all(b[0]-a[0]==2 and b[1]-a[1]==2 for a,b in zip(path,path[1:]))
        b=[B[x] for x in names]
        a=[base[x] for x in names]
        s=[uncertainty[k] for k in path]
        w=walsh(b)
        wres=walsh([c-d for c,d in zip(b,a)])
        P0=dot([-1,3,-3,1],b[:4])
        P1=dot([-1,3,-3,1],b[1:])
        assert (P1-P0)==16*w[4] and P0+P1==16*w[3]
        assert 16*w[2]==b[0]-2*b[2]+b[4]
        assert P1==D(r["third"])
        def forecast(x):
            return x[0]-2*x[1]+2*x[3]
        def bound(c):
            return dot([abs(x) for x in c],s)
        err=P0+P1
        assert err==b[4]-forecast(b)
        assert err==dot([1,-2,0,2,-1],[m[k] for k in path])
        assert err==D(r["right"])-D(r["left"])
        sigma=bound([-1,2,0,-2,1])
        # All endpoint residuals use measured minus forecast in MeV.
        row=dict(end=r["end"],mid=r["mid"],path=r["path"],magic=int(r["magic"]),
                 common=int(all(k in both for both in ref.values() for k in path)),
                 omitted=int(bool({"O16","Zn64","Ge64"}.intersection(names))),
                 B4=b[4],P0=P0,P1=P1,opposite=int(P0*P1<0),
                 sd_max=sigma,outside3=int(abs(err)>3*sigma),forecast=forecast(b),
                 w2=w[2],w3=w[3],w4=w[4],res_w2=wres[2],res_w3=wres[3],res_w4=wres[4],
                 sd_w2_max=bound([1,0,-2,0,1])/16,sd_w4_max=bound([1,-4,6,-4,1])/16,
                 inversion=err,last_gain=b[4]-(2*b[3]-b[2]),
                 quadratic=b[4]-(3*b[3]-3*b[2]+b[1]),cubic=16*w[4],
                 frozen02=b[4]-a[4],corrected02=err-(a[4]-forecast(a)))
        assert row['corrected02']==16*wres[3]
        rows.append(row)
    assert len(rows)==516 and sum(r["common"] for r in rows)==494
    rows.sort(key=lambda x:x["end"])
    write("windows.csv",rows)
    results=[]
    for grp,eligible in [("all",lambda r:True),("common",lambda r:r["common"]),
                         ("magic",lambda r:r["magic"]),("other",lambda r:not r["magic"]),
                         ("omit_named",lambda r:not r["omitted"])]:
        sample=[r for r in rows if eligible(r)]
        for method in ("inversion","last_gain","quadratic","cubic","frozen02","corrected02"):
            errors=[abs(r[method]) for r in sample]
            results.append(dict(group=grp,method=method,n=len(sample),
                mae=round(sum(errors)/len(errors),9),median=median(errors),worst=max(errors),
                opposite=sum(r["opposite"] for r in sample),outside3=sum(r["outside3"] for r in sample)))
    write("metrics.csv",results)
    print("Exact four-bit identities and mass cross-checks passed for",len(rows),"windows.")
    print("Oxygen observed gain",B["O16"]-4*B["He4"],"forecast",2*(B["C12"]-3*B["He4"]))

if __name__=="__main__":
    run()
