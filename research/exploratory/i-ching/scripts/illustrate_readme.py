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


def grid_headers(columns):
    """Same 8 by 8 lookup for line patterns and Pascal signs."""
    label(353,36,'Upper trigram',ink,24,True)
    label(51,84,'Lower',ink,21,True)
    for i in range(8):
        x,y = grid_point(i,i)
        if i in columns:
            rect(x-29,56,58,38,teal,6)
        if i==3:
            rect(19,y-19,64,38,teal,6)
        label(x,83,f'{i:03b}',white if i in columns else sub,23,i in columns)
        label(51,y+8,f'{i:03b}',white if i==3 else sub,23,i==3)


def grid_point(a,b):
    return 126+64*b,133+64*a


def changes():
    path=[0,4,6,7]
    for i,n in enumerate(path):
        x = 89+154*i
        trig(x,59,n,ink,92,22,11)
        if i:
            assert n ^ path[i-1] == 1 << (3-i)
            rect(x-46,59+(2-i)*22-5.5,92,11,teal)
            arrow([x-96,59],[x-58,59],teal,3,.76,14)
            rect(x+24*(i-2)-12,148,24,35,teal,5)
        label(x,128,names[n],ink,23,True)
        for j,bit in enumerate(f'{n:03b}'):
            label(x+24*(j-1),174,bit,white if j+1==i else ink,25,j+1==i)
    save('01-change',207,'Earth, Thunder, Lake, Heaven. The new solid line and its bit are marked together.')

    # Each complementary pair shares a column. Family roles run left to right.
    for i,son in enumerate([7,4,2,1]):
        x=89+i*154
        if i%2==0:
            rect(x-75,16,150,398,'#edf1f2',10)
        for j,n in enumerate([son,7-son]):
            y=65+j*200
            trig(x,y,n,family(n),87,18,10)
            label(x,y+67,names[n],family(n),23,True)
            label(x,y+98,['Father' if j==0 else 'Mother','Eldest','Middle','Youngest'][i],sub,21)
            label(x,y+131,f'{n:03b}',ink,24)
    line((21,215),(619,215))
    save('02-family',430,'Heaven and the three sons above Earth and the three daughters. Opposite lines share a column.')

    grid_headers([5])
    for a,b in product(range(8),repeat=2):
        x,y=grid_point(a,b)
        focus=(a,b)==(3,5)
        rect(x-30,y-30,60,60,teal if focus else mint if a==3 or b==5 else '#e9edef')
        for v,delta in [(a,13),(b,-13)]:
            trig(x,y+delta,v,white if focus else family(v),43,7.8,5)
    label(320,662,'Wind below Fire   ·   The Cauldron',teal,24,True)
    save('03-register',692,'All 64 hexagrams in binary order. Row 011, column 101 is the Cauldron.')


V = np.array(list(product([1,-1],repeat=3)))
# Orthogonal screen axes when viewed from Earth, with Thunder at right.
TIME_VIEW=np.array([[-2,1,1],[0,sqrt(3),-sqrt(3)]])/sqrt(6)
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
    assert np.array_equal(V[[0,3,5,6]],T) and np.array_equal(V[[7,4,2,1]],-T)
    p = cube(280)
    outline(p)
    path = [0,4,6,7]
    for i,j in zip(path,path[1:]):
        arrow(p[i],p[j],teal,6,.53,22)
    for i,(x,y) in enumerate(p):
        dot(p[i],family(i),8,white if family(i)==blue else rust,3)
        dx,dy = {0:(-21,-53),1:(0,-43),2:(-52,38),3:(0,-43),
                 4:(0,37),5:(56,-40),6:(0,37),7:(17,48)}[i]
        label(x+dx,y+dy,f'{i:03b}',family(i),24,True)
        label(x+dx,y+dy+27,names[i],ink,22)
    save('04-cube',578,'Earth to Thunder to Lake to Heaven along three edges of the cube')

    for top,c,title in [(0,blue,'TetA  ·  even'),(535,rust,'TetB  ·  odd')]:
        p = cube(top+270)
        label(320,top+39,title,c,27,True)
        tetra(p,c)
        outline(p)
        corners(p,[c])
        for i,(x,y) in enumerate(p):
            if family(i)==c:
                dx,dy = {0:(-6,-23),1:(-49,-11),2:(57,7),3:(1,-20),
                         4:(-2,38),5:(-58,5),6:(0,38),7:(9,39)}[i]
                label(x+dx,y+dy,f'{i:03b}',c,24,True)
    line([54,531],[586,531],faint,1.5)
    save('05-tetrahedra',1074,'The six coloured edges in each cube are diagonals of its six square faces.')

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
    # A narrow halo keeps the TIME axis distinct at crossings.
    line(p[0],p[7],paper,5)
    line(p[0],p[7],ink,2.8,'8 7')
    dot([320,277],ink,7,white,3)
    corners(p,[blue,rust])
    for x,y,n in [(75,100,0),(565,441,7)]:
        label(x,y,names[n],family(n),24,True)
        label(x,y+29,f'{n:03b}',family(n),22)
    for x,c,title in [(105,blue,'TetA'),(245,rust,'TetB'),(385,teal,'Core')]:
        dot([x-19,535],c,7,white if c==blue else c,3)
        label(x,543,title,c,22,True,'start')
    line([468,535],[498,535],ink,2.8,'8 7')
    label(510,543,'TIME',ink,22,True,'start')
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
    # In this viewing frame each face centre has half the projected
    # radius of its corresponding corner (the centre of a square face).
    assert np.allclose(V[ring]@TIME_VIEW.T,2*axes[(np.arange(6)+3)%6]@TIME_VIEW.T)
    assert np.allclose(V[ring]@TIME_VIEW.T, G*sqrt(8/3))
    q=[320,278]+G*178
    inner=[320,278]+G*89
    poly(inner,mint,teal,2.8)
    for k in range(3): line(q[k],q[k+3],sub,1.7,'5 7')
    for i in range(6):
        line(q[i],q[(i+1)%6],teal,4)
    for pt in inner:
        dot(pt,teal,6)
    for i,n in enumerate(ring):
        dot(q[i],family(n),7,white if family(n)==blue else rust,3)
        a,b=[320,278]+G[i]*248
        trig(a,b-20,n,family(n),64,11,6)
        label(a,b+22,names[n],ink,22,True)
        label(a,b+49,f'{n:03b}',sub,22)
    dot([320,278],ink,8,white,3)
    save('07-hexagon',574,'View from Earth. Six trigrams frame the smaller hexagon of the six core sites.')


def readings():
    for x,name,op,result in [(164,'Mean','+',3),(476,'Contrast','−',2)]:
        label(x,48,name,ink,27,True)
        for j,(reading,c,bg) in enumerate([(5,blue,sky),(1,rust,sand)]):
            xx=x-65+j*130
            label(xx,98,'TetA' if j==0 else 'TetB',c,23,True)
            rect(xx-44,115,88,73,bg,7)
            label(xx,164,reading,c,34,True)
        label(x,163,op,ink,29,True)
        label(x,238,f'{2*result} ÷ 2 = {result}',teal,28,True)
    line((320,27),(320,246))
    line((32,271),(608,271))
    label(320,313,'Recover the readings',ink,23,True)
    for x,op,val,c in [(164,'+',5,blue),(476,'−',1,rust)]:
        label(x,359,f'3 {op} 2 = {val}',c,27,True)
    save('08-hadamard',391,'Mean 3 and contrast 2 recover both readings by addition and subtraction.')

    # Follow the two parents of the coefficient for choosing two of six lines.
    def entry(i,j):
        return np.array([347+65*(j-i/2),48+61*i])
    for j in (1,2):
        line(entry(5,j),entry(6,2),rust,4)
    for i in range(8):
        label(45,entry(i,0)[1]+8,i,ink if i>=6 else sub,22,i>=6)
        for j in range(i+1):
            x,y=entry(i,j)
            val=comb(i,j)
            if (i,j)==(6,2):
                dot([x,y],rust,29,paper,3)
            dot([x,y],teal if val%2 else '#bdcacf',24,teal if val%2 else '#e7edef',1.5)
            label(x,y+8,val,white if val%2 else ink,22,True)
    line((80,21),(80,502))
    label(320,548,'5 + 10 = 15',rust,26,True)
    save('09-triangle',576,'Rows 0 through 7. The marked 15 counts the ways to change two of six lines.')

    atlas=table('pascal-synthesis/concordance.csv')
    assert len({row['lines_bottom_up'] for row in atlas})==64==len(atlas)
    assert [sum(int(r['chi'])==v for r in atlas) for v in (-1,0,1)]==[12,40,12]
    grid_headers([5,6])
    for row in atlas:
        bits=row['lines_bottom_up']
        a,b=int(bits[:3],2),int(bits[3:],2)
        assert (names[a],names[b])==(row['lower'],row['upper'])
        x,y=grid_point(a,b)
        s=int(row['chi'])
        assert (s!=0)==(int(row['multinomial'])==105)==(row['odd_mask_hits']=='1')
        assert (s!=0)==(a not in (0,7) and b not in (0,7) and (a^b) not in (0,7))
        w=''.join(str(2*(a>>j&1)+(b>>j&1)) for j in [2,1,0])
        c,u,k=map(int,w)
        assert row['word']==w and chi[16*(c^u^k)+4*c+u]==s
        focus=a==3 and b in (5,6)
        if focus:
            rect(x-31,y-31,62,62,teal,6)
        side=25 if focus else 29
        rect(x-side,y-side,2*side,2*side,{-1:sky,1:sand,0:'#e9edef'}[s])
        if s:
            label(x,y+11,'+' if s>0 else '−',rust if s>0 else blue,34,True)
    for x,c,s in [(118,blue,'12 negative'),(316,rust,'12 positive'),(512,sub,'40 blank')]:
        label(x,661,s,c,23,True)
    save('10-signs',692,'The 24 signed addresses. Wind below Fire is negative and Wind below Lake is positive.')

    # TIME face with tip 1 at the top. Barycentric coordinates use the engine mesh.
    tri=np.array([[0,-sqrt(3)/2],[-.5,0],[.5,0]])
    for i in range(16):
        p=(np.array(tiles[i])/4+1)/2@tri*476+[320,475]
        color={6:blue,7:rust}.get(i,['#e3eaf1',mint,'#f6f1e6','#f6f1e6'][i//4])
        poly(p,color,sub,1.8)
        x,y=p.mean(axis=0)
        label(x,y+8,f'{i//4}{i%4}',white if i in (6,7) else ink,24,True)
    for j,(x,y) in enumerate([(320,41),(51,484),(589,484)]):
        label(x,y,j+1,sub,22,True)
    for x,tag,c in [(112,'A012',blue),(528,'A013',rust)]:
        label(x,210,tag,c,26,True)
        end=215 if x<320 else 425
        arrow([x,232],[end,232],c,3,.91,16)
    label(320,530,'TIME face   ·   16 tiles',teal,24,True)
    save('11-face',561,'Tile 12 on the left and tile 13 on the right are mirror launches in channel 1.')

    centers=np.array([[320,81],[477,308],[163,308]])
    for j in range(3):
        arrow(centers[j],centers[(j+1)%3],teal,4,.53,22)
    a,b=3,5
    for x,y in centers:
        row=next(r for r in atlas if r['lines_bottom_up']==f'{a:03b}{b:03b}')
        c,u,k=map(int,row['word'])
        code=f'A{c^u^k}{c}{u}'
        rect(x-124,y-59,248,118,mint if a==3 else '#e5edf4',11)
        label(x,y-23,names[a]+' → '+names[b],ink,22,True)
        label(x,y+10,f'{a:03b}   /   {b:03b}',sub,22)
        label(x,y+44,code,teal,24,True)
        a,b=b,a^b
    assert (a,b)==(3,5)
    orbits={frozenset(((i,j),(j,i^j),(i^j,i))) for i,j in product(range(8),repeat=2)}
    assert sorted(map(len,orbits))==[1]+21*[3]
    label(320,422,'1 + 21 × 3 = 64',ink,26,True)
    save('12-orbit',456,'The three address changes are A012 to A031 to A023 and back to A012.')

    walk=table('gfd-engine/scan32/pi.csv')
    for idx,(step,check,txt) in enumerate([(40,6,'One loop still hidden'),(41,7,'All seven cycles resolved'),
                                           (99,12,'All twelve bonds visited'),(332,64,'All 64 addresses visited')]):
        r=walk[step-1]
        key=['rank','rank','bonds','addresses'][idx]
        assert int(r['step'])==step and int(r[key])==check
        if step!=40:
            assert all(int(rec[key])<check for rec in walk[:step-1])
        if step==41:
            assert r['word']=='123' and r['tile']=='6'
        count=int(r['addresses'])
        assert count==len({rec['word'] for rec in walk[:step]})
        y=120+idx*88
        if step==41:
            rect(18,y-41,604,82,mint,7)
        label(65,y+8,step,teal,26,True)
        label(121,y-5,txt,ink,22,True,'start')
        rect(121,y+10,438,16,'#dce4e8')
        rect(121,y+10,438*count/64,16,teal)
        label(599,y+9,count,ink,24,True,'end')
    label(65,48,'Step',sub,22,True)
    label(121,48,'What we learn',sub,22,True,'start')
    label(602,48,'Addresses',sub,22,True,'end')
    line((28,67),(610,67))
    save('13-walk',431,'The last unseen loop is resolved after 28 of the 64 addresses, at step 41.')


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
    label(320,39,'Axial moment M',ink,25,True)
    def xy(t,m):
        return [102+t*248,224-7500*m]
    for m in [-.015,0,.015]:
        y=xy(0,m)[1]
        line([102,y],[598,y],sub if m==0 else faint,2 if m==0 else 1.4)
        label(92,y+7,('0' if not m else f'{m:.3f}').replace('-','−'),sub,21,False,'end')
    for t in [0,.5,1,1.5,2]:
        x=xy(t,0)[0]
        line([x,370],[x,378],sub,2)
        label(x,406,t,sub,22)
    label(350,447,'Model time',ink,23,True)
    traces=table(folder+'trajectory.csv')
    for i,(tag,c) in enumerate([('A012',blue),('A013',rust)]):
        data=[(float(r['t']),float(r['axial'])) for r in traces if r['launch']==tag and float(r['t'])<=2]
        pts=[xy(t,m) for t,m in data]
        assert len(pts)==201
        peak=max(data,key=lambda pair:abs(pair[1]))
        assert peak[0]==float(short[6+i]['t_peak'])==.58
        assert np.isclose(peak[1],float(short[6+i]['signed_peak']),atol=1e-12,rtol=0)
        values=np.array([m for t,m in data])
        if i==0:
            x,y=xy(*peak)
            line([x,y],xy(.58,-peak[1]),faint,2,'6 6')
            label(x,79,'0.58',sub,21,True)
            reference=values
        else:
            assert np.allclose(values,-reference,atol=1e-12,rtol=0)
        coords=' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)
        style=' stroke-dasharray="11 7"' if i else ''
        fig.append(f'<polyline points="{coords}" stroke="{c}" stroke-width="4.5" fill="none"{style}/>')
        x,y=xy(*peak)
        dot([x,y],c,6)
        label(x+63,y-6 if not i else y+11,tag,c,24,True,'start')
    save('14-mirror',473,'Axial moment for two mirror launches. Solid A012 and dashed A013 peak in opposite directions at 0.58.')

    # Match the orientation of figure 7. Site 3 (−X) projects towards Thunder.
    unit=axes@TIME_VIEW.T/sqrt(2/3)
    samples=[int(np.flatnonzero(np.isclose(time,t,rtol=0,atol=1e-10))[0]) for t in (.58,53.05)]
    scale=np.max(np.abs(j[samples]))
    for x,n in zip([164,476],samples):
        P=[x,185]+127*unit
        label(x,40,f't = {time[n]:.2f}',ink,24,True)
        for k,f in enumerate(j[n]):
            a,b=P[k%6],P[(k+1+k//6)%6]
            if f<0:
                a,b=b,a
            width=2+4*sqrt(abs(f)/scale)
            arrow(a,b,teal if f>0 else rust,width,.5,19)
        for k,p in enumerate(P):
            dot(p,ink,7,white if k%2 else ink,2.8)
        neg=int((j[n]<0).sum())
        assert neg==(5 if n==samples[0] else 0)
        label(x,348,'5 run backwards' if neg else 'All 12 agree',rust if neg else teal,22,True)
        label(x,387,f'M = {moment[n]:.6f}',sub,22)
    site_key(449)
    save('15-bonds',481,'Bonds drawn on one scale. Five currents oppose the turn at 0.58 and all twelve agree at 53.05.')

    waist=table(folder+'waist.csv')
    assert np.allclose(time[full],[float(r['t']) for r in waist],atol=1e-10,rtol=0)
    up=b1.imag[:,1::2].sum(axis=1)
    down=b1.imag[:,::2].sum(axis=1)
    net=up-down
    for key,vals in [('up',up),('down',down),('waist_up',net),('moment',moment)]:
        assert np.allclose(vals[full],[float(r[key]) for r in waist],atol=1e-12,rtol=0)
    for step in (1,2):
        for k in range(6):
            key=f'J_{k}_to_{(k+step)%6}'
            values=j[full,6*(step-1)+k]
            np.testing.assert_allclose(values,[float(r[key]) for r in waist],rtol=0,atol=1e-12)
    for i,(x,t) in enumerate([(165,53.05),(475,76.18)]):
        n=round(t*400)
        assert np.isclose(time[n],t,rtol=0,atol=1e-10) and full[n] and np.all(j[n]>0)
        assert np.all(net[full][slice(0,28) if i==0 else slice(28,None)]*(-1)**i>0)
        label(x,41,f't = {t}',ink,24,True)
        side_view(x,186,141)
        c=teal if net[n]>0 else rust
        a,b=[x,211],[x,161]
        if net[n]<0:
            a,b=b,a
        line(a,b,paper,18)
        arrow(a,b,c,6,.80,20)
        for y,title,value in [(356,'Up',up[n]),(395,'Down',down[n])]:
            label(x-116,y,title,sub,22,False,'start')
            label(x+116,y,f'{value:.6f}',ink,23,False,'end')
        line([x-117,415],[x+117,415])
        label(x-116,454,'Net',c,24,True,'start')
        label(x+116,454,f'{net[n]:+.6f}'.replace('-','−'),c,24,True,'end')
    site_key(518)
    save('16-waist',548,'Net current on the six connecting bonds points up at 53.05 and down at 76.18.')


def site_key(y):
    for x,title,fill in [(66,'Upper triangle',ink),(375,'Lower triangle',white)]:
        dot([x,y-8],ink,7,fill,2.8)
        label(x+23,y,title,ink,22,False,'start')


def side_view(x,y,r):
    # Project the same six vertices in side view. Both triangles keep their
    # actual orientations and each upper vertex meets two lower vertices.
    p=project(axes,x,y,r,pi/6,.28)
    assert np.all(axes.sum(axis=1)==[1,-1,1,-1,1,-1])
    for i in range(6):
        line(p[i],p[(i+1)%6],'#7795a4',2.4,'6 6')
    for k in (0,1):
        poly(p[k::2],mint if k==0 else '#e6edf1',teal,3)
    for i,pt in enumerate(p):
        dot(pt,ink,7,white if i%2 else ink,3)


def hypothesis():
    label(160,42,'Six measured sites',ink,23,True)
    label(480,42,'Proposed flow',ink,23,True)
    line([320,28],[320,408])
    side_view(160,226,157)
    # One smooth illustrative curve per strand, continuous through the waist.
    for level in np.linspace(-1,1,9):
        r=14+100*level**2
        y=226+140*level
        fig.append(f'<ellipse cx="480" cy="{y:.2f}" rx="{r:.2f}" ry="{.17*r:.2f}" fill="none" stroke="{faint}" stroke-width="1.8"/>')
    for angle in np.arange(3)*2*pi/3:
        path=[]
        for t in np.linspace(-1,1,241):
            r=14+100*t*t
            x=480+r*cos(angle+5*t)
            y=226+140*t+.17*r*sin(angle+5*t)
            path.append(f'{x:.2f},{y:.2f}')
        fig.append(f'<polyline points="{" ".join(path)}" fill="none" stroke="{rust}" stroke-width="2.8" stroke-dasharray="7 6"/>')
    label(160,410,'Discrete model',teal,22,True)
    label(480,410,'Hypothesis',rust,22,True)
    save('17-hourglass',443,'The model samples just six sites. The dashed hourglass is a hypothesis about flow in between.')


if __name__=='__main__':
    changes()
    solids()
    readings()
    motion()
    hypothesis()
