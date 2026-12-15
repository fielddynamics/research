"""Regenerate the map on page 1 directly from the field operations."""
from pathlib import Path
import bridge as h

lines = [r'\begin{tikzpicture}[x=1.34cm,y=-.93cm,font=\sffamily]']
for k, name in enumerate(h.TRIG):
    lines.append(rf'\node[anchor=east,font=\sffamily\small] at (-.55,{k}) {{{name} \enspace\texttt{{{k:03b}}}}};')
    for j in range(3):
        y = -.76 - .125*j
        segments = [(-.22,.22)] if k & (4 >> j) else [(-.22,-.05),(.05,.22)]
        for a,b in segments:
            lines.append(rf'\draw[ink,line width=1.8pt] ({k+a},{y}) -- ({k+b},{y});')
    lines.append(rf'\node[font=\ttfamily\small] at ({k},-1.36) {{{k:03b}}};')
for a,b in h.PAIRS:
    i = h.index(a,b)
    tone = 'ink' if i is None else 'sea' if i in h.M else 'rust' if i in h.MATE else 'ink!8'
    fg = 'ink' if tone == 'ink!8' else 'white'
    value = r'$\circ$' if i is None else str(i)
    lines.append(rf'\fill[{tone},rounded corners=2pt] ({b-.48},{a-.47}) rectangle ({b+.48},{a+.47});')
    lines.append(rf'\node[{fg},font=\sffamily\bfseries] at ({b},{a}) {{{value}}};')
lines.append(r'\end{tikzpicture}')
Path(__file__).with_name('grid.tex').write_text('\n'.join(lines)+'\n')
