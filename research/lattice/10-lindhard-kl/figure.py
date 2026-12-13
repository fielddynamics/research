"""Comparisons from the stored atomic and uniform-gas calculations."""
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter
import numpy as np

def read(path):
    with open(path) as fp:
        return list(csv.DictReader(fp))

def setup(ax):
    ax.grid(axis="y",color="#DEE6EB",lw=.7)
    ax.spines[["left","top","right"]].set_visible(False)
    ax.spines["bottom"].set_color("#B4C5CF")
    ax.tick_params(axis="both",length=0,pad=6)
    ax.set_axisbelow(True)

navy,teal,red,gold="#173654","#007772","#BA4A28","#DC9D32"
plt.rcParams.update({"text.color":navy,"axes.labelcolor":navy,"xtick.color":navy,
                     "ytick.color":navy,"axes.titleweight":"bold","font.size":10,
                     "pdf.fonttype":42})
rows=read("elements.csv")
fig, (ax,bx) = plt.subplots(2,1,figsize=(10,5.6),height_ratios=[1,1.15])
fig.subplots_adjust(left=.095,right=.975,top=.91,bottom=.11,hspace=.56)
x=np.arange(1,84)
values={}
for a in (ax,bx):
    setup(a)
    a.axvspan(54.5,83.5,color="#FCF0E6",zorder=-1)
    a.axhline(0,color="#607C91",lw=.8)
    a.set_xlim(.5,83.5)
    a.set_xticks([1,10,18,26,36,44,54,64,74,83],
                 [f"{i} {rows[i-1]['atom']}" for i in (1,10,18,26,36,44,54,64,74,83)])
for name,label,c,size in [("KL","One pole",red,1.2),("PZ81","PZ81",navy,1.3),("FKL","Forward KL",teal,1.7)]:
    values[name]=np.array([float(t[name+"_error_eV"]) for t in rows])
    ax.plot(x,values[name],label=label,color=c,lw=size)
ax.set_title("First ionization energy relative to NIST",loc="left",pad=13)
ax.set_ylabel("Signed error (eV)")
ax.legend(ncol=3,frameon=False,fontsize=9,loc="lower right",bbox_to_anchor=(1,1.01))
change=abs(values["FKL"])-abs(values["PZ81"])
bx.plot(x,np.cumsum(change),lw=2.2,color=teal)
bx.scatter([54,83],np.cumsum(change)[[53,82]],color=navy,zorder=4,s=24)
bx.set_title("Accumulated difference in absolute error    /    Forward KL minus PZ81",loc="left",pad=10)
bx.set_ylabel("Running sum (eV)")
bx.text(41,1.1,"Xe   +0.081 eV",fontsize=9,fontweight="bold")
bx.text(56,4.25,"Bi   +4.521 eV",fontsize=9,fontweight="bold")
bx.set_xlabel("Nuclear charge",labelpad=7)
for ext in ("pdf","png"):
    fig.savefig("comparison."+ext,dpi=170)
print(np.cumsum(change)[[53,82]])
plt.close(fig)
