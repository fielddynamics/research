"""Generate both TikZ figures from the endpoint dictionary and schedule."""
from itertools import combinations
from pathlib import Path
import routes as r


def pairs():
    yield r'\begin{tikzpicture}[x=3.15cm,y=3.7cm]'
    order = [7,4,2,1,0,3,5,6]
    coords = {v:(i%4,1-i//4) for i,v in enumerate(order)}
    for x,y in combinations(order,2):
        a,b = coords[x],coords[y]
        if a[1] == b[1]:
            color,ang = ('sea',38) if a[1] else ('rust',-38)
            if abs(a[0]-b[0])==1:
                ang *= 1.85
            yield rf'\draw[{color},line width=.85pt] {a} to[bend left={ang}] {b};'
        else:
            style = 'ink!55,line width=.6pt' if x^y==7 else 'ink!28'
            yield rf'\draw[{style}] {a} -- {b};'
    for v,(x,y) in coords.items():
        color = 'sea' if y else 'rust'
        yield rf'\node[rounded corners=3pt,fill={color},minimum width=2.37cm,minimum height=.98cm] at ({x},{y}) {{}};'
        yield rf'\node[white,font=\small\sffamily] at ({x+.13},{y}) {{{r.h.TRIG[v]}}};'
        for j in range(3):
            dy = y+.04*(j-1)
            for a,b in ([(-.064,.064)] if v & (4>>j) else [(-.064,-.015),(.015,.064)]):
                yield rf'\draw[white,line width=1.8pt] ({x-.242+a},{dy}) -- ({x-.242+b},{dy});'
    yield r'\end{tikzpicture}'


def grid():
    yield r'\begin{tikzpicture}[x=1.46cm,y=-.68cm,font=\sffamily\small]'
    for u in r.BITS:
        yield rf'\node at ({u},-1) {{\texttt{{{u:03b}}}}};'
    for i,u,p in r.schedule():
        x,y = p[0],p[1]
        color = 'sea' if x < y else 'rust'
        if not u:
            yield rf'\node[anchor=east] at (-.6,{i}) {{$j={i}$}};'
        yield rf'\fill[{color}!10,rounded corners=2pt] ({u-.48},{i-.45}) rectangle ({u+.48},{i+.45});'
        yield rf'\node[{color}] at ({u},{i}) {{\( {x}\to {y} \)}};'
    yield r'\end{tikzpicture}'


if __name__=='__main__':
    for name,gen in [('pairs',pairs),('grid',grid)]:
        Path(__file__).with_name(name+'.tex').write_text('\n'.join(gen())+'\n')
