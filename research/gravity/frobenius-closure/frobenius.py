"""Finite geometry in Proof 35's position order. No measured constants."""
from collections import Counter
from itertools import combinations, product
from functools import lru_cache
import csv

import sympy as sp
from sympy.combinatorics import Permutation, PermutationGroup

N = 21
IDX = range(N)
WORDS = tuple(product(range(4), repeat=3))
# a + omega b is stored as a + 2*b. The basis has omega^2 = omega + 1.
def mul(x, y):
    a,b = x & 1, x >> 1
    c,d = y & 1, y >> 1
    return (a*c ^ b*d) + 2*(a*d ^ b*c ^ b*d)


def scale(k, v):
    return tuple(mul(k,x) for x in v)


def dot(v, w):
    return mul(v[0],w[0]) ^ mul(v[1],w[1]) ^ mul(v[2],w[2])


def sigma(v):
    return tuple(mul(x,x) for x in v)


def exchange(v):
    return tuple((x >> 1) + 2*(x & 1) for x in v)


def L(v):
    a,b,c = v
    return mul(2,c), a^c, b^c


def orbit():
    v = (1,0,0)
    for _ in range(63):
        yield v
        v = L(v)


V = tuple(orbit())
P = V[:N]
POS = {v:i%N for i,v in enumerate(V)}
GRADE = tuple(max(j+1 for j,a in enumerate(v) if a) for v in P)
D = frozenset(i for i in IDX if GRADE[i] <= 2)
LINES = {frozenset(i for i,v in enumerate(P) if dot(u,v)==0) for u in P}
J = tuple(POS[sigma(v)] for v in P)
FIX = frozenset(i for i in IDX if J[i]==i)
PAIRS = tuple((i,J[i]) for i in IDX if i<J[i])
SINGER = tuple(frozenset(range(k,N,3)) for k in range(3))
# With column action C e_i = e_{i+1}, these are C^k J C^(-k).
OPS = tuple(tuple((J[(i-k)%N]+k)%N for i in IDX) for k in IDX)
GRADES = tuple(frozenset(i for i in IDX if GRADE[i]==g) for g in (1,2,3))


def group(keys):
    return PermutationGroup([Permutation(OPS[k]) for k in keys])


def parts(keys):
    # Connected components of the union of permutation edges are the orbits.
    b = list(IDX)
    for k in keys:
        for i,j in PAIRS:
            u,v = b[(i+k)%N], b[(j+k)%N]
            if u!=v:
                b = [u if x==v else x for x in b]
    return tuple(sorted((frozenset(i for i in IDX if b[i]==v) for v in set(b)),
                        key=lambda t:(len(t),min(t))))


def preserving(point, line):
    return tuple(k for k,p in enumerate(OPS) if p[point]==point
                 and {p[i] for i in line}==line)


@lru_cache(None)
def census(n):
    shapes = Counter()
    flags = {}
    for ks in combinations(IDX,n):
        blocks = parts(ks)
        shape = tuple(map(len,blocks))
        shapes[shape] += 1
        if shape==(1,4,16):
            point, = blocks[0]
            line = blocks[0] | blocks[1]
            if line not in LINES:
                raise ArithmeticError("The five points do not form a projective line")
            flags.setdefault((point,line),[]).append(ks)
    return shapes,flags


def mask(points):
    return sp.Matrix(N,N,lambda k,i:int((i-k)%N in points))


def flag_traces():
    table = []
    for s in (-1,0,1):
        w = [s if g==2 else 1 for g in GRADE]
        fixed = sum(w[i] for i in FIX)
        odd = sum(w[i] for i,j in PAIRS)
        table.append((s,fixed,odd,fixed+odd,sum(w)))
    return table


def geometry():
    # Proof 31 order O, F, A, B. Use TetA vertices with xyz=+1.
    vertices = [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
    axes = [(1,0,0),(0,1,0),(0,0,1)]
    neg = lambda v: tuple(-x for x in v)
    sites = [(0,0,0)]+axes+list(map(neg,axes))+vertices+list(map(neg,vertices))
    reflect = [sites.index((x,z,y)) for x,y,z in sites]
    invert = [sites.index(neg(v)) for v in sites]
    u,v,w = sp.symbols("u v w",real=True)
    H = sp.diag(1,*([1]*6+[0]*4+[2]*4))
    for j,h in enumerate([u]*6+[v]*4+[w]*4,1):
        H[0,j] = H[j,0] = h
    for i in range(1,7):
        for j in range(1,15):
            t = sum(a*b for a,b in zip(sites[i],sites[j]))
            if j<=6 and t==0:
                H[i,j] = -sp.S.Half
            if j>=7 and t==1:
                H[i,j] = H[j,i] = -sp.sqrt(3)/2
    R = sp.ones(4)/2-sp.eye(4)
    U = sp.diag(1,sp.eye(6)[:,[3,4,5,0,1,2]],R,R)
    return H,U,sp.eye(15)[:,reflect],sp.eye(15)[:,invert]


def report():
    print("Coefficient Frobenius fixed positions",sorted(FIX))
    print("Conjugate pairs", PAIRS)
    print("Intersections with three Singer planes",[sorted(FIX & r) for r in SINGER])
    print("s, fixed, odd, even, total",flag_traces())
    print("Ordered consecutive placements")
    for n in range(1,6):
        keys = tuple(range(n))
        print(keys,"group order",group(keys).order(),"orbit sizes",list(map(len,parts(keys))))
    for n in range(1,6):
        counts,flags = census(n)
        print("k",n,"sets",sum(counts.values()),"transitive",counts[21,],
              "1+4+16",counts[1,4,16],"flags",len(flags))
    print("point on D, preserving placements, group order, sizes")
    for i in sorted(D):
        keys = preserving(i,D)
        print(i,keys,group(keys).order(),list(map(len,parts(keys))))
    print("Quartets for published grades",census(4)[1][0,D])
    print("Quintets for published grades",census(5)[1][0,D])
    print("Four consecutive blocks", [sorted(b) for b in parts(range(4))])
    for name, plane in [("fixed",FIX),("Singer",SINGER[0])]:
        M = mask(plane)
        print(name,"scan rank",M.rank(),"Gram polynomial",sp.factor((M.T*M).charpoly().as_expr()))
    with open('positions.csv','w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['position','field_word','grade','coordinate_frobenius',
                         'field_power_8','residue','fixed','probe_four_block'])
        four = parts(range(4))
        for i in IDX:
            writer.writerow([i,''.join(map(str,P[i])),GRADE[i],J[i],8*i%N,i%3,int(i in FIX),
                             next(len(b) for b in four if i in b)])
    with open('quartets.csv','w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['point','line','placements','published_grades'])
        for (point,line),sets in census(4)[1].items():
            for ks in sets:
                writer.writerow([point,' '.join(map(str,sorted(line))),' '.join(map(str,ks)),
                                 int((point,line)==(0,D))])


if __name__=='__main__':
    report()
