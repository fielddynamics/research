"""Recreate the seven-by-four table for the two switching rules."""
from walk import traversal,trajectory,OBS,GROUP,cell,np,LABELS
from experiment import gf
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import csv

def shares(state):
    z=state[:,cell.base]
    r=2*(z.imag[:,:,None]*z.real[:,None,:]).reshape(len(z),64)@OBS.reshape(28,64).T
    p=(r*r).sum(axis=0)
    return p/p.sum()

def make():
    seq=traversal(65536)
    x=trajectory(seq,'independent')
    y=trajectory(seq,'paired')
    reads=[shares(x[:333]),shares(x),shares(y)]
    order=[0]+gf.basis
    table=np.full((7,4),-1,int)
    for j,(i,_) in enumerate(gf.PAIRS):
        d,k=gf.channel(i)
        table[LABELS[j][2],order.index(gf.mul(d,k))]=j
    assert np.array_equal(np.sort(table.flatten()),np.arange(28))
    with open('channel_shares.csv','w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(('norm','r','d','k','single333','single65536','paired65536'))
        for (g,t),j in np.ndenumerate(table):
            d,k,_=LABELS[j]
            out.writerow([gf.label(gf.F8_STAR[g]),gf.label(order[t]),format(d,'03b'),
                          format(k,'03b'),*(v[j] for v in reads)])
    fig=plt.figure(figsize=(13.4,6.65),facecolor='#fafaf8')
    ink='#142e41'
    fig.text(.042,.927,'How the 28 channels share the signal',fontsize=23,fontweight='bold',color=ink)
    fig.text(.043,.864,'Each box gives one channel’s share of accumulated squared readings. Equal sharing gives 3.57% per channel.',fontsize=12,color=ink)
    cmap=LinearSegmentedColormap.from_list('share',['#e8edf1','#c4e6e1','#64bfb3','#007d75','#105764'])
    for col,(v,title,count) in enumerate(zip(reads,['One port at a time','One port at a time','Opposite ports together'],[333,65536,65536])):
        left=.07+.32*col
        ax=fig.add_axes([left,.20,.248,.495])
        ax.imshow(v[table],cmap=cmap,vmin=0,vmax=.084,aspect='auto')
        fig.text(left,.781,title,color=ink,fontweight='bold',fontsize=13)
        fig.text(left,.734,f'{count:,} steps   /   {np.sum(v>1e-12)} active channels',fontsize=11,color='#456076')
        for (g,t),share in np.ndenumerate(v[table]):
            ax.text(t,g,f'{share*100:.2f}%' if share>1e-12 else '0',ha='center',va='center',
                    fontsize=10.5,color='white' if share>.054 else ink)
        ax.set_yticks(range(7),[gf.label(n) for n in gf.F8_STAR],fontfamily='monospace',fontsize=10)
        ax.set_xticks(range(4),[gf.label(n) for n in order],fontfamily='monospace',fontsize=10)
        ax.set_yticks(np.arange(.5,7),minor=True)
        ax.set_xticks(np.arange(.5,4),minor=True)
        ax.grid(which='minor',color='white',linewidth=2)
        ax.tick_params(which='both',length=0,pad=6,colors=ink)
        for spine in ax.spines.values(): spine.set_visible(False)
    fig.text(.043,.092,'Rows show the seven Frobenius norm groups. Columns label the four field products r = dk within each group.',fontsize=10.5,color=ink)
    fig.text(.043,.044,'Scalar start  /  cumulative octal π walk  /  unit time step  /  six spatial port addresses  /  simulated Walsh powers',fontsize=10,color='#476377')
    for suffix in ['png','pdf']:
        fig.savefig('seven-groups.'+suffix,dpi=150)
if __name__=='__main__':
    make()
