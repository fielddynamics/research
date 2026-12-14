"""Render all 21 masks from their finite-field equations in trigram order."""
from itertools import combinations
import csv
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from gates import form
from hexagrams import words, trig, g

INK = '#132f46'
TEAL = '#006c64'
BLUE = '#24599b'
RUST = '#b34321'
FAINT = '#deeeeb'
GRAY = '#40596c'


def gate_grid(q):
    grid = np.zeros((8,8), dtype=int)
    for w in words:
        grid[trig(w,1), trig(w,0)] = int(form(q,w) == 0)
    return grid


def plate():
    with (g.HERE / 'linear_gates.csv').open() as source:
        rows = list(csv.DictReader(source))
    groups = [[], [], []]
    for row in rows:
        q = tuple(map(int, row['coefficients']))
        group = max(i for i, digit in enumerate(q) if digit)
        groups[group].append((row['coefficients'], gate_grid(q)))
    assert list(map(len,groups)) == [1,4,16]
    grids = [mat for group in groups for _,mat in group]
    assert all(mat.sum()==16 for mat in grids)
    assert all((a*b).sum()==4 for a,b in combinations(grids,2))
    assert grids[0][:4,:4].sum()==16

    fig = plt.figure(figsize=(12,8.1),facecolor='white')
    def label(x,y,s,size=12,c=INK,b=False,align='left'):
        fig.text(x,y,s,fontsize=size,color=c,weight='bold' if b else 'normal',
                 ha=align,va='center',linespacing=1.38)
    def rule(y):
        fig.add_artist(plt.Line2D([.041,.959],[y,y],color='#c9d9de',lw=1))
    label(.043,.948,'FIELD DYNAMICS     /     HEXAGRAM GEOMETRY',10,TEAL,True)
    label(.957,.948,'TETRIX     /     64 ADDRESSES',10,TEAL,True,'right')
    rule(.921)
    label(.043,.865,'The 21 gates of the hexagram register',24,INK,True)
    label(.043,.81,'Each square shows the same 64 addresses. The gate equation determines which 16 are set aside.',12,GRAY)
    for x,c,text in [(.045,RUST,'16 reserved'),(.235,FAINT,'48 occupied')]:
        fig.add_artist(Rectangle((x,.747),.016,.024,transform=fig.transFigure,color=c))
        label(x+.025,.759,text,11,INK,True)
    label(.957,.759,'Rows = lower trigram     /     Columns = upper trigram',11,GRAY,False,'right')
    for j,(cx,title,color,cols) in enumerate([
            (.175,'1   Coarse',INK,1),(.493,'4   Middle',BLUE,2),(.814,'16   Fine',TEAL,4)]):
        label(cx,.676,title,17,color,True,'center')
        span=.258
        step=span/cols
        side=step*.88
        for idx,(tag,grid) in enumerate(groups[j]):
            row,col=divmod(idx,cols)
            x=cx-span/2+(col+.5)*step
            y=.625-step*(row+.5)*1.48
            ax=fig.add_axes([x-side/2,y-side*.74,side,side*1.48])
            ax.set(xlim=(0,8),ylim=(8,0),aspect='equal')
            ax.axis('off')
            for a,b in np.ndindex(8,8):
                ax.add_patch(Rectangle((b+.03,a+.03),.94,.94,linewidth=0,
                                       facecolor=RUST if grid[a,b] else FAINT))
        label(cx,.213,['q = (1, 0, 0)','q = (a, 1, 0)','q = (a, b, 1)'][j],11,color,True,'center')
    rule(.173)
    label(.044,.125,'Only the four middle gates change weight.',13,BLUE,True)
    label(.044,.075,'Any two masks share exactly four reserved addresses.\nSubtract the mean and their inner product is zero.',10.7,GRAY)
    label(.952,.113,'1 + 4s + 16',22,INK,True,'right')
    label(.952,.062,'s = −1, 0, +1     →     13, 17, 21',11,GRAY,True,'right')
    return fig
