"""Build all three Pascal blocks with checks against binomial parity."""
from math import comb

print(r'\begin{tikzpicture}[font=\sffamily\small]')
for n,x,w,c,d in [(1,1.55,1,'ink',0),(4,6.55,.69,'sky',2),(16,13,.295,'ember',4)]:
    a=[[int(j & i==j) for j in range(n)] for i in range(n)]
    assert all(a[i][j]==comb(i,j)%2 for i in range(n) for j in range(n))
    assert sum(map(sum,a))==3**d
    for i,row in enumerate(a):
        for j,val in enumerate(row):
            color=c if i==j else c+'!30' if val else 'slate!10'
            print(fr'\fill[{color}] ({x-w*n/2+w*j:.4f},{w*(n-1-i):.4f}) rectangle ++({w-.022},{w-.022});')
    print(fr'\draw[{c},thin] ({x-w*n/2},0) rectangle ++({w*n},{w*n});')
    print(fr'\node[{c}] at ({x},{w*n+.4}) {{$S_{d}\quad {n}\times{n}$}};')
    print(fr'\node[font=\sffamily\bfseries\small,{c}] at ({x},-.46) {{{n} on the diagonal}};')
    print(fr'\node[font=\sffamily\footnotesize,slate] at ({x},-.96) {{{3**d} filled}};')
for x in [3.8,9.25]:
    print(fr'\node[slate] at ({x},.44) {{$\oplus$}};')
print(r'\end{tikzpicture}')
