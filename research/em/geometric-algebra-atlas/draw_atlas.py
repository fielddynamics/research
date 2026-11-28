"""Editable vector reconstructions of supplied reference geometries. Idealized, no raster tracing."""
from pathlib import Path
import math
import numpy as np
from xml.sax.saxutils import escape
ROOT=Path(__file__).parent; OUT=ROOT/'figures'; OUT.mkdir(exist_ok=True)
INK='#20384b'; BLUE='#245d85'; TEAL='#258779'; GOLD='#c49348'; LIGHT='#edf3f0'; PAPER='#fbfaf6'; PURPLE='#76619b'

def pt(r,t,c=(400,390)):
    return (c[0]+r*math.cos(t),c[1]+r*math.sin(t))
def ring(n,r,c=(400,390),a=-math.pi/2): return [pt(r,a+2*math.pi*i/n,c) for i in range(n)]
def pstr(p): return ' '.join(f'{x:.3f},{y:.3f}' for x,y in p)
def poly(p,fill='none',stroke=INK,w=2,opacity=1):return f'<polygon points="{pstr(p)}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" opacity="{opacity}" stroke-linejoin="round"/>'
def line(a,b,stroke=INK,w=2,dash=''):return f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{stroke}" stroke-width="{w}" {f"stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>'
def circle(c,r,fill='none',stroke=INK,w=2):return f'<circle cx="{c[0]}" cy="{c[1]}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>'
def path(d,fill='none',stroke=INK,w=2):return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def star(c,r,a=-math.pi/2,fill=LIGHT,stroke=BLUE):return poly([pt(r if i%2==0 else r/math.sqrt(3),a+i*math.pi/6,c) for i in range(12)],fill,stroke,2)
def dual(c,r,a=-math.pi/2):return poly(ring(3,r,c,a),'none',BLUE,3)+poly(ring(3,r,c,a+math.pi/3),'none',PURPLE,3)
def cube(c,r,full=False,a=-math.pi/2):
    v=ring(6,r,c,a); x=poly(v,'#e4edf1',INK,3)
    for i in range(0,6,2): x+=poly([c,v[i],v[(i+1)%6],v[(i+2)%6]], [ '#e0ebec','#f5e9d3','#dde6f3'][i//2],INK,2.5)
    if full:
        for i in range(1,6,2): x+=line(c,v[i],INK,1.4,'6 4')
    return x

def save(slug,title,sub,body):
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="800" height="840" viewBox="0 0 800 840" role="img" aria-label="{escape(title)}"><title>{escape(title)}</title><desc>{escape(sub)}. Idealized reference reconstruction.</desc><rect width="800" height="840" rx="16" fill="{PAPER}"/><text x="36" y="43" font-family="sans-serif" font-size="24" font-weight="700" fill="{INK}">{escape(title)}</text><text x="36" y="69" font-family="sans-serif" font-size="14" fill="{BLUE}">{escape(sub)}</text><g>{body}</g><path d="M36 784H764" stroke="#c7d1d0"/><text x="36" y="811" font-family="sans-serif" font-size="13" fill="{INK}">GFD / GEOMETRIC ALGEBRA ATLAS</text><text x="764" y="811" text-anchor="end" font-family="sans-serif" font-size="12" fill="{BLUE}">IDEALIZED VECTOR STUDY</text></svg>'''
    (OUT/(slug+'.svg')).write_text(svg)

# 01: five large stars, satellites and smaller central star; exact fivefold candidate, not fitted.
b=''; c=(400,427)
for j,p in enumerate(ring(5,223,c,-math.pi/2+math.pi/5)):
    a=math.atan2(p[1]-c[1],p[0]-c[0]); b+=star(p,116,a, '#e8e2f0',PURPLE)
    for t in range(5):
        q=pt(121,a+(t-2)*math.pi/3,p); b+=star(q,34,a+(t-2)*math.pi/3,'#f2e8d7',GOLD)
b+=star(c,91,-math.pi/2,'#d9eeea',TEAL)
save('01-recursive-star-cluster','01 / Recursive star cluster','Five peripheral modules · nested six-point motifs',b)
# 02: star, cube lines, six outer circles + paired loops.
c=(400,427); R=225; v=ring(6,R,c)
b=''
for i,p in enumerate(v):
    b+=circle(p,117,'none',GOLD,2.5)+circle(p,54,'#f4e8d5',GOLD,2)
    q=v[(i+1)%6]
    for f in (.34,.66):
        pos=tuple((1-f)*np.array(p)+f*np.array(q)); b+=circle(pos,32,'none',TEAL,7)
b+=dual(c,R)+cube(c,R,False)
# preserve visible star strokes over three rhombi
b+=dual(c,R)
save('02-stellated-circular-envelope','02 / Stellated circular envelope','Dual triangles · inner rhombi · six circular lobes',b)
# 03: reference-inspired block glyph, six notched outer sectors around central isometric cube.
c=(400,423); R=310; b=poly(ring(6,R,c,0),'#e5eeed',TEAL,5)+poly(ring(6,R-14,c,0),'none',INK,2)
# polygon outline of a stepped six-arm block (rotation repeats), visual rather than asserted exact cube.
for i in range(6):
    t=i*math.pi/3; p=[pt(r,t+a,c) for r,a in [(150,-math.pi/6),(231,-math.pi/6),(250,-.12),(209,0),(250,.12),(231,math.pi/6),(150,math.pi/6)]]
    b+=poly(p,['#c9dce3','#c1d9d2','#e4d4b2'][i%3],INK,2)
b+=cube(c,154,False,0)
save('03-hexagonal-block-wireframe','03 / Hexagonal block wireframe','Stepped silhouette · central isometric cube candidate',b)
# 04 exact trisected cube projection.
c=(400,421); v=ring(6,274,c); b=''
for i,p in enumerate(v):
    q=v[(i+1)%6]; b+=line(c,p,INK,2)+line(p,q,INK,2)
    for a,z in [(c,p),(p,q)]:
        for f in (1/3,2/3): b+=poly(ring(6,21,tuple((1-f)*np.array(a)+f*np.array(z))),'#dcece8',TEAL,2)
for i,p in enumerate(v):b+=poly(ring(6,45,p),'#e0eaf3',BLUE,3)
b+=poly(ring(6,48,c),'#e8e2f0',PURPLE,3)
save('04-trisected-cube-network','04 / Trisected cube network','Seven visible junctions · twenty-four intermediate nodes',b)
# 05 and 08 same geometry, separate catalog records.
c=(400,423); b=circle(c,319,'#f0e5d2',GOLD,2)+poly(ring(6,257,c,0),'#dce6d9',INK,2)
v=ring(6,257,c,0); inner=ring(6,132,c,0)
for p in inner:b+=circle(p,75,'none',TEAL,2.3)
for i,p in enumerate(v):
    b+=circle(p,55,PAPER,INK,2.5)+circle(pt(20,i*math.pi/3,p),48,'#e8eee4',TEAL,1.4)
    b+=line(c,p,BLUE,1.4)
b+=dual(c,257,0)+circle(c,61,'#f5e9d3',GOLD,3)
save('05-sixfold-flower','05 / Sixfold flower','Inner circular ring · six peripheral crescents',b)
save('08-sixfold-flower-repeat','08 / Sixfold flower — repeated reference','Same construction as plate 05 · independent catalogue record',b)
# 06: outer star, 3 triangular clusters of 4 rows, curved central triangular region.
c=(400,422); R=316; b=circle(c,R+5,'#f3e5cc',GOLD,3)+dual(c,R)
v=ring(6,R,c); b+=poly([v[0],v[2],v[4]],'#f0e5d0',BLUE,2.4)+poly([v[1],v[3],v[5]],'#e7eee5',PURPLE,2.4)
# top-left/top-right/bottom triangular arrays oriented toward center. Up/down curved triangular motifs.
def curved_tri(c,r,a):
    v=ring(3,r,c,a); d=f'M{v[0][0]} {v[0][1]}'
    for i in range(3):
        p=np.array(v[i]); q=np.array(v[(i+1)%3]); m=.60*(p+q)/2+.40*np.array(c);d+=f'Q{m[0]} {m[1]} {q[0]} {q[1]}'
    return path(d+'Z','#d2e4df',TEAL,1.6)
for j,(center,a) in enumerate([((280,341),0),((520,341),0),((400,551),0)]):
    # 4+3+2+1 row arrangement; spacing 43, centered on each cluster.
    for row in range(4):
        for k in range(4-row):
            x=(k-(3-row)/2)*48;y=(row-1.4)*42; x,y=x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a)
            b+=curved_tri((center[0]+x,center[1]+y),27,-math.pi/2+a)
# central curvilinear separator
p0=(400,263); p1=(557,493); p2=(243,493)
b+=path(f'M{p0[0]} {p0[1]} Q416 428 {p1[0]} {p1[1]} Q400 435 {p2[0]} {p2[1]} Q384 428 {p0[0]} {p0[1]}Z','#f1dfbb',GOLD,2.5)
save('06-trihexagonal-refinement','06 / Trihexagonal refinement','Dual triangles · three four-row motifs · central curved separator',b)
# 07 twelve spokes, three-sector circles, double crescents, central 12-segment annulus.
c=(400,420); b=circle(c,128,'#f2e8d2',GOLD,2.5)+circle(c,47,'#e6cc99',GOLD,2)
for i,t in enumerate(np.linspace(-math.pi/2,3*math.pi/2,12,endpoint=False)):
    a=t-math.pi/12;b1=t+math.pi/12
    b+=poly([pt(55,a,c),pt(119,a,c),pt(119,b1,c),pt(55,b1,c)],'#ddebe7',TEAL,1.8)
    b+=circle(pt(88,t,c),7,'#e8d6aa',GOLD,1.1)
    inn=pt(178,t,c); outer=pt(290,t,c)
    b+=line(pt(128,t,c),outer,INK,2.5)+circle(inn,34,'#e6eee8',TEAL,2)+circle(outer,37,'#e6eee8',TEAL,2)
    b+=circle(pt(12,t+math.pi,inn),13,'#e8d6aa',GOLD,1.3)
    for off in (0,2*math.pi/3,4*math.pi/3):
        b+=line(outer,pt(36,t+off,outer),BLUE,1.8)+circle(pt(19,t+off+.6,outer),4,'#e8d6aa',GOLD,1)
    for radius in (45,56):
        p=pt(radius,t+math.pi-.5,outer);q=pt(radius,t+math.pi+.5,outer)
        b+=path(f'M{p[0]} {p[1]} A{radius} {radius} 0 0 1 {q[0]} {q[1]}','none',GOLD,2)
save('07-twelve-direction-junction','07 / Twelve-direction junction','Twelve spokes · two radial registers · three-sector end motifs',b)
# 09: complete a sixfold idealization of cropped ring, not claim hidden content.
c=(400,421); b=circle(c,320,'none',GOLD,3)+circle(c,270,'none',TEAL,2)+circle(c,211,'none',GOLD,3)+cube(c,202)
for t in np.linspace(-math.pi/2,3*math.pi/2,6,endpoint=False):
    p=pt(267,t,c)
    for j in range(3): b+=circle(pt(29,t+j*2*math.pi/3,p),42,'none',TEAL,2)
    b+=curved_tri(p,53,t)
    b+=circle(pt(308,t+math.pi/6,c),8,'#f4e8d5',GOLD,1.6)
save('09-cube-and-trefoil-ring','09 / Cube and trefoil ring','Three visible cube faces · circular threefold motifs',b)
# Synthesis plate 10: six-edge gradient/axial coordinates, actual tetrahedral projection.
c=(400,180); verts=[(400,106),(293,264),(507,264),(400,206)];b=''
for i in range(4):
    for j in range(i+1,4):b+=line(verts[i],verts[j],BLUE,3,'6 4' if j==3 else '')
for i,v in enumerate(verts): b+=circle(v,12,'#dce8ef',BLUE,2)+f'<text x="{v[0]+15}" y="{v[1]-8}" font-size="16" fill="{INK}">s{i+1}</text>'
b+=line((400,282),(400,320),INK,2)+line((208,320),(592,320),INK,2)
for x,col,heading,formula,desc in [(208,BLUE,'Polar differences','D = Bᵀ S','Gradient space · rank 3'),(592,TEAL,'Axial cycles','Aᵢⱼ = sᵢ × sⱼ','Incidence kernel · rank 3')]:
    b+=line((x,320),(x,350),INK,2)+f'<rect x="{x-164}" y="350" width="328" height="133" rx="12" fill="{LIGHT}" stroke="{col}" stroke-width="2"/><text x="{x}" y="381" text-anchor="middle" font-size="19" font-weight="bold" fill="{col}">{heading}</text><text x="{x}" y="420" text-anchor="middle" font-size="24" fill="{INK}">{formula}</text><text x="{x}" y="455" text-anchor="middle" font-size="15" fill="{INK}">{desc}</text>'
b+=line((208,483),(208,520),BLUE,2)+line((592,483),(592,520),TEAL,2)+line((208,520),(592,520),INK,2)+line((400,520),(400,550),INK,2)
b+='<rect x="130" y="550" width="540" height="139" rx="12" fill="#e8e2f0" stroke="#76619b" stroke-width="2"/><text x="400" y="588" text-anchor="middle" font-size="24" fill="#20384b">U = [D  A] / 4</text><text x="400" y="626" text-anchor="middle" font-size="20" fill="#20384b">UᵀU = I₆  ·  J² = −I₆</text><text x="400" y="663" text-anchor="middle" font-size="16" fill="#20384b">Exact polar / axial representation map</text>'
save('10-edge-algebra','10 / Oriented edge algebra','Four directions · six signed links · two orthogonal triplets',b)
# 11 spectral decimation source graph and eliminated two interior nodes.
b='';c=(400,236);v=ring(6,135,c)
for i,p in enumerate(v):
    for a,q in [(c,p),(p,v[(i+1)%6])]:
        b+=line(a,q,INK,2)
        for f in (1/3,2/3): b+=circle(tuple((1-f)*np.array(a)+f*np.array(q)),5,'#e6e9dd',TEAL,1.4)
for p in v+[c]: b+=circle(p,11,'#dce8ef',BLUE,2)
b+='<text x="400" y="409" text-anchor="middle" font-size="17" fill="#20384b">Projected trisection (axial pair coincident)</text>'
for i,x in enumerate([130,310,490,670]):
    if i:b+=line((x-180,470),(x,470),INK,3)
    b+=circle((x,470),19,'#dce8ef' if i in (0,3) else '#dcece8',BLUE if i in (0,3) else TEAL,2)
b+='<text x="400" y="521" text-anchor="middle" font-size="17" fill="#20384b">Eliminate two internal sites per edge</text>'
b+=path('M400 539V568 m-8 -8 l8 8 8 -8','none',INK,2)
b+='<rect x="65" y="578" width="670" height="126" rx="12" fill="#edf3f0" stroke="#258779" stroke-width="2"/><text x="400" y="620" text-anchor="middle" font-size="23" fill="#20384b">K(z) = [(z³ − 4z)I − A] / (z² − 1)</text><text x="400" y="659" text-anchor="middle" font-size="17" fill="#20384b">Exact response on the original 8 vertices</text><text x="400" y="684" text-anchor="middle" font-size="14" fill="#245d85">Projection is not elimination</text>'
save('11-spectral-decimation','11 / Spectral decimation','A recursive edge-response calculation',b)
