"""Rebuild the two tin contrasts from nine masses and check the ordering bound."""
import argparse
import csv
import json
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "test-03-shell-occupancy"
C = 17 * 0.51099895069 / 4


def plot(rows, floor):
    import matplotlib.pyplot as plt
    ink, gray, blue, orange = "#132f45", "#466075", "#42619d", "#b34c23"
    plt.rcParams.update({"font.size":11, "text.color":ink,"pdf.fonttype":42})
    fig = plt.figure(figsize=(11.5,6.3))
    fig.text(.07,.923,"NUCLEAR SHELL LAB     /     TEST 06      •      N = 82",color=gray,weight="bold")
    fig.text(.068,.823,"Tin-132 has a larger excess gap on the cadmium side",size=19,weight="bold")
    fig.text(.07,.753,"Gap above each neighbor after subtracting the Test 02 baseline, in MeV",color=gray)
    ax = fig.add_axes([.22,.285,.70,.36])
    for y,row in zip([1,0],rows):
        ax.plot(row[1:3],[y,y],lw=2,color="#9db0bc")
        for j,(c,shape,label) in enumerate([(blue,"o","Required by AME2020"),(orange,"D","Shared model")]):
            x = row[j+1]
            ax.scatter(x,y,color=c,s=95,marker=shape,zorder=3,label=label if y==1 else None)
            ax.text(x,y+.17 if j==0 else y-.21,f"{x:.3f}",ha="center",va="center",color=c,weight="bold")
    ax.set_yticks([1,0],["Cd-130 to Sn-132","Te-134 to Sn-132"])
    ax.set_xlim(.9,2.22)
    ax.set_ylim(-.42,1.42)
    ax.grid(axis="x",color="#e4ebee")
    ax.tick_params(length=0,pad=10,colors=gray)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.legend(frameon=False,loc="lower center",bbox_to_anchor=(.5,1.0),ncol=2)
    fig.text(.07,.125,f"Any interaction that vanishes at closure and rises with proton load has a minimum two-side error of {floor:.3f} MeV.",size=11)
    fig.text(.07,.065,"This bound holds for the fixed baseline and shell loads. The plotted values are residuals of gap differences.",color=gray,size=10)
    fig.savefig(HERE/"tin-132.pdf")
    fig.savefig(HERE/"tin-132.png",dpi=145)
    plt.close(fig)


def main(draw):
    with (SOURCE/"fill-masses.csv").open() as fp:
        mass = {(int(r["Z"]),int(r["N"])):r for r in csv.DictReader(fp)}
    def gap(z,key):
        b = [float(mass[z,n][key+"_MeV"]) for n in (80,82,84)]
        return 2*b[1]-b[0]-b[2]
    def excess(z,key):
        return gap(50,key)-gap(z,key)
    expected = json.loads((SOURCE/"shell-fill.json").read_text())["tin"]
    rows = []
    for j,(z,u) in enumerate([(48,Fraction(10,11)),(52,Fraction(15,16))]):
        name = mass[z,82]["isotope"]
        measured = excess(z,"AME2020")
        previous = excess(z,"previous")
        required = measured-previous
        gain = C*sum(u*v/(u+v) for v in [Fraction(15,16),Fraction(21,22)])
        assert abs(excess(z,"coupled")-previous-gain) < 1e-9
        assert abs(required-expected["required"][j]) < 1e-9
        assert abs(gain-expected["predicted"][j]) < 1e-9
        rows.append([name,required,gain,measured,previous,float(u)])
    left,right = rows
    assert left[5]<right[5] and left[1]>right[1] and left[2]<right[2]
    floor = (left[1]-right[1])/2
    assert abs(floor-expected["monotone_MAE_floor"]) < 1e-9
    with (HERE/"tin-132.csv").open("w",newline="") as fp:
        writer = csv.writer(fp,lineterminator="\n")
        writer.writerow(["neighbor","required_MeV","shared_MeV","AME_gap_difference_MeV",
                         "baseline_gap_difference_MeV","proton_load"])
        for name,*values in rows:
            writer.writerow([name]+[f"{v:.9f}" for v in values])
    if draw:
        plot(rows,floor)
    print(f"Both sides verified. Conditional MAE floor {floor:.9f} MeV.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot",action="store_true")
    main(parser.parse_args().plot)
