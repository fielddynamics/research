"""Test 07. Execute the fixed plan in PROTOCOL.md against Test 03."""
import argparse
import csv
from fractions import Fraction as F
import hashlib
import json
from math import sqrt, comb
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "test-03-shell-occupancy"
C = 17 * 0.51099895069 / 4
ENDS = [comb(i+2,3) - (comb(i,2) if i>=4 else 0) for i in range(9)]
MAGIC = [2*x for x in ENDS[1:8]]
RULES = ["zero","full","constant","reversed","directional"]
CONTROLS = ["liquid_contact","FRDM2012","HFB14"]
TIN = {(z,n) for z in (48,50,52) for n in (80,82,84)}
STENCILS = {
    "n_even": [(0,0,2),(0,-2,-1),(0,2,-1)],
    "mixed": [(0,0,.25),(-2,0,-.25),(0,-2,-.25),(-2,-2,.25)],
    "change": [(0,0,2),(0,-2,-1),(0,2,-1),(-2,0,-2),(-2,-2,1),(-2,2,1)]
}


def read(path):
    with path.open(newline="") as fp:
        return list(csv.DictReader(fp))


def save(name,rows):
    with (HERE/name).open("w",newline="") as fp:
        out = csv.DictWriter(fp,fieldnames=list(rows[0]),lineterminator="\n")
        out.writeheader()
        for r in rows:
            out.writerow({k:f"{v:.10f}" if isinstance(v,float) else v for k,v in r.items()})


def shell(count):
    assert count%2==0
    p = count//2
    left,right = next((a,b) for a,b in zip(ENDS,ENDS[1:]) if a<=p<=b)
    f = F(p-left,right-left)
    return f, (right-left)*f*(1-f)


def harmonic(u,v):
    return u*v/(u+v) if u+v else F(0)


def interaction(z,n):
    f,u = shell(z)
    g,v = shell(n)
    h = harmonic(u,v)
    weights = [0,1,F(3,4),1-f*g,1-(1-f)*(1-g)]
    assert weights[-1] == f*g + (1-f)*g + f*(1-g)
    assert all(0<=w<=1 for w in weights)
    return {key:C*float(h*w) for key,w in zip(RULES,weights)}


def algebra():
    uL,uR = shell(48)[1],shell(52)[1]
    vm,vp = shell(80)[1],shell(84)[1]
    assert (uL,uR,vm,vp)==(F(10,11),F(15,16),F(15,16),F(21,22))
    same = harmonic(uL,vm)-harmonic(uR,vp)
    opposite = harmonic(uL,vp)-harmonic(uR,vm)
    assert same<0 and opposite<0
    return {"same_coefficient":str(same),"opposite_coefficient":str(opposite)}


def build():
    table = {}
    for row in read(SOURCE/"fill-masses.csv"):
        z,n = int(row["Z"]),int(row["N"])
        if z%2 or n%2:
            continue
        base = float(row["shell_MeV"])
        gain = interaction(z,n)
        assert abs(base+gain["full"]-float(row["coupled_MeV"]))<2e-9
        assert abs(base+C*float(shell(z)[1]+shell(n)[1])-float(row["previous_MeV"]))<2e-9
        table[z,n] = {"observed":float(row["AME2020_MeV"]),"baseline":base,
                      **{k:base+v for k,v in gain.items()}}
    assert len(table)==663
    return table


def errors(rows,models=RULES):
    return dict(count=len(rows),MAE_MeV={m:mean(abs(r[m]-r["observed"]) for r in rows)
                                        for m in models})


def score(table):
    rows = []
    for r in read(SOURCE/"fill-differences.csv"):
        test = r["test"]
        if test not in STENCILS:
            continue
        z,n = int(r["Z"]),int(r["N"])
        points = {(z+i,n+j):w for i,j,w in STENCILS[test]}
        away = all(i!=j for i,j in points)
        clean = not TIN.intersection(points)
        assert int(r["away"])==away
        result = dict(test=test,isotope=r["isotope"],Z=z,N=n,away=int(away),
                      excludes_tin=int(clean),matched=int(r["matched"]))
        for m in ["observed",*RULES]:
            result[m] = sum(w*table[key][m] for key,w in points.items())
        for m,col in [("observed","AME2020"),("zero","shell"),("full","coupled")]:
            assert abs(result[m]-float(r[col+"_MeV"]))<2e-9
        for m in CONTROLS:
            x = r[m+"_MeV"]
            result[m] = float(x) if x else None
        assert bool(result["matched"]) == (all(4<=i+j<=208 for i,j in points)
                                            and all(result[m]!=None for m in CONTROLS))
        rows.append(result)
    results = {}
    for t,size in zip(STENCILS,[551,526,474]):
        sample = [r for r in rows if r["test"]==t]
        assert len(sample)==size
        transfer = [r for r in sample if r["away"] and r["excludes_tin"]]
        d = {}
        for name,sel in [("all",sample),("transfer",transfer)]:
            matched = [r for r in sel if r["matched"]]
            d[name] = errors(sel,RULES+["liquid_contact"])
            d[name+"_matched"] = errors(matched,RULES+CONTROLS)
        results[t] = d
    save("comparisons.csv",rows)
    return results


def uncertainties(table):
    path = HERE.parent/"data"/"ame2020-tin-uncertainties.csv"
    raw = path.read_bytes().replace(b"\r\n",b"\n")
    assert hashlib.sha256(raw).hexdigest()=="51a2eb35f919f05f5fd76cee1d1cf6ac76b18f9646fc8158d02fa69db843e397"
    sample = {(int(r["Z"]),int(r["N"])):r for r in read(path)}
    assert set(sample)==TIN
    def propagate(coeff):
        terms = [w*float(sample[key]["sigma_keV"])/1000 for key,w in coeff.items()]
        measured = -sum(w*float(sample[key]["mass_excess_keV"])/1000 for key,w in coeff.items())
        assert abs(measured-sum(w*table[key]["observed"] for key,w in coeff.items()))<1e-8
        return dict(observed_MeV=measured,sigma_independent_MeV=sqrt(sum(x*x for x in terms)),
                    sigma_upper_MeV=sum(map(abs,terms)))
    left = {(z,n):a*b for z,a in [(50,1),(48,-1)] for n,b in [(80,-1),(82,2),(84,-1)]}
    right = {(z,n):a*b for z,a in [(50,1),(52,-1)] for n,b in [(80,-1),(82,2),(84,-1)]}
    contrast = {key:left.get(key,0)-right.get(key,0) for key in sorted(TIN)}
    assert all(v==0 for (z,n),v in contrast.items() if z==50)
    result = dict(left=propagate(left),right=propagate(right),left_minus_right=propagate(contrast))
    result["shared_covariance_independent_MeV2"] = sum(
        left.get(key,0)*right.get(key,0)*(float(sample[key]["sigma_keV"])/1000)**2
        for key in sorted(TIN))
    return result


def neighborhoods(table):
    rows = []
    report = {}
    for z in MAGIC:
        for n in MAGIC:
            if not all((i,j) in table for i in [z-2,z,z+2] for j in [n-2,n,n+2]):
                continue
            name = f"{z}-{n}"
            corners,heights = [],[]
            for i in [-2,2]:
                side = []
                for j in [-2,2]:
                    def rectangle(m):
                        return table[z+i,n+j][m]-table[z+i,n][m]-table[z,n+j][m]+table[z,n][m]
                    row = dict(Z=z,N=n,proton_step=i,neutron_step=j,
                               **{m:rectangle(m)-rectangle("baseline") for m in ["observed",*RULES]})
                    for m,value in interaction(z+i,n+j).items():
                        assert abs(value-row[m])<1e-8
                    corners.append(row)
                    side.append(row)
                height = dict(Z=z,N=n,proton_step=i,neutron_step=0,
                              **{m:sum(r[m] for r in side) for m in ["observed",*RULES]})
                heights.append(height)
            rows.extend(corners+heights)
            report[name] = dict(rectangles=errors(corners),heights=errors(heights),
                                left_minus_right_MeV={m:heights[0][m]-heights[1][m]
                                                      for m in ["observed",*RULES]})
            if (z,n)==(50,82):
                for row,old in zip(heights,read(HERE.parent/"test-06-tin-asymmetry"/"tin-132.csv")):
                    assert abs(row["observed"]-float(old["required_MeV"]))<2e-9
                    assert abs(row["full"]-float(old["shared_MeV"]))<2e-9
    save("closure-rectangles.csv",rows)
    return report,rows


def run():
    table = build()
    results = dict(algebra=algebra(),uncertainty=uncertainties(table),scores=score(table))
    results["closures"],rows = neighborhoods(table)
    tin = results["closures"]["50-82"]
    diff = tin["left_minus_right_MeV"]
    e = tin["rectangles"]["MAE_MeV"]
    transfer = results["scores"]["change"]["transfer"]["MAE_MeV"]
    results["tests"] = dict(
        tin_heights=diff["directional"]>0 and tin["heights"]["MAE_MeV"]["directional"]<diff["observed"]/2,
        tin_rectangles=e["directional"]<min(e["full"],e["constant"]),
        transfer=all(transfer["directional"]<transfer[k] for k in RULES[:-1]))
    (HERE/"results.json").write_text(json.dumps(results,indent=2,allow_nan=False)+"\n")
    return results,rows


def plot(results,rows):
    import matplotlib.pyplot as plt
    import numpy as np
    ink,gray,blue,green,red = "#132f45","#496072","#42619d","#08776f","#b34c23"
    plt.rcParams.update({"font.size":10,"text.color":ink,"axes.labelcolor":gray,
                         "xtick.color":gray,"ytick.color":gray,"pdf.fonttype":42})
    tin = [r for r in rows if (r["Z"],r["N"])==(50,82)]
    fig=plt.figure(figsize=(12,7.6))
    fig.text(.06,.939,"NUCLEAR SHELL LAB     /     TEST 07     •     AME2020",color=green,weight="bold")
    fig.text(.058,.86,"The tin totals hide two opposing errors",weight="bold",size=22)
    fig.text(.06,.796,"Extra height of the tin-132 neutron gap above each neighbor after removing the fixed baseline, in MeV.",size=11)
    for i,(label,pos) in enumerate([("Tin above cadmium",0),("Tin above tellurium",2)]):
        ax=fig.add_axes([.103+.47*i,.322,.345,.34])
        src=[tin[pos],tin[pos+1],tin[4+i]]
        x=np.arange(3)
        for j,(field,title,color) in enumerate([("observed","Required",blue),("directional","Directional rule",green)]):
            y=[r[field] for r in src]
            ax.bar(x+.34*(j-.5),y,width=.32,color=color,label=title)
            for a,b in zip(x+.34*(j-.5),y):
                ax.text(a,b+.045,f"{b:.3f}",color=color,ha="center",size=9,weight="bold")
        ax.set_title(label,loc="left",weight="bold",pad=10)
        ax.set_xticks(x,["80 neutrons","84 neutrons","Sum"])
        ax.set_ylim(0,2.32)
        ax.spines[["top","right","left"]].set_visible(False)
        ax.set_axisbelow(True)
        ax.grid(axis="y",color="#dde7ef")
        ax.tick_params(length=0,pad=6)
        if i==1:
            ax.legend(loc="upper left",frameon=False)
        errs=[r["directional"]-r["observed"] for r in src]
        ax.text(0,-.24,"Errors   "+f"{errs[0]:+.3f}   and   {errs[1]:+.3f}    →    {errs[2]:+.3f} MeV",
                transform=ax.transAxes,color=red,weight="bold")
    scores=results["scores"]["change"]["transfer"]
    vals=scores["MAE_MeV"]
    fig.text(.06,.135,f"Across {scores['count']} gap changes away from equal inventories and excluding the nine tin-region masses, the directional rule missed its target.",size=10.5)
    fig.text(.06,.086,f"Mean absolute errors were {vals['directional']:.4f} MeV for the rule, {vals['zero']:.4f} without sharing and {vals['constant']:.4f} for a constant three-quarter weight.",size=10.5)
    fig.savefig(HERE/"direction.pdf")
    fig.savefig(HERE/"direction.png",dpi=145)
    plt.close(fig)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot",action="store_true")
    args=parser.parse_args()
    result,rows=run()
    if args.plot:
        plot(result,rows)
    print("Scientific decision criteria",result["tests"])
