"""Vector illustrations for the report. Run after run_checks.py."""
from model import *
from pathlib import Path
from trajectories import loop
root=Path(__file__).parent
def pt(p):
    return '(%.5f,%.5f)'%tuple(p)
xy=np.array([[0,0],[0,0],[5.9,0],[2.95,5.10955]])
def coord(x):
    return np.array([(np.array(x)@s+4)/16 for s in T])@xy
centers=[]
lines=[]
for j in range(16):
    tri=[coord(x) for x in tiles[j]]
    centers.append(np.mean(tri,axis=0))
    color=('sea!18' if chi[j]==1 else 'rust!18' if chi[j]==-1 else 'light' if j<4 else 'black!3')
    lines.append(r'\draw[fill='+color+r',draw=muted!60,line width=.45pt] '+' -- '.join(map(pt,tri))+' -- cycle;')
lines.append(r'\draw[draw=ink!60,line width=1.3pt,line join=round] '+' -- '.join(pt(centers[j]) for j in loop)+' -- cycle;')
for i,m in enumerate(centers):
    label={-1:'$-$',1:'$+$',0:''}[int(chi[i])]
    lines.append(r'\node[inner sep=1.4pt,fill=white,text=ink,font=\sffamily\scriptsize] at '+pt(m)+'{'+str(i//4)+str(i%4)+label+'};')
(root/'face.tex').write_text('\n'.join(lines))
def graph(file,xlabel,ylabel,curves,xticks,yticks,guide=None):
    x0,x1=xticks[0],xticks[-1]
    y0,y1=yticks[0],yticks[-1]
    def project(x,y):return (14.6*(x-x0)/(x1-x0),3*(y-y0)/(y1-y0))
    lines=[r'\begin{tikzpicture}[font=\sffamily\scriptsize,text=muted]',
           r'\node[anchor=west,text=ink] at (0,3.45){'+ylabel+'};']
    for r in yticks:
        a=pt(project(x0,r));b=pt(project(x1,r))
        lines.append(r'\draw[light] '+a+' -- '+b+';'+r'\node[anchor=east] at '+a+'{'+str(r)+'};')
    for r in xticks:
        lines.append(r'\node[anchor=north] at '+pt(project(r,y0))+'{'+str(r)+'};')
    lines.append(r'\node at (7.3,-.63){'+xlabel+'};')
    if guide is not None:
        lines.append(r'\draw[muted,dashed] '+pt(project(x0,guide))+' -- '+pt(project(x1,guide))+';')
    for n,(points,name,color) in enumerate(curves):
        lines.append(r'\draw[draw='+color+r',line width=.8pt] '+' -- '.join(pt(project(x,y)) for x,y in points)+';')
        lines.append(r'\node[text='+color+'] at ('+str(10.8+2.6*n)+',3.45){'+name+'};')
        if len(points)<30:
            for x,y in points: lines.append(r'\fill['+color+'] '+pt(project(x,y))+' circle(1.3pt);')
    lines.append(r'\end{tikzpicture}')
    (root/file).write_text('\n'.join(lines))
q=np.loadtxt(root/'power.csv',delimiter=',',skiprows=1)
def curves(data):
    return [(points,r'$\omega='+str(n)+'$',color) for n,(points,color) in enumerate(zip(data,['rust','sea']))]
graph('power.tex','Model time','Signed power (percent)',curves([q[::4,[0,j]] for j in [1,2]]),[0,4,8,12,16,20,24,28,32],[0,3,6,9])
trials=[]
for line in (root/'clock.txt').read_text().splitlines():
    if line.startswith('clock coefficient'):trials.append([])
    if line.split()[0].isdigit() and line.split()[-1]!='-':
        trials[-1].append([int(line.split()[0]),float(line.split()[-1])])
graph('timing.tex','Depth index $m$',r'$\gamma(T_m-T_{m-1})$ \quad dashed line at $\ln 2$',curves(trials),list(range(5,17)),[.63,.66,.69,.72],np.log(2))
