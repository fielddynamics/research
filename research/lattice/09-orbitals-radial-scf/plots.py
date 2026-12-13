"""Figures from the stored predictions, reference tables and exact node sets."""
from itertools import product, permutations
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import numpy as np
from score import read
from radial import MODELS

ink,teal,rust,grey,paper="#123450","#006F75","#BF4A27","#59738A","#E7EFF3"
plt.rcParams.update({"font.size":10,"text.color":ink,"axes.labelcolor":ink,"axes.titlecolor":ink,
                     "axes.titleweight":"bold","xtick.color":grey,"ytick.color":grey,
                     "pdf.fonttype":42,"axes.titlepad":10})


def save(fig,name):
    fig.savefig(name+'.pdf',facecolor="white")
    fig.savefig(name+'.png',dpi=180,facecolor="white")
    plt.close(fig)


def angular_plot():
    # Project sampled unit vectors onto the visible and far hemispheres.
    axes = np.vstack((np.eye(3),-np.eye(3)))
    corners = np.array(list(product((-1.,1.),repeat=3)))/np.sqrt(3)
    mid = np.array([p for p in product((0.,1.,-1.),repeat=3) if p.count(0)==1])/np.sqrt(2)
    a,b = np.sqrt((1+np.array([-1,1])/np.sqrt(3))/2)
    tilted = np.array(sorted(set(p for i,j in product((-1,1),repeat=2)
                                    for p in permutations((0.,i*a,j*b)))))
    sets=[np.vstack((axes,corners)),np.vstack((axes,corners,mid)),np.vstack((axes,corners,tilted))]
    az,el = np.radians([27,21])
    u=np.array([-np.sin(az),np.cos(az),0])
    v=np.array([-np.cos(az)*np.sin(el),-np.sin(az)*np.sin(el),np.cos(el)])
    rot=np.vstack([u,v,np.cross(u,v)])
    fig,axs=plt.subplots(1,3,figsize=(10,3.30))
    fig.subplots_adjust(left=.015,right=.985,top=.84,bottom=.12,wspace=.01)
    for k,(ax,pts) in enumerate(zip(axs,sets)):
        ax.set_aspect('equal')
        ax.add_patch(plt.Circle((0,0),1,ec='#b6c9d0',fc='#fafcfd',lw=.9))
        th=np.linspace(0,2*np.pi,241)
        for j in range(3):
            circle=np.roll(np.vstack([np.cos(th),np.sin(th),np.zeros_like(th)]),j,axis=0)
            ax.plot(*(rot@circle)[:2],color='#cad9df',lw=.75)
        x,y,z=pts.T
        vals=x*(y*y-z*z)
        projected=pts@rot.T
        for i in np.argsort(projected[:,2]):
            h,vv,w=projected[i]
            ax.scatter(h,vv,s=39+110*abs(vals[i]),alpha=.45 if w<0 else 1,
                       color=grey if abs(vals[i])<1e-9 else (teal if vals[i]>0 else rust),
                       edgecolor="white",lw=.75,zorder=3)
        ax.set(xlim=(-1.1,1.1),ylim=(-1.1,1.1))
        ax.set_title(["14 directions","26 directions","38 directions"][k],pad=5)
        ax.text(0,-1.23,["All samples vanish","Full s–f basis","Exact quartic d splitting"][k],
                ha="center",va="top",fontsize=10.5)
        ax.axis("off")
    save(fig,'directions')


def benchmark():
    data=read("results.csv")
    groups={m:[r for r in data if r["model"]==m] for m in MODELS}
    ref=np.array([float(r['reference_eV']) for r in groups['X']])
    fig,ax=plt.subplots(2,1,figsize=(10.2,4.9),sharex=True,gridspec_kw={"height_ratios":[1.85,1]})
    fig.subplots_adjust(top=.88,bottom=.12,hspace=.145,right=.98,left=.08)
    z=np.arange(1,84)
    for a in ax:
        a.grid(axis="y",color=paper)
        a.set_axisbelow(True)
        a.spines[:].set_visible(False)
        a.tick_params(length=0,pad=6)
        a.set_xlim(.5,83.5)
        for val in [2,10,18,36,54]:
            a.axvline(val+.5,lw=.8,color=paper)
    ax[0].plot(z,ref,'o-',color=ink,ms=3.2,lw=1.2,label="NIST ASD",zorder=4)
    ax[1].axhline(0,color=ink,lw=.8)
    for m,c,n in [("KL",rust,"KL hypothesis"),("PZ81",teal,"Perdew–Zunger")]:
        e=np.array([float(r["IE_eV"]) for r in groups[m]])
        ax[0].plot(z,e,lw=1.5,c=c,label=n)
        ax[1].plot(z,e-ref,marker="o",ms=2.4,lw=1.2,c=c)
    ax[0].set_title("First ionization energy",loc="left")
    ax[0].legend(loc="lower right",bbox_to_anchor=(1,1),frameon=False,ncols=3,fontsize=9)
    ax[0].set(ylabel="Energy (eV)",ylim=(2,26))
    ax[1].set(ylabel="Error (eV)",ylim=(-2.2,1.75),xlabel="Nuclear charge Z",
              xticks=[1,10,18,24,29,36,44,54,58,64,70,78,83],yticks=[-2,-1,0,1])
    save(fig,"ionization")
    fig,ax=plt.subplots(figsize=(10.2,2.18))
    fig.subplots_adjust(left=.19,right=.985,bottom=.23,top=.77)
    ex=np.array([[int(r['hit']) for r in groups[m] if int(r['exception'])] for m in MODELS])
    ax.imshow(ex,aspect='auto',cmap=ListedColormap(['#F6DFD4','#D5EFEB']))
    for i in range(3):
        for j in range(13):
            ax.text(j,i,"hit" if ex[i,j] else "miss",color=teal if ex[i,j] else rust,
                    va='center',ha='center',fontsize=9,weight='bold')
    ax.set(yticks=range(3),yticklabels=["Exchange only","Perdew–Zunger","KL hypothesis"],
           xticks=range(13),xticklabels=[r['atom'] for r in groups['X'] if int(r['exception'])])
    ax.set_xticks(np.arange(0.5,13,1),minor=True)
    ax.set_yticks([.5,1.5],minor=True)
    ax.grid(which='minor',color='white',linewidth=2)
    ax.tick_params(which="both",length=0,pad=7)
    ax.spines[:].set_visible(False)
    ax.set_title("The 13 exceptions to Madelung filling",loc="left")
    save(fig,"exceptions")


if __name__=="__main__":
    angular_plot()
    benchmark()
