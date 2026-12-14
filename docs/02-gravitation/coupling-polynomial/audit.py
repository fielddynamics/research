"""Run python audit.py [paper.pdf] with Python 3.10+ and PyMuPDF installed.
Independent audit of fielddynamics/cryptography at b483e4d72ea3ecd41f61c1b5a52570157b234186.
Does not import the paper's verifier or its diagrams. CSV addresses are zero-based
inside S6. The displayed row and column positions in the sample are one-based.
"""
import csv, hashlib, itertools, math, sys
from pathlib import Path
import pymupdf as pdf

if not __debug__:
    raise RuntimeError("Run without -O so the assertions are active")
letters='ABCD'
words=[''.join(t) for t in itertools.product(letters, repeat=3)]
rotate=str.maketrans('ABCD','ADBC')
orbits={frozenset([w,w.translate(rotate),w.translate(rotate).translate(rotate)]) for w in words[1:]}
assert len(orbits)==21 and all(len(o)==3 for o in orbits)

def labels(anchor):
    names=[]
    for orbit in orbits:
        name,=[w for w in orbit if w.rstrip('A').endswith(anchor)]
        names.append(name)
    return sorted(names,key=lambda w:(len(w.rstrip('A')),w))

def address(w):
    return int(''.join(['00','01','10','11'][letters.index(c)] for c in w),2)

def bit(i,j):
    return int((i & j)==j)

def pascal(i,j):
    return math.comb(i,j)%2

def kron(a,b):
    return [[x*y for x in row for y in sub] for row in a for sub in b]

triangle=[[1]]
for _ in range(6):
    triangle=kron(triangle,[[1,0],[1,1]])
assert all(bit(i,j)==pascal(i,j)==triangle[i][j] for i,j in itertools.product(range(64),repeat=2))

def sample(names):
    return [[pascal(address(i),address(j)) for j in names] for i in names]

def strip(m):
    return [row[1:5] for row in m[5:]]

def band(i):
    return (i>=1)+(i>=5)

def read_pdf(path):
    data=path.read_bytes()
    sha=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    print('PDF git blob',sha)
    assert sha=='771a857f5cf10264e560c049e45ea86d786d1cd7', 'Different PDF revision'
    doc=pdf.open(stream=data,filetype='pdf')
    page=doc[5]
    paths=page.get_drawings()
    box,=[d['rect'] for d in paths if d['fill'] and 133<d['rect'].width<134 and 133<d['rect'].height<134]
    step=box.width/21
    cells={}
    for d in paths:
        r=d['rect']
        if not (d['fill'] and box.contains(r) and r.width<step and r.height<step):
            continue
        x=((r.x0+r.x1)/2-box.x0)/step-0.5
        y=((r.y0+r.y1)/2-box.y0)/step-0.5
        ij=round(y),round(x)
        assert max(abs(x-round(x)),abs(y-round(y)))<0.005 and ij not in cells
        cells[ij]=tuple(round(255*v) for v in d['fill'])
    gray={ij for ij,rgb in cells.items() if rgb==(189,199,207)}
    # Sample rendered cell centers as a second check on the PDF geometry.
    image=page.get_pixmap(matrix=pdf.Matrix(4,4),clip=box)
    def color(i,j):
        return image.pixel(int(4*(box.x0+(j+.5)*step))-image.x,
                           int(4*(box.y0+(i+.5)*step))-image.y)
    for i,j in itertools.product(range(21),repeat=2):
        ref=cells.get((i,j),(239,243,246))
        assert max(abs(a-b) for a,b in zip(color(i,j),ref))<=2
    return cells,gray

def main():
    path=Path(sys.argv[1] if len(sys.argv)>1 else 'The-Coupling-Polynomial.pdf')
    cells,gray=read_pdf(path)
    names=labels('B')
    m=sample(names)
    expected={(i,j) for i,row in enumerate(m) for j,v in enumerate(row) if v}
    assert set(cells)==expected
    assert gray=={(i,j) for i,j in expected if band(i)!=band(j)}
    table=[[sum(band(i)==a and band(j)==b for i,j in expected) for b in range(3)] for a in range(3)]
    assert table==[[1,0,0],[2,9,0],[8,18,81]]
    quoted='0000 1000 0000 1000 0000 1100 0000 1100 0000 1010 0000 1010 0000 1111 0000 1111'
    previous=[list(map(int,s)) for s in quoted.split()]
    s2=[[1,0,0,0],[1,1,0,0],[1,0,1,0],[1,1,1,1]]
    assert strip(m)==previous==kron(s2,[[0],[1],[0],[1]])
    assert [row[0] for row in m[1:5]]==[0,1,0,1]
    assert [row[0] for row in m[5:]]==[0]*4+[1]*4+[0]*4+[1]*4
    print('PASS 4096 entries by 3 methods, 441 PDF positions, 64 quoted positions')
    print('Block counts',table,'Gray',len(gray),'Under blue',sum(map(sum,strip(m))))
    with open('cells.csv','w',newline='') as file:
        out=csv.writer(file)
        out.writerow('row col row_label col_label row_index_S6 col_index_S6 Pascal binary tensor PDF gray under_blue'.split())
        for i,j in itertools.product(range(21),repeat=2):
            a,b=address(names[i]),address(names[j])
            out.writerow([i+1,j+1,names[i],names[j],a,b,pascal(a,b),bit(a,b),triangle[a][b],
                          int((i,j) in cells),int((i,j) in gray),int(i>=5 and 1<=j<5)])
    for anchor in 'BCD':
        other=sample(labels(anchor))
        assert all(m[i][j]==other[i][j] for i,j in itertools.product(range(21),repeat=2) if band(i)==band(j))
        assert strip(other)==kron(s2,[[bit(i,letters.index(anchor))] for i in range(4)])
        print(anchor,'under blue',sum(map(sum,strip(other))),'all gray',sum(map(sum,other))-91,
              'gray positions differing from B',sum(x!=y for a,b in zip(m,other) for x,y in zip(a,b)))
    print('     '+ ' '.join(names[1:5]))
    for word,row in zip(names[5:],strip(m)):
        print(word,'  '+'   '.join(map(str,row)))

if __name__=='__main__':
    main()
