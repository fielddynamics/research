"""Test 64. Conditional energy constraints for the matched 15-site core."""
import argparse
import csv
from decimal import Decimal as D, getcontext
from itertools import product
import json
from pathlib import Path

import sympy as s
import walsh_exchange as core

HERE = Path(__file__).resolve().parent
getcontext().prec = 64


def check_model():
    # Reduced units with hbar = 1. A common carrier phase drops out.
    c, d = s.symbols("c d", real=True)
    z = c - s.I*d
    psi = s.Matrix([1, z, z])/s.sqrt(3)
    for target, op in [(1, s.eye(3)), (core.eps+4*core.g/3, core.K)]:
        diff = s.expand((psi.H*op*psi)[0]-target)
        assert s.simplify(diff.subs(d**2, 1-c**2)) == 0
    # Directly enumerate all subsets with a general complex polarization.
    a = s.symbols("a:3", real=True)
    b = s.symbols("b:3", real=True)
    u = sum(i*i+j*j for i, j in zip(a, b))
    v = sum(a)**2+sum(b)**2-u
    L, m, q, eta = s.symbols("L m q eta", real=True)
    bias = s.Symbol("bias", real=True)
    totals = [0]*5
    for x, y, h, r in product((-1, 1), repeat=4):
        signs = (x, y, h)
        amp = sum(t*(i+s.I*j) for t, i, j in zip(signs, a, b))
        k = (x+y+h+r+4)//2
        totals[k] += q+m*k+L*(1+(bias+eta*r)*x*y*h)*amp*s.conjugate(amp)
    B = [t/n for t, n in zip(totals, (1, 4, 6, 4, 1))]
    w2 = (B[0]-2*B[2]+B[4])/16
    w3 = (-B[0]+2*B[1]-2*B[3]+B[4])/16
    w4 = (B[0]-4*B[1]+6*B[2]-4*B[3]+B[4])/16
    assert s.expand(w2-L*(1+eta)*v/6) == 0
    assert s.expand(w3-L*bias*u/4) == 0 and s.expand(w4-L*eta*u) == 0
    assert s.expand(2*u-v-sum((t[i]-t[j])**2 for t in (a, b)
                              for i in range(3) for j in range(i))) == 0
    # Distances from the line through k = 1 and k = 3.
    R = [B[k]-((3-k)*B[1]+(k-1)*B[3])/2 for k in (0, 2, 4)]
    for res, target in zip(R, (2*L*(u+v), 2*L*(u-v/3), 2*L*(u+v))):
        assert s.expand(res.subs({eta: 1, bias: 0})-target) == 0
    print("Conserved energy, subset means and contrast bounds verified symbolically.")


def score(row, prefix):
    w2, w3, w4 = (D(row[prefix+j]) for j in ("w2", "w3", "w4"))
    s2, s3, s4 = (D(row[j]) for j in ("sd_w2_max", "sd_max", "sd_w4_max"))
    a, c = 3*w2+w4, 3*w2-2*w4
    outside = a*c > 0
    robust = outside and abs(a) > 3*(3*s2+s4) and abs(c) > 3*(3*s2+2*s4)
    odd = abs(16*w3) > 3*s3
    floor = min(abs(a), 4*abs(c)/9) if outside else D(0)
    # The even-coefficient bound is conservative. Round down in the CSV.
    R0, R2, R4 = 2*a-8*w3, (2*a-8*c)/9, 2*a+8*w3
    assert (R0+R4)/4 == a and (R0+R4-18*R2)/16 == c
    return dict(end=row["end"], series="raw" if not prefix else "minus02",
                w2=w2, w3=w3, w4=w4, R0=R0, R2=R2, R4=R4,
                outside=int(outside), even_rejected=int(robust), odd_rejected=int(odd),
                either_rejected=int(robust or odd),
                floor_MeV=floor.quantize(D(".000000000001"), rounding="ROUND_FLOOR"))


def phase_limits(row):
    """Post hoc necessary contrast for two arbitrary samples of the same mode."""
    w2, w3, w4 = (D(row[k]) for k in ("w2", "w3", "w4"))
    dx, dy = 3*D(row["sd_max"])/4, 3*D(row["sd_w4_max"])
    assert abs(w4) > dy
    ratio = 4*w3/w4
    low = max(0, 4*abs(w3)-dx)/(abs(w4)+dy)
    high = (4*abs(w3)+dx)/(abs(w4)-dy)
    # Solve -1 <= 6*(w2/w4)*eta/(1+eta) <= 2 on both sides of zero.
    rho = w2/w4
    limit = 1/(1+abs(ratio))
    pos = min(limit, 1/max(D(1), -6*rho-1, 3*rho-1))
    neg = min(limit, 1/max(D(1), 1-3*rho, 1+6*rho))
    for eta in [pos, -neg]:
        t = 6*rho*eta/(1+eta)
        tol = D("1e-55")
        assert -1-tol <= t <= 2+tol and abs(eta)*(1+abs(ratio)) <= 1+tol
    return dict(mean_over_half_difference=float(ratio), abs_interval=[float(low), float(high)],
                max_abs_eta=float(max(pos, neg)), max_abs_cosine=float((1+abs(ratio))*max(pos, neg)))


def oxygen_bound(row):
    """Exact minimax error with B0=0. Eliminate linear trends with Qk=Bk-k*B1."""
    from fractions import Fraction as F
    assert row["path"] == "empty He4 Be8 C12 O16"
    w2, w3, w4 = [F(row[k]) for k in ("w2", "w3", "w4")]

    q4 = 16*(3*w2+w4-2*w3)/2
    q2, q3 = (q4-16*w2)/2, (q4-16*w3)/2
    assert q4-2*q3 == F(row["inversion"])
    # If w4 >= 0, the fitted 16(C-w3) is nonpositive.
    e = (10*q3-18*q2)/34
    # If w4 <= 0, the fitted 16(A-2*w3) is nonpositive.
    e_other = q4/5
    assert 16*(3*w2-2*w4-w3) == 34*e
    assert 0 < e < e_other
    q = [0, 0, q2, q3, q4]
    witness = [0, -e, q2+e, q3-e, 2*q3]
    assert max(abs(a-b) for a, b in zip(witness, q)) == e
    # eta=+1, polarization (1,1,1) gives subset intensities (18,0,2,0,18).
    slope = (witness[3]-witness[1])/2
    intercept = witness[1]-slope
    L = -intercept/18
    assert L > 0
    assert [intercept+slope*k+L*i for k, i in enumerate((18, 0, 2, 0, 18))] == witness
    return dict(Q_MeV=[float(x) for x in q], exact_error_MeV=str(e),
                error_MeV=float(e), opposite_sign_lower_bound_MeV=float(e_other),
                witness_MeV=[float(x) for x in witness])


def make_plot(windows, rows, oxygen):
    import matplotlib.pyplot as plt
    import numpy as np
    navy, teal, red, slate, bg = "#132C46", "#007C77", "#BC412E", "#46627D", "#F4F7FA"
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": navy,
                         "axes.labelcolor": slate, "xtick.color": slate, "ytick.color": slate,
                         "pdf.fonttype": 42, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.spines.left": False, "axes.spines.bottom": False})
    fig = plt.figure(figsize=(10, 11.5), facecolor="white")
    def label(x, y, msg, size=11, col=navy, bold=False):
        fig.text(x, y, msg, fontsize=size, color=col, weight="bold" if bold else "normal")
    label(.07,.953,"FIELD DYNAMICS     /     SHELL CLOSURE LAB                                       TESTS 63   +   64",10,teal,True)
    label(.07,.904,"What the Hadamard split reveals",26,navy,True)
    label(.07,.873,"Oxygen’s two parity sums nearly cancel. The same masses fail a stronger test of full exchange.",12)
    label(.07,.822,"01    Three-slot parity sums",14,navy,True)
    label(.55,.822,"02    Oxygen sequence",14,navy,True)
    label(.07,.795,"Fourth slot absent and present, in MeV",10,slate)
    label(.55,.795,"Binding above free helium units, in MeV",10,slate)
    ax = fig.add_axes([.105,.61,.34,.153],facecolor=bg)
    lookup = {r["end"]: r for r in windows}
    names = ["O16","Ne20","Ge64","Zn64"]
    for key, col, off, name in [("P0", teal, -.175, "Absent"),("P1",red,.175,"Present")]:
        ax.bar(np.arange(4)+off, [float(lookup[n][key]) for n in names],.32,color=col,label=name)
    ax.axhline(0,color=navy,lw=.7)
    ax.set(xticks=range(4),xticklabels=["O-16","Ne-20","Ge-64","Zn-64"],ylim=(-9,10),yticks=[-8,-4,0,4,8])
    ax.legend(loc="upper right",frameon=False,fontsize=9)
    ax = fig.add_axes([.588,.61,.33,.153],facecolor=bg)
    ax.axhline(0,color=slate,lw=.6)
    ax.plot(range(5),oxygen["Q_MeV"],"o-",lw=2,color=navy,label="AME2020")
    ax.plot(range(5),oxygen["witness_MeV"],"s--",ms=4,color=red,label="Best full transfer*")
    ax.set(xticks=range(5),xticklabels=["Empty","He-4","Be-8","C-12","O-16"],ylim=(-4,17))
    ax.legend(loc="upper left",frameon=False,fontsize=9)
    label(.07,.554,"The oxygen sum is −0.11283 MeV.",11,navy,True)
    label(.07,.532,"The next sequence gives −9.89050 MeV.",10,slate)
    label(.55,.554,"*Minimum worst error of 2.18825 MeV",11,navy,True)
    label(.55,.532,"The empty state is fixed at zero.",10,slate)
    label(.07,.48,"03    Which measured pairs can full transfer produce?",15,navy,True)
    label(.07,.455,"Each dot represents five successive masses separated by two protons and two neutrons.",10,slate)
    ax = fig.add_axes([.116,.16,.487,.257],facecolor=bg)
    group = {r["end"]: r for r in rows if r["series"] == "raw"}
    x = np.linspace(-1.9,1.9,501)
    ax.fill_between(x,-x/3,2*x/3,color="#B7E5DC")
    for f in (-1/3,2/3):
        ax.plot(x,x*f,color=teal,lw=.85)
    ax.axhline(0,color=slate,lw=.45)
    ax.axvline(0,color=slate,lw=.45)
    ax.scatter([float(r["w4"]) for r in group.values()],[float(r["w2"]) for r in group.values()],
               color=navy,s=11,alpha=.47,linewidths=0)
    for n, msg, off in [("O16","O-16",(-11,10)),("Ge64","Ge-64",(7,-12)),("Zn64","Zn-64",(-54,-11))]:
        r = group[n]
        point = float(r["w4"]), float(r["w2"])
        ax.scatter(*point,s=55,color=red,edgecolor="white",lw=.9,zorder=4)
        ax.annotate(msg,point,xytext=off,textcoords="offset points",color=red,weight="bold",fontsize=9)
    ax.set(xlim=(-1.9,1.9),ylim=(-1.4,1.4),xlabel="Four-slot coefficient  $w_4$  (MeV)",
           ylabel="Pair coefficient  $w_2$  (MeV)")
    label(.646,.393,"Allowed region",12,teal,True)
    label(.646,.359,r"$-1/3 \leq w_2/w_4 \leq 2/3$",14)
    label(.646,.33,"The origin is also allowed.",10,slate)
    label(.646,.28,"446 of 516",19,red,True)
    label(.646,.256,"lie outside the green region.",10)
    label(.646,.214,"416 remain outside after",10)
    label(.646,.194,"a conservative allowance for",10)
    label(.646,.174,"measurement uncertainty.",10)
    label(.07,.073,"Model assumptions",10,navy,True)
    label(.07,.052,"The fourth slot selects opposite exchange extrema. Binding is affine in count plus one signed intensity term.",9,slate)
    label(.07,.032,"AME2020  /  Atomic mass excesses  /  Overlapping sequences  /  Fixed Test 34 sample  /  No independent validation set",8,slate)
    for ext in ("png", "pdf"):
        fig.savefig(HERE/("walsh-mev."+ext),dpi=180)
    plt.close(fig)


def run(plot):
    check_model()
    with (HERE.parent/"test-63-walsh-binding/windows.csv").open() as f:
        windows = list(csv.DictReader(f))
    assert len(windows) == len({r["end"] for r in windows}) == 516
    rows = [score(r, p) for p in ("", "res_") for r in windows]
    oxygen = oxygen_bound(next(r for r in windows if r["end"] == "O16"))
    phases = {r["end"]: phase_limits(r) for r in windows if r["end"] in ("O16", "Ge64", "Zn64", "Ne20")}
    assert phases["O16"]["abs_interval"][1] < phases["Ge64"]["abs_interval"][0]
    assert phases["Ge64"]["abs_interval"][1] < phases["Zn64"]["abs_interval"][0]
    summary = {"oxygen": oxygen, "two_phases": phases}
    for series in ("raw", "minus02"):
        group = [r for r in rows if r["series"] == series]
        summary[series] = {"count": len(group), **{
            field: sum(r[field] for r in group)
            for field in ("outside", "even_rejected", "odd_rejected", "either_rejected")}}
    with (HERE/"constraints.csv").open("w", newline="") as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
    (HERE/"summary.json").write_text(json.dumps(summary, indent=2)+"\n")
    print(summary)
    if plot:
        make_plot(windows, rows, oxygen)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", action="store_true")
    run(parser.parse_args().plot)
