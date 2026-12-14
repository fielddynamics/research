"""Verify exact examples, orderings and geometry in the illustrated guide."""
from itertools import product
from math import prod
from fractions import Fraction as Q
from draw import H,S,sign

def mul(mat,v):
    return tuple(sum(a*b for a,b in zip(r,v)) for r in mat)
def transform(x):
    return tuple(Q(c,2) for c in mul(H,x))
x=(4,2,6,0)
c=transform(x)
assert c==(6,0,4,-2) and transform(c)==x
assert transform((6,0,-4,2))==(2,4,0,6)
assert transform((6,0,0,0))==(3,)*4
assert all(sum((a-b)**2 for a,b in zip(u,v))==8 for u in S for v in S if u!=v)
cube=S+tuple(tuple(-a for a in u) for u in S)
assert set(cube)==set(product((-1,1),repeat=3))
actual=tuple(zip(*((1,y*z,z*x,x*y,x*y*z,x,y,z) for x,y,z in cube)))
assert actual==tuple(r+tuple(k*a for a in r) for k in (1,-1) for r in H)
words=list(product(range(4),repeat=3))
def char(q,w):
    return prod(H[i][j] for i,j in zip(q,w))
assert all(char((1,1,1),w)==sign(w) for w in words)
assert char((1,1,1),(0,1,2))==-1
mat=[[char(w,v) for v in words] for w in words]
assert all(sum(a*b for a,b in zip(u,v))==64*(i==j)
           for i,u in enumerate(mat) for j,v in enumerate(mat))
def turn(w):
    return tuple((0,2,3,1)[x] for x in w)
def orbit(w):
    return frozenset((w,turn(w),turn(turn(w))))
assert orbit((0,1,2))=={(0,1,2),(0,2,3),(0,3,1)}
orbits={orbit(w) for w in words[1:]}
assert [sum(max(i for i,a in enumerate(next(iter(o))) if a)==j for o in orbits)
        for j in range(3)]==[1,4,16]
for d in (0,2,4,6):
    vals=range(2**d)
    assert sum((i&j)==j for i in vals for j in vals)==3**d
    for i,j in product(vals,repeat=2):
        assert sum((-2)**k.bit_count() for k in vals if i&j&k==k)==(-1)**(i&j).bit_count()

# The examples in the six-page guide use binary and tetrahedral row orders.
assert sum(v*v for v in x) == sum(v*v for v in c) == 56
assert 6*32*2 == 384
assert [i for i in range(6) if (5 & i) == i] == [0, 1, 4, 5]
assert (5 & 3).bit_count() == 1
assert all(H[i][j] == (-1)**((0, 2, 1, 3)[i] & j).bit_count()
           for i, j in product(range(4), repeat=2))
assert turn((3, 2, 0)) == (1, 3, 0)
assert turn((1, 3, 0)) == (2, 1, 0)
assert all(sum(next(i for i in reversed(w) if i) == 1 for w in o) == 1
           for o in orbits)
assert [1 + 4*s + 16 for s in (-1, 0, 1)] == [13, 17, 21]

# Reconstruct every single-counter input after averaging its Walsh triples.
# In the inverse use the unscaled signs and divide by 3 * 8 * 8 at the end.
triples = [[words.index(v) for v in orbit(q)] for q in words]
for src, w in enumerate(words):
    sums = [sum(mat[row][src] for row in triple) * (3 // len(triple))
            for triple in triples]
    reconstructed = [Q(a, 3*64) for a in mul(mat, sums)]
    assert reconstructed == [Q(int(v in orbit(w)), len(orbit(w))) for v in words]
print("PASS: inversion, operators, cube parity, 4096 inverse pairs, Pascal signs, "
      "21 orbits and all 64 orientation averages.")
