"""Single field. Five snapshots of the original cube graph and conditional port map."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.backends.backend_pdf import PdfPages
from itertools import combinations
from theorem import ROOT,F,S,edges,e,sp,read

ink='#152c44'
muted='#4b6378'
teal='#00786c'
rust='#b84d2b'
blue='#405fb5'
grey='#d6e0e9'
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42,'text.color':ink,
                     'xtick.color':muted,'ytick.color':muted,'axes.labelcolor':muted})
def page(n,title,sub):
    global fig
    fig=plt.figure(figsize=(10,11.5))
    txt(.069,.948,'FIELD DYNAMICS    /    OCTAHEDRAL CORE                                       EXCHANGE     0'+str(n),10,teal,True)
    txt(.066,.89,title,26,ink,True)
    txt(.069,.845,sub,11.3)
def txt(x,y,s,size=11,c=ink,b=False):
    fig.text(x,y,s,fontsize=size,color=c,weight='bold' if b else 'normal',va='center')
def setup(x,y,w,r):
    a=fig.add_axes([x-w/2,y-w/2/1.15,w,w/1.15])
    a.set(xlim=(-r,r),ylim=(-r,r),aspect='equal')
    a.set_axis_off()
    return a
def line(a,v,w,col,l,alpha=1):
    a.plot(*np.array([v[:2],w[:2]]).T,color=col,lw=l,alpha=alpha,solid_capstyle='round')
az,el=np.deg2rad([33,22])
rot=np.array([[-np.sin(az),np.cos(az),0],
    [-np.sin(el)*np.cos(az),-np.sin(el)*np.sin(az),np.cos(el)],
    [np.cos(el)*np.cos(az),np.cos(el)*np.sin(az),np.sin(el)]])
f,s=[np.array([list(v) for v in a],float)@rot.T for a in (F,S)]
allcorners=np.vstack([s,-s])
def snapshot(x,y,p):
    a=setup(x,y,.265,1.75)
    for v,w in combinations(allcorners,2):
        if abs(np.linalg.norm(v-w)-2)<1.e-8:
            line(a,v,w,'#c2cfdb',1.0)
    for family,col,value in [(s,teal,1-p),(-s,rust,p)]:
        for v,w in combinations(family,2):line(a,v,w,col,.7+value,.14+.6*value)
        a.scatter(*family[:,:2].T,s=37+75*value,c=col if value else 'white',edgecolor=col,lw=1,zorder=4)
    for v in allcorners:
        a.add_patch(Polygon(f[f@v>.99,:2],facecolor='#dbe2ff',alpha=.45))
    for i,j in edges.values():line(a,f[i],f[j],blue,1.15,.95)
    a.scatter(*f[:4,:2].T,s=30,c=blue,zorder=5)
    a.scatter(0,0,c=ink,marker='+',s=55,zorder=6)

def chart(rect):
    ax=fig.add_axes(rect)
    for spine in ax.spines.values():spine.set_visible(False)
    ax.tick_params(length=0,pad=7)
    ax.grid(axis='y',color=grey,lw=.75)
    ax.set_axisbelow(True)
    return ax
def first_page():
    page(1,'A complete exchange with no pulse','One 15-site field. The Hamiltonian stays fixed. A prepared winding moves between the two corner families.')
    for x,p,title,sub in [(.195,0,'TetA loaded','2/3    •    1/3    •    0'),(.50,.5,'Equal sharing','1/3    •    1/3    •    1/3'),(.805,1,'TetB loaded','0    •    1/3    •    2/3')]:
        snapshot(x,.68,p)
        fig.text(x,.797,title,ha='center',fontsize=12,weight='bold')
        fig.text(x,.55,sub,ha='center',fontsize=11)
    for x,c,t in [(.16,teal,'TetA corners'),(.405,blue,'Octahedral core'),(.675,rust,'TetB corners')]:
        txt(x,.506,'●',13,c)
        txt(x+.025,.506,t,10)
    txt(.069,.447,'Where the squared amplitude sits',15,ink,True)
    data=np.genfromtxt(ROOT/'cycle.csv',delimiter=',',names=True)
    ax=chart([.124,.223,.78,.183])
    for key,c in [('TetA_share',teal),('TetB_share',rust),('core_share',blue)]:
        ax.plot(data['time'],data[key],lw=2.1,color=c,ls='--' if c==blue else '-')
    ax.set(xlim=(0,np.pi),ylim=(-.018,.71),yticks=[0,1/3,2/3],yticklabels=['0','1/3','2/3'],
        xticks=np.arange(5)*np.pi/4,xticklabels=['0','π/4','π/2','3π/4','π'],xlabel='Dimensionless time')
    txt(.069,.137,'At π/4 the two corner families differ in phase by a quarter-turn. At π/2 the corner transfer is',10.7)
    txt(.069,.115,'complete. At π the initial state returns. The Field Origin has zero amplitude throughout.',10.7)
    txt(.069,.064,'The core circulates throughout. The signed corner pattern reverses while the total winding flux stays fixed.',10,muted)
    return fig

def second_page():
    page(2,'Four modes can span eight contacts','This page tests an additional coupling between the core and twelve probes. The coupling is a hypothesis.')
    q=read(e[0]+sp.I*e[1])
    for x,p,title in [(.195,0,'Initial quartet'),(.50,.5,'Shared midpoint'),(.805,1,'Inverse quartet')]:
        a=setup(x,.684,.24,1.12)
        for k,(i,j) in sorted(edges.items(),key=lambda it:sum(f[idx,2] for idx in it[1])):
            wt=1-p if q[k]>0 else (p if q[k]<0 else 0)
            col=(teal if q[k]>0 else rust) if wt else '#ccd7e1'
            line(a,f[i],f[j],'white',6)
            line(a,f[i],f[j],col,1.3+3.2*wt)
        a.scatter(*f[:,:2].T,s=26,c=ink,zorder=4)
        fig.text(x,.797,title,ha='center',fontsize=12,weight='bold')
        fig.text(x,.558,'8 responding contacts' if p==.5 else '4 responding contacts',ha='center',fontsize=10)
    txt(.069,.495,'How the twelve inputs reach four outputs',15,ink,True)
    txt(.069,.46,'Each row is one output. Colour shows squared coupling, with white for zero.',10.8,muted)
    from experiment import gate,base,start
    from scipy.linalg import expm
    for x,time in [(.195,0),(.5,np.pi/4),(.805,np.pi/2)]:
        ax=fig.add_axes([x-.128,.322,.256,.101])
        M=abs(gate(expm(-1j*base*time)@start))**2
        ax.imshow(M,cmap='Blues',vmin=0,vmax=1,interpolation='none',aspect='auto')
        ax.set_xticks(np.arange(-.5,12),minor=True)
        ax.set_yticks(np.arange(-.5,4),minor=True)
        ax.grid(which='minor',color='#c3d3de',lw=.6)
        ax.set_xticks([]);ax.set_yticks([])
        ax.tick_params(which='both',length=0)
        for spine in ax.spines.values():spine.set_visible(False)
        fig.text(x,.295,'Rank 4    /    8 dark modes',ha='center',fontsize=9.5,color=muted)
    txt(.069,.221,'A port can move without disappearing',14,ink,True)
    txt(.069,.184,'Each output moves between two inputs. Halfway through, it responds to a coherent combination',10.5)
    txt(.069,.162,'of both. The orthogonal combination cancels. Only four input directions stay dark for the whole cycle.',10.5)
    txt(.069,.109,'The frozen response describes an instantaneous measurement. A probe acting for a finite time',10.5,muted)
    txt(.069,.087,'can resolve a different mixture as the field evolves. The original linear graph alone cannot switch its response.',10.5,muted)
    return fig
if __name__=='__main__':
    with PdfPages(ROOT/'exchange.pdf') as pdf:
        for page_no,fn in enumerate((first_page,second_page),1):
            figure=fn()
            pdf.savefig(figure)
            figure.savefig(ROOT/f'page-{page_no}.png',dpi=145)
            plt.close(figure)
