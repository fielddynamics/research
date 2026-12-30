"""Generate the four-page guide with live Node traces and ReportLab.
Usage: python folded_report.py GFD-Folded.pdf
"""
import json
import subprocess
from pathlib import Path
import sys
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit

for n, file in [('R','dejavu/DejaVuSans'), ('B','dejavu/DejaVuSans-Bold'),
                ('S','noto/NotoSerif-Regular'), ('M','dejavu/DejaVuSansMono')]:
    fm.registerFont(TTFont(n, '/usr/share/fonts/truetype/'+file+'.ttf'))
ink, teal, rust, grey, pale, fog, white, rule = map(HexColor, [
    '#102D3D','#006D68','#B24423','#446273','#E5F3EE','#F1F5F6','#FFFFFF','#C8D8D9'])
c = Canvas(sys.argv[1], pagesize=(612,792), invariant=1)
c.setTitle('The four hidden modes')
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
    txt(48,765,'FIELD LAB     /     FOLDED CUBE',8,'B',grey)
    txt(564,765,f'0{n}    /    04',9,'B',teal,'right')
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

def trial(i):
    data=subprocess.check_output(['node','experiments.js','folded',str(i)],cwd=Path(__file__).resolve().parent)
    return json.loads(data)

def plot(x,y,w,height,series,labels):
    for value in (0,.25,.5,.75,1):
        yy=y+height*(1-value)
        line(x,yy,x+w,yy)
        txt(x-8,yy+3,f'{value:g}',9,'R',grey,'right')
    for i,label in enumerate(labels):
        mid(x+w*i/(len(labels)-1),y+height+17,label,9,'R',grey)
    for vals,color,lw in series:
        path=c.beginPath()
        for i,v in enumerate(vals):
            xx=x+w*i/(len(vals)-1)
            yy=792-y-height*(1-v)
            if i==0: path.moveTo(xx,yy)
            else: path.lineTo(xx,yy)
        c.setStrokeColor(color)
        c.setLineWidth(lw)
        c.drawPath(path)

def key(x,y,text,color):
    line(x,y-4,x+17,y-4,color,2.2)
    txt(x+22,y,text,9,'R',color)

head(1,'01   /   FINDING','The four hidden modes')
para(137,'The two missing directions exist in the original GFD cell. Together with two other modes they reproduce the motion of a folded trigram cube. They live in a sector where the two chambers agree and every parent amplitude stays zero.',size=12,lead=18)
box(48,204,516,78,ink)
mid(306,236,'1  +  3     •     one uniform mode and three contrasts',16,'S',white)
mid(306,262,'Energy 1 for the uniform mode. Energy 5 for all three contrasts.',10,'R',white)
sub(319,'What the earlier measurement missed')
para(344,'The earlier experiment compared a visible field at energies 2 and 6 against a signed reference at 5. The cell has only one energy-6 mode. A different sector carries the full quartet one energy unit lower. The gap stays at four, so the internal power cycle is identical. Interference with an external reference can tell the two sectors apart.')
key(78,438,'Marked pair',teal)
key(216,438,'Each of three other pairs',rust)
key(414,438,'All parents',grey)
axis=trial(0)['series']
plot(78,457,471,119,[(axis[i]['values'],color,2) for i,color in [(0,teal),(1,rust),(3,grey)]],['0','π/4','π/2','3π/4','π'])
para(627,'Start with one pair of opposite trigram vertices. At π/4 all four pairs have one quarter of the power. The initial pair returns to full power at π/2. The two independent contrasts among the unmarked pairs require a separate launch.',size=10.5,lead=15)
para(702,'Field Lab v7    Open Experiments → Folded cube. All curves use dimensionless model time and unit total power.',size=10,lead=14,color=teal)
c.showPage()

head(2,'02   /   CONSTRUCTION','From six lines to four amplitudes')
para(136,'Pair corresponding lines of two I Ching trigrams to form three digits in base four. The odd entries of Yang Hui’s triangle select 24 words containing three distinct digits. Append the missing digit and give each word the sign of its permutation.')
sub(220,'Three preparations with identical initial parent sums')
para(246,'Choose a unit contrast between two labels. Group the signed records by their missing face or by their first digit. Then complete the first-digit pattern by adding the corresponding signed differences on the base tiles.')
for i,(title,power,desc) in enumerate([('Missing face',1/12,'1/12'),('First digit',.75,'3/4'),('With base correction',1,'1')]):
    y=324+36*i
    txt(48,y+4,title,11,'B')
    box(203,y-8,300,14,fog)
    box(203,y-8,300*power,14,teal)
    txt(517,y+4,desc,11,'B',teal)
para(429,'Bars show the fraction of power that stays invisible to the parent read for all time. The other components can appear in the parent amplitudes as the cell evolves.',size=10,lead=14,color=grey)
sub(499,'Why the base correction is fixed')
para(526,'Call the two signed patterns X and C, and the base differences B. Direct application of the Hamiltonian H to C produces an unwanted −2X. Applying H to B produces +4X. Combining two copies of C with one of B cancels this contribution exactly.')
banner(593,'G = 2C + B                HG = G (5I − J)',15)
para(672,'J has every entry equal to one. The folded cube has adjacency J − I, so its negative plus four times the identity gives the measured generator. An exact rank test leaves room for just four hidden directions with matching chambers. G supplies all four.',size=10.5,lead=15)
c.showPage()

head(3,'03   /   RECURSION','When the energy gap closes')
para(136,'A repeated Pascal sign supplies a way to follow the four labels into the next child mesh. The deeper mesh uses the shared-edge law of Study 19. Each subdivision quadruples the number of tiles and retains the four origin components.')
sub(217,'Exact counts of independent modes')
table(237,['Depth','Coordinates','E = 1','E = 2','E = 5','E = 6'],[
    ['1','132','1','6','6','1'],['2','516','0','0','0','9'],['3','2,052','0','0','0','0']],[60,136,262,337,412,487])
para(375,'At depth two the nine modes at energy 6 include four with matching chambers. Moving the same sign rule to the last two child labels constructs all four. They now rotate at one frequency. Without a gap, their relative phases no longer cycle.')
para(446,'Each of these patterns cancels inside every quartet of children. Copying a parent state uniformly into its children gives zero overlap. Waiting longer under the linear Hamiltonian cannot change this.')
sub(533,'Two different meanings of recursion')
para(559,'Refining the binary record selects a signed face by the XOR of the suffix digits. Summing over hidden suffixes with normalized probabilities yields four equally weighted outcomes. This counting rule does not determine a hopping rate.')
para(630,'Refining the physical mesh changes the Hamiltonian. For the signed child pattern studied here, an interior residual of 2/√n guarantees four or more energies close to 4 as the edge resolution n grows. For bounded times the quartet approaches a common phase.')
para(706,'We compared the mesh with the original calculation through 32,772 coordinates. Exact multiplicity counts above cover depths 1 through 3.',size=10,lead=14,color=grey)
c.showPage()

head(4,'04   /   TRANSPORT','One bond or four?')
para(134,'Prepare a circulating combination of the two transverse modes. The TIME loop carries √3/8 and each other loop carries −√3/24. Reversing the winding flips those currents while preserving the site powers.')
sub(210,'What an empty neighbor receives')
para(236,'With one resolved port, 8/11 of this preparation stays on the source. Opening all four ports lets the same input reach all four neighbors. The comparison below uses the same weak coupling and time horizon in both runs.')
# Recompute the pair at the star settings rather than overlay unequal times.
star=trial(5)
script="""
const {Engine}=require('./engine')
const e=new Engine({seed:'helix',count:2,kappa:.025,interface:'resolved'})
console.log(JSON.stringify(Array.from({length:101},(_,j)=>{
  if(j)e.step(+process.argv[1])
  return e.measure().cells[1]
})))
"""
pair=json.loads(subprocess.check_output(['node','-e',script,str(star['x'][1])],cwd=Path(__file__).resolve().parent))
key(75,308,'Four neighbors combined',teal)
key(261,308,'One neighbor',rust)
key(415,308,'One-port cap',grey)
plot(78,329,472,129,[(star['series'][0]['values'],teal,2.2),(pair,rust,2.2),([3/11]*101,grey,1)],['0','59.9','119.8','179.7','239.6'])
mid(310,496,'Model time   /   κ = 0.025',9,'B',grey)
para(525,'At time 239.6 the four neighbors hold 99.95% of the initial power. The marked port receives 0.58% and each other port receives 33.12%. At the same weak coupling the two-cell system approaches its own 27.27% ceiling much later, around time 1,645.',size=10.5,lead=15)
sub(601,'How a contact force changes visibility')
para(627,'With the optional vacancy law active in an isolated cell, only the uniform signed mode stays inside the quartet. The other states start leaking power at order t². Parent power appears later, at order t⁶. This gives two separate measurements of the effect.')
para(702,'See FOLDED.md in the companion archive for the exact hypotheses, derivations, six investigations, source studies and reproduction commands.',size=10,lead=14,color=grey)
c.showPage()
c.save()
