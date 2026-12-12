"""Conditional exchange bound for opposite proton-neutron mass rectangles."""
import argparse
import csv
from fractions import Fraction as F
import json
from math import sqrt, comb, cos, pi, degrees
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
C = 17 * 0.51099895069 / 4
P = [comb(i+2,3)-(comb(i,2) if i>=4 else 0) for i in range(9)]


def read(file):
    with file.open(newline="") as fp:
        return list(csv.DictReader(fp))


def shell(n):
    p = n//2
    lo,hi = next((a,b) for a,b in zip(P,P[1:]) if a<=p<=b)
    f = F(p-lo,hi-lo)
    return f,(hi-lo)*f*(1-f)


def amplitude(f):
    return np.array([sqrt(1-f),sqrt(f)])


def density(p,q):
    x = np.kron(amplitude(p),amplitude(q))
    return np.outer(x,x)


def score(z,n,table):
    # A is a proton hole and neutron particle, B the reverse.
    f,u = shell(z-2)
    g,v = shell(n+2)
    h,t = shell(n-2)
    k,r = shell(z+2)
    assert min(f,h)>=F(1,2) and max(g,k)<=F(1,2)
    scale_a = C*float(u*v/(u+v))
    scale_b = C*float(t*r/(t+r))
    def rect(i,j,model):
        def mass(a,b):
            return float(table[a,b][model+"_MeV"])
        return mass(z+i,n+j)-mass(z+i,n)-mass(z,n+j)+mass(z,n)
    def contrast(model):
        x = (rect(-2,2,"AME2020")-rect(-2,2,model))/scale_a
        y = (rect(2,-2,"AME2020")-rect(2,-2,model))/scale_b
        return x,y
    a,b = contrast("previous")
    la,lb = contrast("liquid_contact")
    rho = density(f,g)
    sigma = density(h,k)
    diff = rho-sigma
    bound = sqrt(max(0,1-(amplitude(f)@amplitude(h)* (amplitude(g)@amplitude(k)))**2))
    if f==h and g==k:
        bound = 0.
    assert abs(np.abs(np.linalg.eigvalsh(diff)).sum()/2-bound)<1e-12
    assert abs(np.trace(diff))<1e-12
    # Tight bound for real amplitudes or identical phase conventions.
    swap = np.eye(4)[[0,2,1,3]]
    avg = (diff+swap@diff@swap)/2
    val,U = np.linalg.eigh(avg)
    sharp = float(val[val>1e-12].sum())
    E = U[:,val>1e-12]@U[:,val>1e-12].T
    assert np.max(abs(E@swap-swap@E))<1e-10
    assert abs(np.trace(E@diff)-sharp)<1e-12 and sharp<=bound+1e-12
    # Recheck the two local phase conventions permitted by the general bound.
    for alpha,beta in [(0.,0.),(.4,-.7),(0.,np.pi)]:
        d = np.kron([1,np.exp(1j*alpha)],[1,np.exp(1j*beta)])
        phased = d[:,None]*diff*d.conj()[None,:]
        assert abs(np.abs(np.linalg.eigvalsh(phased)).sum()/2-bound)<1e-12
    return dict(Z=z,N=n,isotope=table[z,n]["isotope"],scale_A_MeV=scale_a,scale_B_MeV=scale_b,
                required_A=a,required_B=b,absolute_difference=abs(a-b),
                trace_bound=bound,real_symmetric_bound=sharp,
                min_exchange_defect=max(abs(a-b)-bound,0.),
                min_two_corner_MAE_MeV=min(scale_a,scale_b)*max(0.,abs(a-b)-bound)/2,
                liquid_absolute_difference=abs(la-lb))


def uncertainty(row):
    # R_A/s_A - R_B/s_B. Reference H and neutron mass terms cancel.
    weights = {}
    for i,j,scale in [(-2,2,row["scale_A_MeV"]),(2,-2,-row["scale_B_MeV"])]:
        for z,n,c in [(50+i,82+j,1),(50+i,82,-1),(50,82+j,-1),(50,82,1)]:
            weights[z,n] = weights.get((z,n),0.)-c/scale
    data = {(int(r["Z"]),int(r["N"])):r for r in read(LAB/"data"/"ame2020-tin-uncertainties.csv")}
    assert len(weights)==7
    for idx in [0,1]:
        assert abs(sum(key[idx]*w for key,w in weights.items()))<1e-10
    sigma = [w*float(data[key]["sigma_keV"])/1000 for key,w in weights.items()]
    return dict(sigma_independent=sqrt(sum(s*s for s in sigma)),sigma_upper=sum(map(abs,sigma)),
                mass_excess_weights_per_MeV={f"{z}-{n}":w for (z,n),w in weights.items()})


def minimum_overlap(theta):
    """Minimum input overlap given a common cap on the two phase differences."""
    value = 1.
    for x,y in [(10/11,15/16),(1/22,1/16)]:
        a,b = sqrt(x*y),sqrt((1-x)*(1-y))
        value *= sqrt(a*a+b*b+2*a*b*cos(theta))
    return value


def phase_constraint(tin):
    # Cauchy-Schwarz for the accepted and rejected components separately.
    a,b = tin["required_A"],tin["required_B"]
    assert 0<b<a<1
    fidelity = sqrt(a*b)+sqrt((1-a)*(1-b))
    assert minimum_overlap(pi)<fidelity<minimum_overlap(0)
    low,high = 0.,pi
    for _ in range(64):
        mid = (low+high)/2
        if minimum_overlap(mid)>fidelity:
            low = mid
        else:
            high = mid
    assert abs(minimum_overlap(high)-fidelity)<1e-12
    return dict(output_overlap_ceiling=fidelity,minimum_max_phase_degrees=degrees(high),
                input_overlap_constant_phase=minimum_overlap(0),
                input_overlap_90_degree_cap=minimum_overlap(pi/2))


def run():
    table = {(int(r["Z"]),int(r["N"])):r for r in read(LAB/"test-03-shell-occupancy"/"fill-masses.csv")}
    rows = [score(z,n,table) for z in (2*p for p in P[1:8]) for n in (2*p for p in P[1:8])
            if all((z+i,n+j) in table for i in (-2,0,2) for j in (-2,0,2))]
    assert len(rows)==5
    tin = next(r for r in rows if r["isotope"]=="Sn-132")
    old = {(int(r["Z"]),int(r["N"]),int(r["proton_step"]),int(r["neutron_step"])):r
           for r in read(LAB/"test-07-particle-hole"/"closure-rectangles.csv")}
    for row in rows:
        z,n = row["Z"],row["N"]
        for i,j,key in [(-2,2,"A"),(2,-2,"B")]:
            corner = old[z,n,i,j]
            assert abs(float(corner["full"])-row["scale_"+key+"_MeV"])<1e-9
            assert abs(float(corner["observed"])/float(corner["full"])-row["required_"+key])<1e-9
    with (HERE/"bounds.csv").open("w",newline="") as fp:
        writer = csv.DictWriter(fp,fieldnames=list(tin),lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k:f"{v:.10f}" if isinstance(v,float) else v for k,v in row.items()})
    out = dict(tin=tin,uncertainty=uncertainty(tin),phase=phase_constraint(tin))
    # One-source sensitivity, not a confidence interval. Cd-132 enters only A.
    cd_sigma = next(float(r["sigma_keV"]) for r in read(LAB/"data"/"ame2020-tin-uncertainties.csv")
                    if r["Z"]=="48" and r["N"]=="84")/1000
    shift=cd_sigma/tin["scale_A_MeV"]
    lower=dict(tin,required_A=tin["required_A"]-shift)
    out["one_source_sensitivity"] = dict(Cd132_sigma_MeV=cd_sigma,
        required_A_lower=lower["required_A"],
        phase_floor_lower_degrees=phase_constraint(lower)["minimum_max_phase_degrees"],
        required_A_upper=tin["required_A"]+shift)
    (HERE/"exchange.json").write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
    return rows,out


def plot(out):
    import matplotlib.pyplot as plt
    ink,gray,blue,green,red = "#132f45","#496072","#42619d","#08776f","#b34c23"
    plt.rcParams.update({"font.size":10,"text.color":ink,"axes.labelcolor":gray,
                         "xtick.color":gray,"ytick.color":gray,"pdf.fonttype":42})
    tin,phase,sigma=out["tin"],out["phase"],out["uncertainty"]
    fig=plt.figure(figsize=(12.6,7.4))
    fig.text(.058,.936,"NUCLEAR SHELL LAB    /    TEST 08     •     TIN-132",color=green,weight="bold")
    fig.text(.057,.849,"Can a common response distinguish the two inputs?",size=22,weight="bold")
    fig.text(.058,.783,"Tin’s opposite corners exchange the roles of a proton hole and a neutron particle, after removing the baseline.",size=11)
    ax=fig.add_axes([.095,.31,.32,.34])
    y=[tin["trace_bound"],tin["absolute_difference"]]
    ax.bar([0,1],y,color=[green,blue],width=.53)
    ax.errorbar([1],[y[1]],yerr=sigma["sigma_independent"],color=ink,capsize=6)
    ax.set_xticks([0,1],["Fixed-phase bound","Required by masses"])
    ax.set_xlim(-.6,1.6)
    ax.set_ylim(0,.52)
    ax.set_ylabel("Normalized response difference")
    ax.set_title("Fixed phase on each side of closure",loc="left",weight="bold",pad=12)
    for i,a in enumerate(y):
        ax.text(i,a+(.08 if i else .014),f"{a:.3f}",weight="bold",ha="center")
    ax2=fig.add_axes([.558,.31,.376,.34])
    deg=np.linspace(0,180,361)
    ax2.plot(deg,[minimum_overlap(x*pi/180) for x in deg],lw=2.8,color=blue)
    cap=phase["output_overlap_ceiling"]
    floor=phase["minimum_max_phase_degrees"]
    ax2.axhline(cap,ls="--",color=red)
    ax2.plot([floor,floor],[.735,cap],ls=":",color=red,lw=2)
    ax2.scatter([floor],[cap],s=48,color=red,zorder=4)
    ax2.text(4,cap-.018,"Required ceiling",color=red,size=10)
    ax2.text(floor+5,cap+.015,f"{floor:.1f}°",color=red,weight="bold")
    ax2.set_xlim(0,180)
    ax2.set_ylim(.735,1.02)
    ax2.set_xticks([0,30,60,90,120,150,180])
    ax2.set_title("Allowing phase to vary with filling",loc="left",weight="bold",pad=12)
    ax2.set_xlabel("Maximum permitted phase difference (degrees)",labelpad=9)
    ax2.set_ylabel("Minimum input overlap")
    for a in (ax,ax2):
        a.spines[["top","right","left"]].set_visible(False)
        a.set_axisbelow(True)
        a.grid(axis="y",color="#dde7ef")
        a.tick_params(length=0,pad=7)
    fig.text(.059,.146,"The error bar uses independent mass uncertainties. Both panels assume the Test 02 baseline, the Test 03 scale and a symmetric bounded response.",size=10)
    fig.text(.059,.083,"The phase threshold is a necessary condition at the central masses. Shifting Cd-132 by one reported uncertainty can lower it to 68.9°.",color=gray,size=10)
    fig.savefig(HERE/"exchange.pdf")
    fig.savefig(HERE/"exchange.png",dpi=145)
    plt.close(fig)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot",action="store_true")
    args=parser.parse_args()
    rows,result=run()
    if args.plot:
        plot(result)
    print("Checked",len(rows),"complete neighborhoods. Tin phase condition:",result["phase"])
