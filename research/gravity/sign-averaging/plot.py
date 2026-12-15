"""Export the actual signs and first two columns to TikZ."""
from signs import schedule, ROOT

S = schedule()
with (ROOT/'grid.tex').open('w') as f:
    for i,row in enumerate(S):
        for j,v in enumerate(row):
            tone = 'rust' if v<0 else 'sea'
            print(fr'\fill[{tone}] ({j+.05},{-i-.05}) rectangle ({j+.95},{-i-.95});',file=f)
with (ROOT/'pair.tex').open('w') as f:
    for i,row in enumerate(S):
        y = -4-i*.63
        for x,v in zip((25,28),row):
            tone = 'rust' if v<0 else 'sea'
            print(fr'\fill[{tone}] ({x},{y}) rectangle ({x+1},{y-.54});',file=f)
        col = 'sea' if row[0]==row[1] else 'rust'
        print(fr'\fill[{col}] (31,{y}) rectangle (34,{y-.54});',file=f)
