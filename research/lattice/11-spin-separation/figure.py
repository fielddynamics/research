"""Visualize the signed spin contrast and the comparison to NIST."""
from separate import read, np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
navy,teal,red="#183752","#006F70","#BB4D24"
plt.rcParams.update({"font.size":10,"axes.labelcolor":navy,"text.color":navy,
                     "xtick.color":navy,"ytick.color":navy,"pdf.fonttype":42})
a=read("pairs.csv")
fig,(p,q)=plt.subplots(2,1,figsize=(10,5.5),gridspec_kw={"height_ratios":[1.4,1]})
fig.subplots_adjust(hspace=.58,left=.115,right=.973,top=.905,bottom=.09)
for ax in [p,q]:
    ax.spines[["top","left","right"]].set_visible(False)
    ax.spines["bottom"].set_color("#B2C5CA")
    ax.grid(axis="y",color="#DFE5E7")
    ax.tick_params(length=0,pad=6)
    ax.set_axisbelow(True)
p.set_title("Effect of changing the spin term on each one-electron removal",fontweight="bold",pad=15,loc="left")
p.axhline(0,color=navy,lw=1)
for sign,c,title in [(-1,teal,"One fewer unpaired electron"),(1,red,"One more unpaired electron")]:
    sub=[t for t in a if int(t["delta_unpaired"])==sign]
    p.scatter([int(t["Z"]) for t in sub],[float(t["spin_mean_eV"]) for t in sub],color=c,
              edgecolor="white",lw=.4,s=24,alpha=.87)
    p.text(2,.331 if sign<0 else -.375,title+"  /  "+str(len(sub)),color=c,fontsize=9,fontweight="bold")
p.set_xticks([1,10,18,26,36,44,54,64,74,83],
             ["1 H","10 Ne","18 Ar","26 Fe","36 Kr","44 Ru","54 Xe","64 Gd","74 W","83 Bi"])
p.set_ylim(-.435,.43)
p.set_xlim(0,84)
p.set_ylabel("Spin contrast (eV)")
s=read('elements.csv')
q.set_title("First-ionization error against NIST",fontweight="bold",pad=11,loc="left")
for i,(m,c,lab) in enumerate([("PP",navy,"PZ81"),("FP",teal,"Forward baseline + PZ81 spin"),("FF",red,"Forward KL")]):
    e=np.array([abs(float(t[m+"_err_eV"])) for t in s])
    x=np.arange(3)+(i-1)*.25
    bars=q.bar(x,[e[:54].mean(),e[54:].mean(),e.mean()],width=.222,color=c,label=lab)
    q.bar_label(bars,fmt="%.3f",fontsize=8,padding=2)
q.legend(ncol=3,frameon=False,loc="upper right",bbox_to_anchor=(1.02,1.35),fontsize=8.5)
q.set_xticks([0,1,2],["H to Xe","Cs to Bi","All 83 atoms"])
q.set_ylim(0,.66)
q.set_ylabel("Mean absolute\nerror (eV)")
for suffix in ("png","pdf"):
    fig.savefig("spin."+suffix,dpi=175)
