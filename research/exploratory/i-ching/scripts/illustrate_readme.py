"""Build the illustrated introduction from the checked-in tables. Python 3 + NumPy."""
from pathlib import Path
from html import escape
from itertools import combinations, product
from math import cos, sin, pi, sqrt, comb
import csv
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'diagrams'/'introduction'
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(ROOT/'gfd-engine'))
from reference.gfd64.model import tiles, chi, T

ink, sub, faint = '#152f46', '#41596c', '#afc0c9'
teal, blue, rust = '#006a66', '#205ca2', '#aa470f'
mint, sky, sand = '#cdece5', '#dcecff', '#ffe3c8'
paper, white = '#fbfaf6', '#ffffff'
names = ['Earth','Mountain','Water','Wind','Thunder','Fire','Lake','Heaven']
fig = []


def table(name):
    with (ROOT/name).open(encoding='utf8') as stream:
        return list(csv.DictReader(stream))


def save(name, height, title):
    desc = escape(title)
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="640" height="{height}" viewBox="0 0 640 {height}" role="img" aria-label="{desc}">
<title>{desc}</title>
<rect width="640" height="{height}" fill="{paper}"/>
<g stroke-linejoin="round" stroke-linecap="round" font-family="DejaVu Sans, sans-serif">
"""
    (OUT/(name+'.svg')).write_text(svg+'\n'.join(fig)+'\n</g>\n</svg>\n', encoding='utf8')
    fig.clear()


def label(x, y, s, color=ink, size=22, bold=False, anchor='middle'):
    fig.append(f'<text x="{x:.2f}" y="{y:.2f}" fill="{color}" font-size="{size}" '
               f'font-weight="{700 if bold else 400}" text-anchor="{anchor}">{escape(str(s))}</text>')


def line(a, b, color=faint, w=2, dash=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    fig.append(f'<line x1="{a[0]:.2f}" y1="{a[1]:.2f}" x2="{b[0]:.2f}" '
               f'y2="{b[1]:.2f}" stroke="{color}" stroke-width="{w}"{d}/>')


def poly(pts, fill, edge='none', w=1, alpha=1):
    xy = ' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)
    fig.append(f'<polygon points="{xy}" fill="{fill}" fill-opacity="{alpha}" stroke="{edge}" stroke-width="{w}"/>')


def rect(x, y, w, h, color, r=3):
    fig.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{color}" rx="{r}"/>')


def dot(p, color=teal, r=6, fill=None, w=2):
    fig.append(f'<circle cx="{p[0]:.2f}" cy="{p[1]:.2f}" r="{r}" fill="{fill or color}" stroke="{color}" stroke-width="{w}"/>')


def arrow(a, b, color=teal, w=3, t=.65, size=13):
    a,b = np.array(a),np.array(b)
    d = (b-a)/np.linalg.norm(b-a)
    v = np.array([-d[1], d[0]])
    p = a+t*(b-a)+d*size*.5
    line(a, b, color, w)
    poly([p,p-size*d+v*.48*size,p-size*d-v*.48*size], color)


def trig(x, y, n, color, width=82, step=17, weight=9):
    for j,ch in enumerate(f'{n:03b}'):
        for l,h in ([(-.5,.5)] if ch=='1' else [(-.5,-.10),(.10,.5)]):
            rect(x+l*width, y+(1-j)*step-weight/2, (h-l)*width,weight,color,weight*.13)


def family(n):
    return (blue,rust)[bin(n).count('1')%2]


def changes():
    for i,n in enumerate([0,4,6,7]):
        x = 92+152*i
        trig(x,65,n,ink,94,20,11)
        if i:
            rect(x-47,65+(2-i)*20-5.5,94,11,teal)
            arrow([x-92,65],[x-60,65],teal,2.5,.78,11)
        label(x,139,names[n],ink,22,True)
        label(x,174,f'{n:03b}',teal,23)
    save('01-change',202,'One more solid line at each step, starting at the bottom')

    for j,group in enumerate([[7,4,2,1],[0,3,5,6]]):
        for i,n in enumerate(group):
            x,y = 89+i*154,52+j*192
            trig(x,y,n,family(n))
            label(x,y+61,names[n],family(n),22,True)
            label(x,y+91,['Father','Eldest son','Middle son','Youngest son','Mother',
                  'First daughter','Second daughter','Third daughter'][j*4+i],sub,17)
            label(x,y+123,f'{n:03b}',ink,22)
    line((26,200),(614,200))
    save('02-family',393,'Complementary trigrams in the traditional family, read by column')

    label(356,32,'Upper trigram',teal,21,True)
    label(52,80,'Lower',teal,20,True)
    for i in range(8):
        label(128+65*i,80,f'{i:03b}',sub,21)
        label(51,126+63*i,f'{i:03b}',sub,21)
    for a,b in product(range(8),repeat=2):
        x,y = 128+65*b,119+63*a
        focus = (a,b)==(3,5)
        rect(x-30,y-29,60,58,teal if focus else ('#e9eeef' if (a+b)%2==0 else '#f3f3ef'))
        trig(x,y+12,a,white if focus else family(a),39,7,4.4)
        trig(x,y-12,b,white if focus else family(b),39,7,4.4)
    label(320,632,'Wind below Fire   ·   011  /  101',teal,24,True)
    save('03-register',659,'All 64 hexagrams in binary order. Row 011, column 101 is the Cauldron.')


V = np.array(list(product([1,-1],repeat=3)))
axes = np.vstack((np.eye(3),-np.eye(3)))[[0,5,1,3,2,4]]


def project(points, x, y, r, az=.29, el=.31):
    a,b,c = points.T
    u,v,z = (2*a-b-c)/sqrt(6),(b-c)/sqrt(2),(a+b+c)/sqrt(3)
    return [x,y]+r*np.c_[u*cos(az)-v*sin(az), -z*cos(el)-(u*sin(az)+v*cos(az))*sin(el)]


# Cabinet view. The front square has z=+1. The third coordinate
# recedes up and right. Keep this frame fixed through figures 4–6.
SIDE = 322
DX, DY = .41, .27
EYE = np.array([DY, -DX, 1.])
EDGES = [(i,j) for i,j in combinations(range(8),2) if V[i]@V[j]==1]
HIDDEN = int(np.argmin(V@EYE))
assert len(EDGES)==12 and HIDDEN==5


def cabinet(points, y):
    xbit, ybit, zbit = ((1-points)/2).T
    return [320,y] + SIDE * np.c_[ybit+DX*zbit-(1+DX)/2, xbit-DY*zbit-(1-DY)/2]


def cube(y):
    p = cabinet(V,y)
    for corners, tint in [([0,1,3,2],'#edf2f5'),([2,3,7,6],'#dce5eb'),([0,2,6,4],'#ffffff')]:
        poly(p[corners],tint)
    for i,j in EDGES:
        if HIDDEN in (i,j):
            line(p[i],p[j],'#8396a5',2.7,'8 8')
    return p


def outline(p):
    for i,j in EDGES:
        if HIDDEN not in (i,j):
            line(p[i],p[j],sub,3.7 if i%2==j%2==0 else 3)


def tetra(p, color, combined=False):
    ids = [i for i in range(8) if family(i)==color]
    assert len(ids)==4 and all(V[i]@V[j]==-1 for i,j in combinations(ids,2))
    # Each face points away from the omitted vertex.
    for i in ids:
        depth = -V[i]@EYE
        if depth>0:
            face = [j for j in ids if j!=i]
            poly(p[face],color,alpha=.065 if combined else .10+.16*depth)
    for i,j in combinations(ids,2):
        visible = any(V[k]@EYE<0 for k in ids if k not in (i,j))
        line(p[i],p[j],color,3.3 if combined else 4.6,
             '' if visible or combined else '10 7')


def corners(p, active):
    for i,pt in enumerate(p):
        if family(i) in active:
            dot(pt,family(i),9,white if family(i)==blue else rust,4)
        else:
            dot(pt,sub,5,white,2.5)


def draw_core(q):
    for ids in combinations(range(6),3):
        if any(axes[i]@axes[j]==-1 for i,j in combinations(ids,2)):
            continue
        depth = axes[list(ids)].sum(axis=0)@EYE
        if depth>0:
            fill = '#60b7ab' if depth<.6 else ('#91d5c9' if depth<1.4 else mint)
            poly(q[list(ids)],fill,teal,3,.94)
    back = int(np.argmin(axes@EYE))
    for i,pt in enumerate(q):
        if axes[i]@axes[back]==0:
            line(q[back],pt,'#47968f',2,'5 6')
    for i,pt in enumerate(q):
        dot(pt,teal,6 if i==back else 7,'#d5efe8' if i==back else teal,2)


def solids():
    p = cube(280)
    outline(p)
    path = [0,4,6,7]
    for i,j in zip(path,path[1:]):
        arrow(p[i],p[j],teal,6,.53,22)
    for i,(x,y) in enumerate(p):
        dot(p[i],teal if i in path else sub,8)
        dx,dy = {0:(-15,-53),1:(0,-43),2:(-52,38),3:(0,-43),
                 4:(0,37),5:(55,-40),6:(0,37),7:(16,46)}[i]
        label(x+dx,y+dy,f'{i:03b}',ink,24,True)
        label(x+dx,y+dy+27,names[i],sub,20)
    save('04-cube',570,'Earth to Thunder to Lake to Heaven along three edges of the cube')

    for top,c,title in [(0,blue,'TetA  ·  even'),(535,rust,'TetB  ·  odd')]:
        p = cube(top+270)
        label(320,top+37,title,c,26,True)
        tetra(p,c)
        outline(p)
        corners(p,[c])
        for i,(x,y) in enumerate(p):
            if family(i)==c:
                dx,dy = {0:(0,-21),1:(-49,-11),2:(57,7),3:(1,-20),
                         4:(-2,38),5:(-55,9),6:(0,38),7:(2,38)}[i]
                label(x+dx,y+dy,f'{i:03b}',c,24,True)
    line([54,531],[586,531],faint,1.5)
    save('05-tetrahedra',1065,'The six coloured edges in each cube are diagonals of its six square faces.')

    p = cube(277)
    q = cabinet(axes,277)
    for color in (blue,rust):
        tetra(p,color,True)
    # Every face centre is the common midpoint of two opposite-colour diagonals.
    for a,pt in zip(axes,q):
        ids = np.flatnonzero(V@a==1)
        for c in (blue,rust):
            ends = [i for i in ids if family(i)==c]
            assert len(ends)==2 and np.allclose(p[ends].mean(axis=0),pt)
    draw_core(q)
    outline(p)
    line(p[0],p[7],ink,2.7,'7 7')
    dot([320,277],ink,7,white,3)
    corners(p,[blue,rust])
    for x,y,n in [(75,100,0),(565,441,7)]:
        label(x,y,names[n],family(n),24,True)
        label(x,y+29,f'{n:03b}',family(n),22)
    for x,c,title in [(186,blue,'TetA'),(307,rust,'TetB'),(428,teal,'Core')]:
        dot([x-19,535],c,7,white if c==blue else c,3)
        label(x,543,title,c,22,True,'start')
    line([45,574],[595,574],faint,1.5)
    # Isolate the front square and its corresponding vertex on the core.
    label(165,621,'Front face',ink,24,True)
    label(475,621,'Shared core',ink,24,True)
    front = [0,2,6,4]
    face = int(np.argmax(axes[:,2]))
    assert np.allclose(V[front].mean(axis=0),axes[face])
    square = (p[front]-q[face])*(182/SIDE)+[165,755]
    poly(square,white,sub,3.5)
    for i in (0,1):
        line(square[i],square[i+2],family(front[i]),4)
    for i,pt in zip(front,square):
        dot(pt,family(i),7,white if family(i)==blue else rust,3)
    assert np.allclose(square.mean(axis=0),[165,755])
    small = (q-[320,277])*(216/SIDE)+[475,755]
    draw_core(small)
    for pt in [q[face],square.mean(axis=0),small[face]]:
        dot(pt,white,12,teal,3)
        dot(pt,ink,14,'none',2.5)
    save('06-core',904,'Two tetrahedra in one cube. The marked face centre becomes one vertex of the teal octahedron.')

    # In the Volume I coordinates Thunder projects opposite +x. Rotate the view to put it on the right.
    ring=[4,6,2,3,1,5]
    ang=np.arange(6)*pi/3
    G=np.c_[np.cos(ang),-np.sin(ang)]
    q=[320,260]+G*176
    for k in range(3): line(q[k],q[k+3],sub,1.7,'5 7')
    for i in range(6):
        line(q[i],q[(i+1)%6],teal,4)
    for i,n in enumerate(ring):
        dot(q[i],family(n),7,white if family(n)==blue else rust,3)
        a,b=[320,260]+G[i]*244
        trig(a,b-20,n,family(n),64,11,6)
        label(a,b+21,names[n],ink,21,True)
        label(a,b+48,f'{n:03b}',sub,20)
    dot([320,260],teal,8)
    save('07-hexagon',545,'Six corners in projection. Diameters join complementary trigrams.')


def readings():
    for i,(x,name,sign) in enumerate([(164,'Mean',[1,1]),(476,'Contrast',[1,-1])]):
        label(x,46,name,ink,26,True)
        for j,(reading,c,bg) in enumerate([(5,blue,sky),(1,rust,sand)]):
            xx=x-54+j*108
            rect(xx-42,88,84,76,bg,7)
            label(xx,138,reading,c,35,True)
            label(xx,202,'TetA' if j==0 else 'TetB',c,22)
            line((xx,218),(x,251),sub,2)
        label(x,138,'+' if i==0 else '−',ink,25,True)
        label(x,290,'6 ÷ 2 = 3' if i==0 else '4 ÷ 2 = 2',teal,27,True)
    line((320,36),(320,293))
    save('08-hadamard',328,'Sum and difference of two readings, each divided by two')

    for i in range(8):
        for j in range(i+1):
            x=320+68*(j-i/2)
            y=43+51*i
            val=comb(i,j)
            dot([x,y],teal if val%2 else '#d3ddde',23,teal if val%2 else '#eff1ee',1)
            label(x,y+7,val,white if val%2 else sub,21,True)
    label(320,472,'Odd entries in green',teal,23,True)
    save('09-triangle',499,'The first eight rows of the arithmetic triangle with odd coefficients filled in')

    atlas=table('pascal-synthesis/concordance.csv')
    assert len(atlas)==64
    label(348,34,'Upper trigram',teal,21,True)
    label(55,79,'Lower',teal,20,True)
    for i in range(8):
        label(128+65*i,79,f'{i:03b}',sub,20)
        label(51,126+56*i,f'{i:03b}',sub,20)
    for row in atlas:
        bits=row['lines_bottom_up']
        a,b=int(bits[:3],2),int(bits[3:],2)
        x,y=128+65*b,119+56*a
        s=int(row['chi'])
        assert (s!=0)==(int(row['multinomial'])==105)==(row['odd_mask_hits']=='1')
        assert (s!=0)==(a not in (0,7) and b not in (0,7) and (a^b) not in (0,7))
        w=''.join(str(2*(a>>j&1)+(b>>j&1)) for j in [2,1,0])
        c,u,k=map(int,w)
        assert row['word']==w and chi[16*(c^u^k)+4*c+u]==s
        if a==3 and b in (5,6): rect(x-32,y-27,64,54,ink,6)
        rect(x-29,y-24,58,48,{-1:sky,1:sand,0:'#e9eeef'}[s])
        if s: label(x,y+10,'+' if s>0 else '−',rust if s>0 else blue,32,True)
    label(320,587,'12 negative   ·   12 positive   ·   40 unsigned',teal,22,True)
    save('10-signs',616,'The 24 signed addresses. The outlines mark Wind below Fire and Wind below Lake.')

    # TIME face with tip 1 at the top. Integer vertices come from the actual engine.
    tri=np.array([[0,0],[.5, -sqrt(3)/2],[0,0],[1,0]])
    for i in range(16):
        p=(np.array(tiles[i])/4+1)/2@tri[1:]*432+[104,416]
        poly(p,teal if i==6 else mint if i==7 else [sky,'#e6f2f7','#f0f0e8',sand][i//4],sub,1.7)
        x,y=p.mean(axis=0)
        label(x,y+7,f'{i//4}{i%4}',white if i==6 else ink,22,True)
    for j,(x,y) in enumerate([(320,27),(78,425),(562,425)]): label(x,y,j+1,sub,20)
    label(320,470,'Face 0    ·    channel 1    ·    tile 12',teal,23,True)
    save('11-face',499,'Sixteen subtriangles on face zero. Tile 12 is the A012 launch and 13 is its mirror.')

    centers=np.array([[320,65],[487,269],[153,269]])
    for j in range(3):
        x,y=centers[j]
        arrow(centers[j],centers[(j+1)%3],teal,3,.52,17)
    for (x,y),(a,b,code) in zip(centers,[(3,5,'A012'),(5,6,'A031'),(6,3,'A023')]):
        rect(x-125,y-50,250,101,mint if a==3 else '#e5edf4',12)
        label(x,y-13,names[a]+' → '+names[b],ink,22,True)
        label(x,y+21,code,teal,23,True)
    label(320,374,'One fixed address  +  21 triples  =  64',ink,23,True)
    save('12-orbit',405,'Wind to Fire to Lake to Wind. Arrows show relabelling.')

    walk=table('gfd-engine/scan32/pi.csv')
    for idx,(step,check,txt) in enumerate([(40,6,'One loop still hidden'),(41,7,'All seven cycles resolved'),
                                           (99,12,'All twelve bonds visited'),(332,64,'All 64 addresses visited')]):
        r=walk[step-1]
        assert int(r['step'])==step and int(r[['rank','rank','bonds','addresses'][idx]])==check
        if step==41: assert r['word']=='123' and r['tile']=='6'
        y=123+idx*76
        label(63,y+7,step,teal,26,True)
        label(130,y-7,txt,ink,21,True,'start')
        rect(130,y+10,455,14,'#dee6e7')
        rect(130,y+10,455*int(r['addresses'])/64,14,teal)
        label(606,y-7,r['addresses'],teal,21,True,'end')
    label(63,49,'Step',sub,20,True)
    label(606,49,'Distinct addresses',sub,20,True,'end')
    line((28,68),(610,68))
    save('13-walk',398,'Selected steps in the base-eight walk. Bar length counts unique addresses.')


def motion():
    folder='core-circulation/time-pulse/'
    short=table(folder+'summary.csv')[:16]
    for i,row in enumerate(short):
        assert row['launch']==f'A0{i//4}{i%4}' and int(row['chi'])==chi[i]
        assert abs(float(row['signed_peak'])+.016599934*chi[i])<1e-9
    with np.load(ROOT/folder/'highres.npz') as data:
        q=data['q']
        time=data['time']
        full=data['full']
        assert len(time)==32001 and full.sum()==45
    b1=q.conj()*np.roll(q,-1,axis=1)
    b2=q.conj()*np.roll(q,-2,axis=1)
    j=np.column_stack([b1.imag,b2.imag])
    moment=j.sum(axis=1)/sqrt(3)
    def xy(t,m):
        return [90+t*246,183-6800*m]
    for m in [-.015,0,.015]:
        y=xy(0,m)[1]
        line([90,y],[582,y],faint,2 if m==0 else 1.2)
        label(78,y+6,('0' if not m else f'{m:.3f}').replace('-','−'),sub,18,False,'end')
    for t in [0,.5,1,1.5,2]:
        label(xy(t,0)[0],340,t,sub,20)
    label(336,380,'Model time',sub,21)
    traces=table(folder+'trajectory.csv')
    for tag,c in [('A012',blue),('A013',rust)]:
        data=[(float(r['t']),float(r['axial'])) for r in traces if r['launch']==tag and float(r['t'])<=2]
        pts=[xy(t,m) for t,m in data]
        assert len(pts)==201
        coords=' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)
        fig.append(f'<polyline points="{coords}" stroke="{c}" stroke-width="4" fill="none"/>')
        x,y=pts[58]
        dot([x,y],c,6)
        label(x+64,y-3 if tag=='A012' else y+17,tag,c,22,True,'start')
    save('14-mirror',407,'Axial moment for mirror launches A012 and A013 over two time units')

    for x,t in [(164,.58),(476,53.05)]:
        n=round(t*400)
        P=np.array([[x+125*cos(a*pi/3),181-125*sin(a*pi/3)] for a in range(6)])
        label(x,37,f't = {t}',ink,24,True)
        for k,f in enumerate(j[n]):
            a,b=P[k%6],P[(k+1+k//6)%6]
            if f<0: a,b=b,a
            arrow(a,b,teal if f>0 else rust,2+4*sqrt(abs(f)/abs(j[n]).max()),.5,15)
        for k,p in enumerate(P): dot(p,ink,6,white if k%2 else ink)
        neg=int((j[n]<0).sum())
        assert neg==(5 if t==.58 else 0)
        label(x,346,'5 run backwards' if neg else 'All 12 agree',rust if neg else teal,22,True)
        label(x,385,f'M = {moment[n]:.6f}',sub,21)
    save('15-bonds',414,'Measured currents around the core. Arrowheads follow the current on each bond.')

    waist=table(folder+'waist.csv')
    assert np.allclose(time[full],[float(r['t']) for r in waist])
    net=b1.imag[:,1::2].sum(axis=1)-b1.imag[:,::2].sum(axis=1)
    assert np.allclose(net[full],[float(r['waist_up']) for r in waist])
    for i,(x,t) in enumerate([(165,53.05),(475,76.18)]):
        w=net[round(t*400)]
        assert np.all(net[full][slice(0,28) if i==0 else slice(28,None)]*(-1)**i>0)
        label(x,40,f't = {t}',ink,23,True)
        for delta in [-1,1]:
            y=190+delta*83
            pts=np.array([[x-111,y+18],[x,y-27],[x+111,y+18]])
            if delta<0:
                for pt in pts: line(pt,pt+[0,166],faint,2,'5 6')
            poly(pts,mint,teal,2)
            for p in pts: dot(p,ink,6,white if delta>0 else ink)
        c=teal if w>0 else rust
        arrow([x,190+49*(-1)**i],[x,190-49*(-1)**i],c,5,.88,21)
        label(x,345,f'{w:+.6f}'.replace('-','−'),c,26,True)
    label(320,390,'Net current towards the upper triangle',sub,21)
    save('16-waist',420,'The two triangles turn the same way while their net exchange reverses')


def hypothesis():
    # Draw only the six sampled sites on the left. Right-hand curves are a hypothesis.
    label(160,42,'Six measured sites',ink,23,True)
    label(480,42,'Proposed flow',ink,23,True)
    line([320,28],[320,396])
    p=project(axes,160,229,145,.29,.15)
    for i in range(6):
        for step in (1,2):
            line(p[i],p[(i+step)%6],teal if step==2 else faint,3 if step==2 else 2)
    for i,pt in enumerate(p):
        dot(pt,ink,7,white if i%2 else ink,3)
    for side in (-1,1):
        for level in np.linspace(0,1,6):
            r=13+104*level**2
            y=229+140*side*level
            fig.append(f'<ellipse cx="480" cy="{y:.2f}" rx="{r:.2f}" ry="{.17*r:.2f}" fill="none" stroke="{faint}" stroke-width="1.7"/>')
        for angle in np.arange(3)*2*pi/3:
            path=[]
            for t in np.linspace(0,1,120):
                x=480+(13+104*t*t)*cos(angle+5*t)
                y=229+side*140*t+.17*(13+104*t*t)*sin(angle+5*t)
                path.append(f'{x:.2f},{y:.2f}')
            fig.append(f'<polyline points="{" ".join(path)}" fill="none" stroke="{rust}" stroke-width="2.4" stroke-dasharray="7 6"/>')
    save('17-hourglass',425,'Six measured sites beside a conjectured hourglass. The dashed curves are illustrative.')


if __name__=='__main__':
    changes()
    solids()
    readings()
    motion()
    hypothesis()
