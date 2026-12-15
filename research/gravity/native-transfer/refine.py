"""Shared-edge subdivision. Dimensionless coupling assumptions are made here."""
from collections import defaultdict
from itertools import combinations
from math import pi
import csv
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply
from native import cell,H,v,ROOT,O,TILES


def original():
    # Primary tile order matches native_cell.build().
    for tetra in (cell.A,-cell.A):
        for face in combinations(range(4),3):
            p,q,r = tetra[list(face)]
            a,b,c = (p+q)//2,(q+r)//2,(r+p)//2
            yield (a,b,c)
            yield (p,a,c)
            yield (q,a,b)
            yield (r,b,c)


def refine(tri,depth):
    if not depth:
        yield tuple(tuple(x) for x in tri)
        return
    p,q,r = tri
    a,b,c = p+q,q+r,r+p
    for t in ((a,b,c),(2*p,a,c),(2*q,a,b),(2*r,b,c)):
        yield from refine(t,depth-1)


def mesh(depth,kappa=1):
    """n subdivisions along each original edge. Keep the four origin coordinates last."""
    n = 2**depth
    count = 32*n*n
    edges = defaultdict(list)
    for p,t in enumerate(original()):
        for j,vertices in enumerate(refine(t,depth)):
            for x,y in combinations(sorted(vertices),2):
                edges[x,y].append(p*n*n+j)
    inner,outer = [],[]
    for group in edges.values():
        for i,j in combinations(group,2):
            (inner if i//(n*n)==j//(n*n) else outer).append((i,j))
    rows,cols,values = [],[],[]
    def bond(i,j,c):
        rows.extend([i,j])
        cols.extend([j,i])
        values.extend([c,c])
    for i,j in outer:
        bond(i,j,-n)
    for i,j in inner:
        bond(i,j,-kappa)
        rows.extend([i,j])
        cols.extend([i,j])
        values.extend([kappa,kappa])
    for p,a in np.argwhere(H[np.ix_(TILES,O)]):
        for i in range(p*n*n,(p+1)*n*n):
            bond(i,count+a,H[p+1,O[a]]/n)
    F = sparse.csr_matrix((values,(rows,cols)),shape=(count+4,count+4))
    parents = np.r_[np.repeat(TILES,n*n),O]
    embedding = sparse.csr_matrix((np.r_[np.full(count,1/n),np.ones(4)],
                                   (np.arange(count+4),parents)),shape=(count+4,36))
    return F,embedding,len(inner),len(outer)


def trial(d):
    F,E,ni,no = mesh(d)
    n = 2**d
    state = E@v
    norm = v@v
    err = F@state-E@(H@v)
    out = expm_multiply((-1j*pi/2)*F,state)
    assert abs(np.vdot(out,out).real-norm)<1e-8
    return [d,n,F.shape[0],ni,no,float(err@err/norm),
            float(np.linalg.norm(out[:16*n*n])**2/norm),
            float(np.linalg.norm(out-E@(E.T@out))**2/norm)]


def save(max_depth=5):
    with (ROOT/'refinement.csv').open('w',newline='') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow(['depth','n','sites','interior_bonds','boundary_bonds',
                         'leakage_rate_squared','A_share_at_pi_over_2','detail_share_at_pi_over_2'])
        for d in range(max_depth+1):
            line = trial(d)
            writer.writerow([*line[:5],*(f'{x:.10g}' for x in line[5:])])
            print(*line,flush=True)


if __name__=='__main__':
    save()
