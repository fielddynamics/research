"""Exact outer-tip geometry, parity and four-level differences."""
from itertools import product
from math import prod, sqrt, sin, cos
from pathlib import Path
import json
import sys

import sympy as sp

if not __debug__:
    raise RuntimeError('Run without -O to enable verification.')

HERE=Path(__file__).resolve().parent
tips=list(product([-1,1], repeat=3))


def dot(a,b):
    return sum(i*j for i,j in zip(a,b))


def run():
    records=[]
    for axis in tips:
        layers=[[s for s in tips if dot(s,axis)==h] for h in (-3,-1,1,3)]
        assert list(map(len,layers))==[1,3,3,1]
        coeff=[sum(map(prod,L)) for L in layers]
        assert coeff==[prod(axis)*c for c in [-1,3,-3,1]]
        assert all(len(set(map(prod,L)))==1 for L in layers)
        for i,L in enumerate(layers):
            for s in L:
                assert sum(a==b for a,b in zip(s,axis))==i
        records.append(dict(axis=axis,layers=layers,weights=coeff))
    a,b,c=sp.symbols('a b c')
    moments=[sp.expand(sum(prod(s)*dot((a,b,c),s)**k for s in tips)) for k in range(4)]
    assert moments==[0,0,0,48*a*b*c]
    for axis in product(range(-4,5),repeat=3):
        if not any(axis):
            continue
        counts=[dot(axis,s) for s in tips]
        assert ([counts.count(x) for x in sorted(set(counts))]==[1,3,3,1])==(
            len(set(map(abs,axis)))==1)
        if 0 in axis:
            assert all(sum(prod(s) for s in tips if dot(axis,s)==h)==0 for h in set(counts))
    report=dict(diagonals=records,moments=list(map(str,moments)),integer_directions=9**3-1)
    (HERE/'axis.json').write_text(json.dumps(report,indent=2)+'\n')
    print('Verified all eight orientations, 728 integer vectors, and symbolic moments.')


def plot():
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    ink,gray,A,B='#122947','#465f75','#007665','#a64320'
    plt.rcParams.update({'pdf.fonttype':42,'font.family':'DejaVu Sans'})
    fig=plt.figure(figsize=(8.5,11))
    ax=fig.add_axes([0,0,1,1],xlim=(0,1),ylim=(0,1))
    ax.axis('off')
    def txt(x,y,s,size=10,c=ink,bold=False,ha='left'):
        ax.text(x,y,s,fontsize=size,color=c,weight='bold' if bold else 'normal',ha=ha,va='center')
    def line(x,y,u,v,color,lw=1,ls='-'):
        ax.plot([x,u],[y,v],color=color,lw=lw,ls=ls,zorder=1)
    txt(.065,.95,'NUCLEAR SHELL CLOSURE LAB     /     TEST 33',10,A,True)
    txt(.065,.899,'One axis, two tetrahedra, four layers',22,ink,True)
    txt(.065,.853,'Viewed from the side, the eight outer tips alternate between chambers along [111].',10.5)
    txt(.065,.799,'01    The body diagonal',13,ink,True)
    for x,label in zip([.562,.667,.783,.90],['Height','Tips','Chamber','Weight']):
        txt(x,.79,label,9,gray,True,'center')
    pos={}
    for s in tips:
        t=.24
        u=cos(t)*(s[0]-s[1])/sqrt(2)+sin(t)*(s[0]+s[1]-2*s[2])/sqrt(6)
        pos[s]=(.275+u*.144*11/8.5/sqrt(3),.604+sum(s)*.048)
    for h,num,sign in [(3,1,1),(1,3,-1),(-1,3,1),(-3,1,-1)]:
        y=.604+h*.048
        line(.066,y,.934,y,'#cfdae6',.8,'--')
        color=A if sign==1 else B
        for x,lab in zip([.562,.667,.783,.90],[f'{h:+}',num,'TetA' if sign==1 else 'TetB',f'{sign*num:+}']):
            txt(x,y+.015,str(lab).replace('-','−'),11,color,True,'center')
    line(.275,.433,.275,.77,gray,1,'--')
    for s in tips:
        color=A if prod(s)==1 else B
        for v in tips:
            if v>s and prod(v)==prod(s):
                line(*pos[s],*pos[v],color,1.4)
        ax.scatter(*pos[s],color=color,s=100,edgecolor='white',lw=1,zorder=4)
    ax.scatter(.275,.604,color=ink,s=28,zorder=5)
    txt(.065,.404,'Heights use x + y + z. Read from bottom to top. The central dot marks the origin.',9,gray)
    txt(.065,.349,'02    Subtract the two chamber sums',13,ink,True)
    txt(.065,.308,'Let each F be the mean value of the tips on that layer. The signed sum is exact.',10.5)
    txt(.50,.256,r'$\Sigma_A-\Sigma_B=-F_0+3F_1-3F_2+F_3$',19,A,False,'center')
    txt(.065,.204,'This third difference removes constant, linear and quadratic changes across the layers.',10)
    ax.add_patch(Rectangle((.065,.074),.87,.098,color=ink,lw=0))
    txt(.085,.146,'A directional prediction for a cubic input',11,'white',True)
    txt(.085,.116,'The cubic contrast for a unit direction u is 48 times the product of its components.',10,'white')
    txt(.085,.092,'Its magnitude peaks on the four body diagonals and vanishes on the cube axes.',10,'white')
    txt(.065,.043,'Geometry fixes the weights. A physical model must still supply the four layer values in MeV.',9,gray)
    for ext in ['pdf','png']:
        fig.savefig(HERE/('diagonal.'+ext),dpi=180)
    plt.close(fig)


if __name__=='__main__':
    run()
    if '--plot' in sys.argv:
        plot()
