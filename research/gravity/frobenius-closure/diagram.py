"""Draw the chamber geometry and the finite register from their coordinates.

Run with Matplotlib, NumPy and SymPy. Lengths in the drawing are in points.
"""
from itertools import combinations, product
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Polygon
from matplotlib.colors import to_rgb
from frobenius import FIX, SINGER, IDX, GRADES, parts, J

HERE = Path(__file__).resolve().parent
INK, SUB, RULE = '#122f47', '#405e72', '#c6d6dd'
BLUE, ORANGE, SEA = '#1666ae', '#bd4218', '#006e64'
PLUM, LIGHT = '#654399', '#eaf0f4'
A = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
B = -A
AXES = np.eye(3, dtype=int)
CORE = np.vstack((AXES, -AXES))
CUBE = np.vstack((A, B))
VIEW = np.array([-.33,.23,1.])
VIEW /= np.linalg.norm(VIEW)
RIGHT = np.cross([0,1,0], VIEW)
RIGHT /= np.linalg.norm(RIGHT)
PROJECTION = np.array([RIGHT, np.cross(VIEW, RIGHT)])
plt.rcParams.update({'font.family':'DejaVu Sans', 'pdf.fonttype':42})


def page(w,h):
    fig = plt.figure(figsize=(w/72,h/72),facecolor='white')
    ax = fig.add_axes((0,0,1,1))
    ax.set(xlim=(0,w),ylim=(h,0),aspect='equal')
    ax.axis('off')
    return fig,ax


def text(ax,x,y,s,size=11,color=INK,bold=False,align='left'):
    ax.text(x,y,s,fontsize=size,color=color,fontweight='bold' if bold else 'normal',
            ha=align,va='center',zorder=200)


def rule(ax,y):
    ax.plot([30,690],[y,y],color=RULE,lw=.8)


def tile(ax,x,y,w,h,c):
    ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=0,rounding_size=3',
                               facecolor=c,edgecolor='none'))


def pt(center,points):
    return np.asarray(center) + np.asarray(points) @ PROJECTION.T * [46,-46]


def line(ax,center,u,v,color,depth=1,dashes=False,width=.8):
    xy = pt(center,[u,v])
    ax.plot(*xy.T,color=color,lw=width,ls=(0,(3,3)) if dashes else '-',
            solid_capstyle='round',zorder=depth)


def dot(ax,xy,c,r=2.25):
    ax.add_patch(Circle(xy,r,facecolor=c,edgecolor='white',lw=.65,zorder=100))


def shade(vertices,interior,palette):
    u,v,w = vertices
    normal = np.cross(v-u,w-u)
    if normal @ (u-interior)<0:
        normal = -normal
    normal = normal / np.linalg.norm(normal)
    if normal @ VIEW <= 0:
        return None
    brightness = np.clip(.46 + normal @ np.array([-.31,.48,.18]),0,1)
    return (1-brightness)*np.array(to_rgb(palette[0])) + brightness*np.array(to_rgb(palette[1]))


def draw_solid(ax,center,kind):
    palettes = {'A':('#174886','#7abde9'),'B':('#982e10','#ffb675'),
                'core':('#005754','#6ed9bf')}
    if kind in ('A','B'):
        for u,v in combinations(CUBE,2):
            if np.sum((u-v)**2)==4:
                line(ax,center,u,v,'#afc3d1',dashes=True)
        points = A if kind=='A' else B
        faces = [(np.array(face),np.zeros(3),kind) for face in combinations(points,3)]
    elif kind=='star':
        # Only the three outer facets of each of the eight tetrahedral tips
        # are exposed. Their inner bases are faces of the shared octahedron.
        faces = []
        for corner in CUBE:
            base = corner*AXES
            for u,v in combinations(base,2):
                faces.append((np.array([corner,u,v]),corner/2,
                              'A' if np.prod(corner)==1 else 'B'))
    elif kind=='core':
        for points,c in [(A,'#94bade'),(B,'#e9ac90')]:
            for u,v in combinations(points,2):
                line(ax,center,u,v,c,width=.7)
        faces = [(corner*AXES,np.zeros(3),'core') for corner in CUBE]
    else:
        raise ValueError(kind)
    # Far octants precede near ones. Back faces are culled.
    faces.sort(key=lambda item: (item[1] @ VIEW, item[0].mean(axis=0) @ VIEW))
    for i,(vertices,interior,name) in enumerate(faces):
        rgb = shade(vertices,interior,palettes[name])
        if rgb is not None:
            ax.add_patch(Polygon(pt(center,vertices),closed=True,facecolor=rgb,
                                 edgecolor='white',lw=.75,zorder=i+2))
    if kind in ('A','B'):
        for i,u in enumerate(points):
            xy = pt(center,u)
            color = BLUE if kind=='A' else ORANGE
            dot(ax,xy,color,2.7)
            # Vertex labels use the same digit order in both chambers.
            dx,dy = np.sign(xy-np.asarray(center))
            x,y = xy+[dx*7,dy*8]
            text(ax,x,y,kind+str(i),9,color,True)
    if kind=='core':
        for i,u in enumerate(CUBE):
            dot(ax,pt(center,u),BLUE if i<4 else ORANGE,1.9)


def chamber_panel(ax,y=0):
    text(ax,30,y+20,'01    /    CHAMBER GEOMETRY',9,SEA,True)
    text(ax,30,y+47,'Two tetrahedra share an octahedral core',20,INK,True)
    text(ax,30,y+71,'Each tetrahedron uses four alternating corners of the same cube. A0 and B0 are opposite corners.',10.3,SUB)
    for x,kind,name,descr,color in [
            (105,'A','TetA','Four blue vertices',BLUE),
            (269,'B','TetB','Four orange vertices',ORANGE),
            (441,'star','Stellated octahedron','Both chambers together',INK),
            (612,'core','Shared core','Octahedral intersection',SEA)]:
        draw_solid(ax,(x,y+163),kind)
        text(ax,x,y+249,name,11.4,color,True,'center')
        text(ax,x,y+266,descr,9.4,SUB,False,'center')
    text(ax,187,y+163,'+',18,SUB,False,'center')
    text(ax,353,y+163,'→',19,SUB,False,'center')
    rule(ax,y+287)
    for x,heading,description,example in [
        (30,'Reflection within each chamber','Swapping y and z reverses the threefold turn.','A2 ↔ A3      B2 ↔ B3'),
        (373,'Inversion between chambers','Inversion pairs each vertex with its opposite.','A2 ↔ B2      A3 ↔ B3')]:
        text(ax,x,y+308,heading,11.5,INK,True)
        text(ax,x,y+328,description,9.4,SUB)
        text(ax,x,y+351,example,12,INK,True)
    ax.plot([355,355],[y+302,y+360],lw=.8,color=RULE)


def register_panel(ax,y=0):
    text(ax,30,y+20,'02    /    WALSH DIRECTIONS',9,PLUM,True)
    text(ax,30,y+47,'Which directions stay fixed under reflection?',19,INK,True)
    text(ax,30,y+71,'The numbers below index the 21 positions in the Singer cycle. Each position represents a Walsh contrast.',10.1,SUB)
    text(ax,30,y+90,'Swapping digits 2 and 3 in each slot is Frobenius squaring. It fixes seven positions and exchanges seven pairs.',10.1,SUB)
    text(ax,30,y+117,'Three Singer subplanes',10.6,INK,True)
    text(ax,197,y+117,'Advancing by three positions keeps us in one row.',9.7,SUB)
    for r,row in enumerate(SINGER):
        cy = y+143+r*31
        text(ax,30,cy,'Start at '+str(r),10.7,INK,True)
        for k,i in enumerate(sorted(row)):
            x=166+k*66
            tile(ax,x,cy,57,24,PLUM if i in FIX else LIGHT)
            text(ax,x,cy,str(i),11,'white' if i in FIX else INK,True,'center')
        text(ax,617,cy,str(len(row&FIX))+' fixed',10.5,PLUM,True)
    text(ax,30,y+235,'The seven purple positions form the fixed Fano plane.',10.2,PLUM,True)
    text(ax,30,y+253,'It meets the three rows in groups of 2, 2 and 3. Positions 2, 14 and 20 form a line shared with the third row.',10.1,SUB)
    rule(ax,y+273)
    text(ax,30,y+296,'How the starting positions change the groups',14.2,INK,True)
    text(ax,30,y+318,'Each offset changes where the swap starts in the cycle. Positions connected by the swaps form a group.',10.1,SUB)
    shades = ('#283957','#83590b','#e7edf0')
    for yy,ks in [(345,(1,7,14,20)),(374,(0,1,2,3))]:
        groups = parts(ks)
        text(ax,30,y+yy,'Offsets '+', '.join(map(str,ks)),10,INK,True)
        for i in IDX:
            x=166+i*25.5
            group=next(k for k,block in enumerate(groups) if i in block)
            tile(ax,x,y+yy,23.5,22,shades[group])
            text(ax,x,y+yy,str(i),9.6,'white' if group!=2 else INK,True,'center')
    for x,c,legend in zip([36,226,454],shades,('1 distinguished point','4 others on its line','16 outside that line')):
        tile(ax,x,y+405,11,11,c)
        text(ax,x+11,y+405,legend,9.6,INK)
    text(ax,30,y+432,'Both rows give 1 + 4 + 16. Only the first places the four middle directions at 1, 4, 14 and 16 as in Proof 35.',9.7,SUB)


def main():
    assert set(map(tuple,CUBE))==set(product((-1,1),repeat=3))
    assert np.array_equal(A[:,[0,2,1]],A[[0,1,3,2]])
    assert np.array_equal(B[:,[0,2,1]],B[[0,1,3,2]])
    assert {tuple((u+v)/2) for u,v in combinations(A,2)}==set(map(tuple,CORE))
    assert {tuple((u+v)/2) for u,v in combinations(B,2)}==set(map(tuple,CORE))
    assert parts((1,7,14,20))==GRADES and len(FIX)==7
    assert all(J[J[i]]==i for i in IDX)
    fig,ax=page(720,842)
    chamber_panel(ax)
    rule(ax,378)
    register_panel(ax,387)
    fig.savefig(HERE/'frobenius.png',dpi=216)
    fig.savefig(HERE/'frobenius.pdf',metadata={'Title':'TetA, TetB and the Frobenius reflection'})
    plt.close(fig)


if __name__=='__main__':
    main()
