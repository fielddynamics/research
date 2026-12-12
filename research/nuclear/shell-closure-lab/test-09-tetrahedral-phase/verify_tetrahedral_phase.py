"""Test 09. Derive the rotations, then score the predeclared occupation rule."""
import argparse
import csv
from itertools import permutations, product
import json
from math import acos, cos, degrees, pi, sqrt
from pathlib import Path
from statistics import mean
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path.insert(0,str(LAB/"test-07-particle-hole"))
import verify_direction as earlier

C = earlier.C
T = 2*pi/3
RULES = ["shell_turn","reverse","offset_one","offset_two","locked","constant",
         "directional","zero","smooth"]
REFS = ["liquid_contact","FRDM2012","HFB14"]


def save(name, rows):
    with (HERE/name).open("w",newline="") as fp:
        out = csv.DictWriter(fp,fieldnames=list(rows[0]),lineterminator="\n")
        out.writeheader()
        for r in rows:
            out.writerow({k:f"{v:.10f}" if isinstance(v,float) else v for k,v in r.items()})


def geometry():
    signs = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)
    normal = signs/sqrt(3)
    u = signs*np.array([1,-1,0])/sqrt(2)
    h = (u+1j*np.cross(normal,u))/sqrt(2)
    gram = h.conj()@h.T
    P = np.eye(4)-np.ones((4,4))/4
    np.testing.assert_allclose(normal@normal.T,4*P/3,atol=1e-13)
    np.testing.assert_allclose(gram,4*P/3,atol=1e-13)
    np.testing.assert_allclose(P@P,P,atol=1e-13)
    # Every even vertex permutation gives a proper rotation R taking n_i to n_perm(i).
    rows,orbits = [],set()
    counts = {0:0,120:0,-120:0}
    for p in permutations(range(4)):
        rot = .75*normal[list(p)].T@normal
        if np.linalg.det(rot)<0:
            continue
        np.testing.assert_allclose(normal@rot.T,normal[list(p)],atol=1e-13)
        phase = np.vdot(h[p[0]],rot@h[0])
        np.testing.assert_allclose(h@rot.T,phase*h[list(p)],atol=1e-13)
        assert abs(phase**3-1)<1e-12
        angle = int(round(degrees(np.angle(phase))))
        counts[angle]+=1
        orbits.add((p[0],p[1]))
        rows.append(dict(permutation="".join(map(str,p)),
                         spatial_deg=round(degrees(acos(np.clip((rot.trace()-1)/2,-1,1)))),
                         circular_phase_deg=angle))
    assert len(orbits)==12 and set(counts.values())=={4}
    save("rotations.csv",rows)
    return h,dict(axis_angle_deg=degrees(acos(-1/3)),characters=counts,
                  directed_edges=len(orbits),gram_error=float(abs(gram-4*P/3).max()))


def species(count):
    f,u = earlier.shell(count)
    j = next(i for i,r in enumerate(earlier.ENDS[1:]) if count<=2*r)
    return float(f),float(u),j


def state(f,angle):
    return np.array([sqrt(1-f),sqrt(f)*np.exp(1j*angle)])


def response(z,n,h):
    f,u,j = species(z)
    g,v,k = species(n)
    scale = C*earlier.harmonic(u,v)
    base = earlier.interaction(z,n)
    gains = {m:base[m] for m in ["constant","directional","zero"]}
    for m,s,t in [("shell_turn",1,0),("reverse",-1,0),("offset_one",1,1),
                  ("offset_two",1,2),("locked",0,0)]:
        a,b = T*(s*j+t),T*(s*k+t)
        signal = np.kron(state(f,a),state(g,b))@h
        direct = .75*np.vdot(signal,signal).real
        w = 1-(.5+sqrt(f*(1-f))*cos(a))*(.5+sqrt(g*(1-g))*cos(b))
        assert -1e-12<=w<=1+1e-12 and abs(direct-w)<1e-12
        gains[m] = scale*w
    assert abs(gains["shell_turn"]-gains["reverse"])<1e-12
    return gains


def table(h):
    smooth = {(int(r["Z"]),int(r["N"])):float(r["smooth_MeV"])
              for r in earlier.read(LAB/"test-02-shared-gates"/"shared-masses.csv")}
    table = earlier.build()
    for (z,n),row in table.items():
        for name,x in response(z,n,h).items():
            if name in row:
                assert abs(row[name]-row["zero"]-x)<1e-9
            row[name] = row["zero"]+x
        row["smooth"] = smooth[z,n]
    return table


def evaluate(data):
    rows = []
    for old in earlier.read(LAB/"test-07-particle-hole"/"comparisons.csv"):
        test = old["test"]
        z,n = int(old["Z"]),int(old["N"])
        points = {(z+i,n+j):w for i,j,w in earlier.STENCILS[test]}
        clean = all(i!=j for i,j in points) and not earlier.TIN.intersection(points)
        row = dict(test=test,isotope=old["isotope"],Z=z,N=n,transfer=int(clean),
                   matched=int(old["matched"]))
        for name in ["observed"]+RULES:
            row[name] = sum(w*data[key][name] for key,w in points.items())
            if name in old:
                assert abs(row[name]-float(old[name]))<1e-8
        for name in REFS:
            row[name] = float(old[name]) if old[name] else None
        rows.append(row)
    assert len(rows)==1551
    save("differences.csv",rows)
    results = {}
    for test in earlier.STENCILS:
        sel = [r for r in rows if r["test"]==test]
        clean = [r for r in sel if r["transfer"]]
        d = {}
        for name,sample in [("all",sel),("transfer",clean)]:
            d[name] = earlier.errors(sample,RULES+REFS[:1])
            d[name+"_matched"] = earlier.errors([r for r in sample if r["matched"]],RULES+REFS)
        results[test] = d
    assert results["change"]["transfer"]["count"]==415
    return results


def corners(data):
    rows,scores = [],{}
    for old in earlier.read(LAB/"test-07-particle-hole"/"closure-rectangles.csv"):
        z,n,i,j = [int(old[k]) for k in ["Z","N","proton_step","neutron_step"]]
        if j==0:
            continue
        def rect(m):
            return data[z+i,n+j][m]-data[z+i,n][m]-data[z,n+j][m]+data[z,n][m]
        row = dict(Z=z,N=n,dZ=i,dN=j,scale=rect("full")-rect("baseline"))
        for m in ["observed"]+RULES:
            row[m] = rect(m)-rect("baseline")
            if m in old:
                assert abs(row[m]-float(old[m]))<1e-8
        rows.append(row)
    assert len(rows)==20
    for z,n in sorted({(r["Z"],r["N"]) for r in rows}):
        sel = [r for r in rows if (r["Z"],r["N"])==(z,n)]
        scores[f"{z}-{n}"] = earlier.errors(sel,RULES)
    save("corners.csv",rows)
    return scores,[r for r in rows if (r["Z"],r["N"])==(50,82)]


def min_overlap(theta):
    pairs = [(10/11,15/16),(1/22,1/16)]
    overlap = 1.
    for f,g in pairs:
        a,b = sqrt(f*g),sqrt((1-f)*(1-g))
        overlap *= sqrt(a*a+b*b+2*a*b*cos(theta))
    return overlap


def diagnostics(tin):
    mass = {(int(r["Z"]),int(r["N"])):float(r["sigma_keV"])/1000 for r in
            earlier.read(LAB/"data"/"ame2020-tin-uncertainties.csv")}
    # Signs for a binding rectangle as a linear combination of atomic mass excesses.
    def coeff(i,j):
        return {(50+i,82+j):-1,(50,82): -1,(50+i,82):1,(50,82+j):1}
    def uncert(c):
        terms = [c[k]*mass[k] for k in sorted(c)]
        return dict(sigma_independent=sqrt(sum(x*x for x in terms)),
                    sigma_upper=sum(map(abs,terms)))
    cells = {(r["dZ"],r["dN"]):r for r in tin}
    W = {ij:r["observed"]/r["scale"] for ij,r in cells.items()}
    a,b = W[-2,2],W[2,-2]
    sigma = mass[48,84]/cells[-2,2]["scale"]
    angles = []
    for shift in (-1,0,1):
        x = a-shift*sigma
        ceiling = sqrt(x*b)+sqrt((1-x)*(1-b)) if 0<=x<=1 else None
        for angle in [acos(-1/3),T]:
            lower = min_overlap(angle)
            angles.append(dict(Cd132_shift_sigma=shift,phase_deg=degrees(angle),
                        required_A=x,ceiling=ceiling,minimum_overlap=lower,
                        passes_necessary_check=ceiling is not None and lower<=ceiling))
    fL,fR = 10/11,1/16
    low = .5-sqrt(fL*(1-fL))
    high = .5+sqrt(fR*(1-fR))
    rho = low/high
    # For t in [0,1] the same ratio bound holds for weights st and 1-st.
    for s,r,t in product([low,1-low],[1-high,high],[0,1]):
        assert s*t+1e-12>=rho*r*t and 1-s*t+1e-12>=rho*(1-r*t)
    out = {}
    for j in [-2,2]:
        L,R = cells[-2,j],cells[2,j]
        x,y = W[-2,j],W[2,j]
        deficit = rho*(1-y)-(1-x)
        c1,c2 = coeff(-2,j),coeff(2,j)
        c = {k:c1.get(k,0)/L["scale"]-rho*c2.get(k,0)/R["scale"]
             for k in sorted(mass)}
        out[str(82+j)] = dict(left=x,right=y,max_left_given_right=1-rho*(1-y),
                             excess=deficit,**uncert(c),Cd132_plus_sigma=deficit+c[48,84]*mass[48,84],
                             Cd132_minus_sigma=deficit-c[48,84]*mass[48,84],
                             minimum_absolute_error_sum_MeV=max(0.,deficit)*min(L["scale"],R["scale"]/rho))
    return dict(rho=rho,columns=out,phase_check=angles,
                individual={str(k):uncert(coeff(*k)) for k in cells})


def run():
    h,geo = geometry()
    data = table(h)
    results = evaluate(data)
    tests,tin = corners(data)
    c = tests["50-82"]["MAE_MeV"]
    t = results["change"]["transfer"]["MAE_MeV"]
    verdict = dict(tin=c["shell_turn"]<min(c["constant"],c["directional"]),
                   transfer=t["shell_turn"]<min(t[k] for k in ["zero","locked","constant","directional"]))
    result = dict(geometry=geo,comparisons=results,closures=tests,bounds=diagnostics(tin),criteria=verdict)
    (HERE/"results.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    return result,tin


def plot(result,tin):
    import matplotlib.pyplot as plt
    ink,gray,blue,teal,red="#132f45","#496072","#42619d","#08776f","#b34c23"
    plt.rcParams.update({"font.size":10,"text.color":ink,"axes.labelcolor":gray,
                         "xtick.color":gray,"ytick.color":gray,"pdf.fonttype":42})
    fig=plt.figure(figsize=(12,7.6))
    fig.text(.06,.93,"NUCLEAR SHELL LAB    /    TEST 09     •     AME2020",color=teal,weight="bold")
    fig.text(.058,.85,"A third-turn phase passes one check but misses the masses",size=19,weight="bold")
    fig.text(.06,.79,"109.47° is the angle between tetrahedral axes. A rotation cycling three vertices produces a circular phase of ±120°.",size=11)
    ax=fig.add_axes([.098,.29,.38,.366])
    x=np.arange(4)
    for j,(key,title,col) in enumerate([("observed","Required",blue),("shell_turn","Third-turn rule",teal)]):
        y=[r[key] for r in tin]
        centers=x+(j-.5)*.38
        ax.bar(centers,y,width=.358,label=title,color=col)
        for pos,value in zip(centers,y):
            ax.text(pos,value+.025,f"{value:.3f}",ha="center",size=8.6,color=col,weight="bold")
    ax.set_xticks(x,["Cd, N=80","Cd, N=84","Te, N=80","Te, N=84"])
    ax.set_title("Tin-132 • four mass differences",loc="left",weight="bold",pad=13)
    ax.set_ylabel("Residual (MeV)")
    ax.set_ylim(0,1.31)
    ax.legend(loc="upper center",ncol=2,frameon=False)
    b=fig.add_axes([.61,.29,.325,.366])
    for j,k in enumerate(["80","84"]):
        d=result["bounds"]["columns"][k]
        border=d["max_left_given_right"]
        b.plot([0,border],[j,j],lw=10,color="#bde1dd",solid_capstyle="butt")
        b.plot([border,border],[j-.10,j+.1],lw=2,color=teal)
        b.errorbar(d["left"],j,xerr=d["sigma_independent"],color=red,capsize=5,fmt="o")
        b.text(border,j-.18,f"Limit {border:.3f}",ha="center",color=teal,weight="bold")
        b.text(d["left"],j+.17,f"Required {d['left']:.3f}",ha="center",color=red,weight="bold")
    b.set_yticks([0,1],["N = 80","N = 84"])
    b.set_xlim(.69,1.112)
    b.set_ylim(-.46,1.52)
    b.set_title("Any phases • symmetric tetrahedral response",loc="left",size=10.6,weight="bold",pad=13)
    b.set_xlabel("Normalized cadmium-side response",labelpad=9)
    for axis in [ax,b]:
        axis.spines[["top","left","right"]].set_visible(False)
        axis.tick_params(length=0,pad=7)
        axis.set_axisbelow(True)
        axis.grid(axis="y" if axis==ax else "x",color="#e4e9ef")
    fig.text(.06,.15,"Each limit uses the tellurium-side central value at the same neutron count. Bars show the independent-mass uncertainty of the excess.",size=9.6)
    fig.text(.06,.093,"The N = 80 check excludes cadmium-132. Both checks assume the Test 02 baseline, the same shared scale and separate input amplitudes.",size=9.6,color=gray)
    fig.savefig(HERE/"tetrahedral-phase.pdf")
    fig.savefig(HERE/"tetrahedral-phase.png",dpi=145)
    plt.close(fig)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot",action="store_true")
    result,tin=run()
    if parser.parse_args().plot:
        plot(result,tin)
    print("Empirical criteria:",result["criteria"])
