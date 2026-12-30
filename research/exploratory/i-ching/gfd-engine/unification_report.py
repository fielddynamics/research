"""Render the illustrated note. Run after trigram_bridge.py --csv signal.csv.
Requires ReportLab, DejaVu Sans and Noto Serif. See UNIFICATION.md for the proofs.
"""
import csv
from math import sin, pi, sqrt
from pathlib import Path
import sys
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit

with Path(sys.argv[1]).open() as stream:
    observations = [r for r in csv.DictReader(stream) if float(r['g']) == 0]
assert len(observations) == 257
for n, file in [('R','dejavu/DejaVuSans'), ('B','dejavu/DejaVuSans-Bold'),
                ('S','noto/NotoSerif-Regular'), ('M','dejavu/DejaVuSansMono')]:
    fm.registerFont(TTFont(n, '/usr/share/fonts/truetype/'+file+'.ttf'))
ink, teal, rust, grey, pale, fog, white, rule = map(HexColor, [
    '#102D3D','#006D68','#B24423','#446273','#E5F3EE','#F1F5F6','#FFFFFF','#C8D8D9'])
c = Canvas(sys.argv[2], pagesize=(612,792), invariant=1)
c.setTitle('From six lines to a cubic current')
c.setAuthor('GFD Field Lab')
def txt(x,y,s,size=11,font='R',color=ink,align='left'):
    width=fm.stringWidth(s,font,size)
    offset={'center':.5,'left':0,'right':1}[align]*width
    if x-offset < 27 or x+width-offset>585:
        raise ValueError((x,y,width,s))
    c.setFillColor(color)
    c.setFont(font,size)
    c.drawString(x-offset,792-y,s)
def mid(x,y,s,size=11,font='R',color=ink):
    txt(x,y,s,size,font,color,'center')
def para(y,s,x=48,width=516,size=11,lead=16,color=ink):
    for line in simpleSplit(s,'R',size,width):
        txt(x,y,line,size,'R',color)
        y+=lead
    return y
def box(x,y,w,h,col=fog):
    c.setFillColor(col)
    c.rect(x,792-y-h,w,h,stroke=0,fill=1)
def line(x,y,u,v,col=rule,lw=.85):
    c.setStrokeColor(col)
    c.setLineWidth(lw)
    c.line(x,792-y,u,792-v)
def dot(x,y,r=4,col=teal):
    c.setFillColor(col)
    c.circle(x,792-y,r,fill=1,stroke=0)
def head(n,tag,title):
    txt(48,42,'GFD    /    MATHEMATICAL RESEARCH',9,'B',teal)
    txt(564,42,tag,9,'B',grey,'right')
    line(48,56,564,56)
    txt(48,103,title,26,'S')
    line(48,744,564,744)
    txt(48,765,'FIELD LAB     /     SIGNED PASCAL SHELL',8,'B',grey)
    txt(564,765,f'0{n}    /    05',9,'B',teal,'right')
def sub(y,s):
    txt(48,y,s,14,'B',teal)
def banner(y,s,n=15):
    box(48,y,516,47,pale)
    mid(306,y+29,s,n,'R',teal)
def table(y,headers,rows,columns):
    box(48,y,516,27,ink)
    for a,x in zip(headers,columns):
        txt(x,y+18,a,9,'B',white)
    for n,row in enumerate(rows):
        p=y+27*(1+n)
        if n%2==0: box(48,p,516,27,fog)
        for j,(a,x) in enumerate(zip(row,columns)):
            txt(x,p+18,a,10,'B' if j==0 else 'R',teal if j==0 else ink)

head(1,'01    /    RESULT','From six lines to a cubic current')
para(137,'A signed pattern in the I Ching register picks out a walk on a trigram cube. Two modes of that walk survive exactly in the isolated GFD cell. Their interference predicts how a current can change between runs with identical site powers.',size=12,lead=18)
box(48,208,516,71,ink)
mid(306,239,'ΔJ(t)  =  sin³(t) / √2',21,'R',white)
mid(306,262,'Difference between two runs on any one of the eight oriented face loops',9.5,'R',white)
txt(48,313,'CURRENT DIFFERENCE',9,'B',grey)
line(341,309,362,309,teal,2.3)
txt(369,313,'Cube law',9,'R')
dot(443,309,3,rust)
txt(452,313,'Engine samples',9,'R')
for value,label in [(.70710678,'+0.707'),(0,'0'),(-.70710678,'−0.707')]:
    y=419-103*value
    line(99,y,553,y,rule if value else grey)
    txt(89,y+3,label,9,'R',grey,'right')
for j,a in enumerate(['0','π/2','π','3π/2','2π']):
    x=99+j*113.5
    mid(x,514,a,10,'R',grey)
    line(x,339,x,495,rule,.45)
for k in range(256):
    def loc(i):
        return 99+i*454/256,419-103*sin(i*pi/128)**3/sqrt(2)
    line(*loc(k),*loc(k+1),teal,2.4)
for k,r in enumerate(observations):
    if k%8==0: dot(99+k*454/256,419-103*float(r['A0']),2.6,rust)
mid(326,534,'Model time',9,'B',grey)
para(562,'One source loop is shown at every eighth sample. Across 257 times and eight loops, the largest difference between the engine and independent cube calculation was below 3 × 10⁻¹⁵.',size=10,lead=14,color=grey)
sub(624,'What the experiment changes')
para(649,'Each run starts with equal power in an outer base pattern and a signed Pascal pattern. Reverse only the Pascal sign. Both runs have the same parent amplitudes at all times. At π/2 their currents are opposite, each with magnitude 1/(2√2).')
para(714,'Scope    One linear cell, native hopping, dimensionless units and a prepared relative sign.',size=9.8,color=teal)
c.showPage()

head(2,'02    /    ADDRESS MAP','Which six-line patterns matter?')
para(135,'Read solid as 1 and broken as 0, bottom to top. Pair corresponding positions in the lower and upper trigrams. The three resulting digits give a word in the 64-address GFD register.')
box(48,195,516,145,fog)
for i,b in enumerate('011101'):
    y=313-17*i
    color=teal if i<3 else rust
    if b=='1': line(74,y,151,y,color,6)
    else:
        line(74,y,105,y,color,6)
        line(120,y,151,y,color,6)
    mid(169,y+3,b,10,'M',color)
txt(194,232,'Fire    101',11,'B',rust)
txt(194,288,'Wind    011',11,'B',teal)
line(295,214,295,322)
txt(316,227,'PAIR BY POSITION',9,'B',grey)
txt(316,255,'01     10     11',15,'M')
txt(316,278,' 1      2      3',15,'M',teal)
txt(316,312,'Missing 0   /   sign −1   /   tile 012',10,'R')
sub(377,'An odd-entry test from Yang Hui’s triangle')
para(402,'For trigram integers a and b, inspect the four combinations of rows a, 7−a and columns b, 7−b. Outside entries count as zero. A binomial entry is odd exactly when every 1 in its column is also a 1 in its row. Each reflection therefore tests for one absent paired digit.')
for row in range(8):
    from math import comb
    for col in range(row+1):
        x,y=148+(col-row/2)*24,482+row*21
        odd=comb(row,col)%2
        dot(x,y,9,teal if odd else fog)
        mid(x,y+3,str(comb(row,col)),8,'B',white if odd else grey)
mid(148,658,'Odd entries in teal',9,'R',grey)
txt(275,491,'64',19,'S',teal)
txt(319,490,'words from six binary lines',11)
txt(275,535,'24',19,'S',teal)
txt(319,534,'words have one absent digit',11)
txt(275,579,'12',19,'S',teal)
txt(319,578,'pairs meet at buried contacts',11)
para(613,'A selected word has three distinct digits. The weights 4, 2 and 1 go to different tips. This maximizes the multinomial at 105.',x=275,width=284,size=10.5,lead=15)
para(692,'Word 123 and its partner 120 exchange the last digit and missing face. Their signs come from the parity of the completed permutation. This orientation is a separate choice.',size=10.5,lead=15,color=grey)
c.showPage()

head(3,'03    /    OPERATOR','Where the cube enters')
para(135,'Group the signed words χ into the four columns of X by missing face. Each has six nonzero entries, all ±1. With d = (1, −1, −1, −1) and U = I − ddᵀ/2, let ℱ be the threefold tensor product of U in word order.')
banner(195,'ℱ X = −X U                (I + 2ℱ) Y = Y A₄')
para(266,'The alternating sign transforms by the determinant of U, which is −1. Choose Y by dividing X by √6 and negating its last three columns. The resulting A₄ has ones off the diagonal and zeros on it.')
box(48,322,516,167,fog)
pts=[(83+88*(i&1)+48*((i>>2)&1),451-83*((i>>1)&1)-24*((i>>2)&1)) for i in range(8)]
for i,p in enumerate(pts):
    for b in [1,2,4]:
        if i<(i^b): line(*p,*pts[i^b],grey,1.25)
for i,p in enumerate(pts):
    dot(*p,6,rust if i in (0,7) else teal)
mid(83,473,'000',9,'B',rust)
txt(234,348,'111',9,'B',rust)
txt(278,350,'FOLD OPPOSITE CORNERS',9,'B',grey)
para(376,'Each vertex has one neighbor in each of the other three antipodal pairs. Equal amplitudes within each pair therefore give A₄.',x=278,width=269,size=10.5,lead=15)
dot(283,443,4,rust)
txt(295,447,'q₀    normalized sum of the marked pair',9.5)
dot(283,467,4,teal)
txt(295,471,'q₁    normalized sum of the other six',9.5)
sub(526,'The exact two-mode reduction')
para(551,'Let H be the cell Hamiltonian. Use W for the normalized outer base and Z for the central base. The signed shell S has energy 5. All three reverse sign across chambers. In (W, Z), 5I − H equals cube adjacency on (q₀, q₁).')
banner(608,'W  ↦  √3 Z                     Z  ↦  √3 W + 2 Z',14)
para(684,'The folded cube has three modes of eigenvalue −1. They would require three cell modes at energy 6. Exact elimination on the 132-coordinate Hamiltonian gives only one, so two matched modes are the maximum at this shift.',size=10.5,lead=15,color=grey)
c.showPage()

head(4,'04    /    GEOMETRY','Why the same two numbers appear')
para(135,'Take word 123 with missing face 0. Tetrahedral tips have squared length 3 and mutual dot product −1. The active bonds select Y₁ = (v₁ − v₀)/4 and Y₂ = (v₁ − v₃)/4. Their lengths are equal. All 24 ordered records give the same triangle.')
box(48,197,516,173,fog)
ox,oy=86,283
a,b=202,67
line(ox,oy,a,oy-b,teal,2)
line(ox,oy,a,oy+b,teal,2)
line(a,oy-b,a,oy+b,grey,1.5)
line(ox,oy,a,oy,rust,2)
line(a,oy,a,oy-b,rust,2)
for x,y,name in [(a,oy-b,'Y₁'),(a,oy+b,'Y₂'),(a,oy,'P')]:
    dot(x,y,4,teal if name!='P' else rust)
    txt(x+12,y+4,name,11,'B')
dot(ox,oy,3,ink)
txt(68,287,'O',10,'B')
box(110,275,26,16,fog)
mid(123,286,'60°',9,'B')
txt(181,256,'D',11,'B',rust)
txt(269,228,'P    /    CONTACT MIDPOINT',9,'B',teal)
txt(269,253,'P = (Y₁ + Y₂)/2         ‖P‖² = 3/8',13)
txt(269,299,'D    /    TANGENT HALF-DIFFERENCE',9,'B',teal)
txt(269,324,'D = (Y₁ − Y₂)/2         ‖D‖² = 1/8',13)
sub(406,'Compare both vectors, including their angle')
para(432,'In the engine the six active bonds of each loop give a response vector L = W/√2. On the two base modes K = (H − 4I)/2 is a reflection. L and KL have the same squared lengths and dot product as the endpoints. This fixes an isometry for each flag.')
table(492,['Component','Walsh power / 48','Geometry','Peak difference²'],[
    ['Half-sum','18 / 48','3 / 8','3 / 8   at energy 6'],
    ['Half-difference','6 / 48','1 / 8','1 / 8   at energy 2']],[59,209,354,443])
para(602,'The signed register maps L to −ℱχ/√48 and KL to χ/√48. Their half-sum and half-difference are precisely the two Walsh projections up to a sign and normalization. The same split follows from row three of the Chinese triangle. The marked antipodal sum keeps the even weights 0 and 2, with multiplicities 1 and 3.')
para(697,'The contact is a limit of recursive positions. At depth three the center still has squared radius 35/64. The equality compares dimensionless quantities in this model.',size=10,lead=15,color=grey)
c.showPage()

head(5,'05    /    EXPERIMENT','What one loop can reveal')
para(134,'The three commuting bit flips contribute cos t for an unchanged bit and −i sin t for a flipped bit. A return to the marked pair can stay at the same vertex or go to its complement. Both paths contribute to the amplitude.')
banner(195,'cos³ t + i sin³ t  =  (3 exp(it) + exp(−3it)) / 4',14)
para(267,'Its imaginary part divided by √2 is the measured difference for W. For a real unit base αW + βZ, repeat the experiment with opposite signs of S. Two readings of the difference on one loop recover the base amplitudes.')
box(48,322,516,48,ink)
mid(306,352,'α = √2 ΔJ(π/2)            β = [α − 4 ΔJ(π/4)] / √3',14,'R',white)
sub(410,'Attach an empty neighbor')
para(435,'The identical preparation with W now probes port 0 at unit coupling. The table gives the largest errors over 129 times up to π/2. Parent error is the norm of the difference between runs. Current error compares source loops with the cubic law.')
table(493,['Interface','Parent error','Current error','Base recovery error'],[
    ['Disconnected','< 10⁻¹⁴','< 10⁻¹⁴','< 10⁻¹⁴'],
    ['Uniform','< 10⁻¹⁴','0.0153','0.0483'],
    ['Resolved','0.0477','0.1156','0.1843']],[59,196,316,444])
para(626,'Uniform averaging hides the signed pattern but changes the common field. Resolving the children makes the sign visible to the parent. In the isolated cell, a positive vacancy force instead changes the onset from cubic to linear.',size=10.5,lead=15)
para(699,'Sources and checks    See UNIFICATION.md in the companion archive for the original GFD studies, exact identities, counterexamples and reproduction commands.',size=10,lead=15,color=grey)
c.showPage()
c.save()
