"""Rebuild the one-page figure from verify.py output in this directory."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np

root = Path(__file__).resolve().parent
d = np.genfromtxt(root/"history.csv", names=True, delimiter=",")
with (root/"trials.csv").open() as f:
    cases = {r["case"]:float(r["hidden_final"])*100 for r in csv.DictReader(f)}

ink, muted, blue, teal, light = "#132b43","#466078","#4566c2","#007765","#e5f2f0"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"text.color":ink,
                     "axes.labelcolor":muted,"xtick.color":muted,"ytick.color":muted,
                     "pdf.fonttype":42})
fig = plt.figure(figsize=(10,11.5),facecolor="white")
def label(x,y,s,size=11,c=ink,w="normal",**kw):
    fig.text(x,y,s,fontsize=size,color=c,weight=w,va="center",**kw)

label(.073,.955,"FIELD DYNAMICS     /     FLYWHEEL CLOSURE                                     MODEL STUDY     01",10,teal,"bold")
label(.07,.90,"Can a winding stay in TetB?",28,ink,"bold")
label(.073,.853,"A directional Field Origin can load hidden modes in this trial. Inversion symmetry",12)
label(.073,.830,"then forces TetA and TetB to share them equally when the host starts empty.",12)

t=d["time"]
def graph(x, title, sub, total, b, q, top, ticks):
    label(x,.771,title,13,ink,"bold")
    label(x,.746,sub,9.6,muted)
    ax=fig.add_axes([x+.042,.531,.355,.174])
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.grid(axis="y",color="#dee7ec",lw=.8)
    ax.set_axisbelow(True)
    ax.fill_between(t,0,top,where=abs(d[q])<2,color=light,linewidth=0,zorder=-1)
    ax.plot(t,100*d[total],color=teal,lw=2.3)
    ax.plot(t,100*d[b],color=blue,lw=1.7,ls=(0,(4,2)))
    ax.set(xlim=(0,22),xticks=[0,5,10,15,20],ylim=(-top*.015,top),yticks=ticks)
    ax.tick_params(length=0,pad=5,labelsize=9)
    ax.set_xlabel("Dimensionless time",fontsize=9)
    ax.yaxis.set_major_formatter(lambda v,_:f"{v:g}%")
graph(.073,"A   /   Origin link only","Three polar coordinates connect the cells.","polar_hidden","polar_B","polar_q",.28,[0,.08,.16,.24])
graph(.544,"B   /   Three filtered contacts","A direct path enters the host on its TetB side.","guest_only_three","guest_only_B","guest_only_q",2.4,[0,.6,1.2,1.8,2.4])
for x,c,txt,ls in [(.078,teal,"Both chambers",'-'),(.318,blue,"TetB alone",'--')]:
    fig.add_artist(plt.Line2D([x,x+.038],[.454,.454],transform=fig.transFigure,color=c,lw=2.2,ls=ls))
    label(x+.048,.454,txt,10)
fig.add_artist(Rectangle((.526,.447),.027,.014,facecolor=light,transform=fig.transFigure))
label(.565,.454,"Strong overlap  |q| < 2",10)
label(.075,.418,"Both plots show hidden squared norm as a percentage of one initial guest. Their vertical scales differ.",9.8,muted)
label(.073,.362,"What reaches the hidden modes?",16,ink,"bold")
label(.075,.330,"Initially empty host   /   Final time 22   /   Resolved response unless specified",10,muted)
rows = [("Origin link, scalar only","empty host scalar O"),("Polar link, global gain","empty host polar O scalar gain"),
        ("Polar link, resolved gain","empty host polar O"),("One filtered contact","empty host"),
        ("Two active contacts","empty host 12"),("Three active contacts","empty host 123"),
        ("All four contacts","empty host 0123")]
for i,(name,key) in enumerate(rows):
    y=.296-i*.0275
    v=cases[key]
    label(.076,y,name,10)
    fig.add_artist(Rectangle((.378,y-.005),.436,.010,facecolor="#eff3f6",transform=fig.transFigure))
    fig.add_artist(Rectangle((.378,y-.005),.436*v/2,.010,facecolor=teal,transform=fig.transFigure))
    label(.927,y,f"{v:.4f}%" if v>1.e-10 else "0",10,ink,"bold",ha="right")
fig.add_artist(plt.Line2D([.075,.927],[.101,.101],transform=fig.transFigure,color="#ccd9e2"))
label(.075,.075,"The fourth contact is silent for this winding. Each active contact has the same strength.",9.7,muted)
label(.075,.050,"These are dimensionless mode populations. The model supplies no binding energy or irreversible capture.",9.7,muted)
for fmt in ("pdf","png"):
    fig.savefig(root/("conversion."+fmt),dpi=175)
