"""Referee controls for the three drafts. Python 3, standard library only.
Rebuilds the measured columns in address space without importing any verifier.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

def check(label, ok):
    if not ok:
        raise RuntimeError(label)
    print("PASS", label)

def rank(rows):
    # Rational row reduction, including rectangular and singular systems.
    cols = len(rows[0])
    a = [list(map(F, row)) for row in rows]
    i = 0
    for j in range(cols):
        k = next((k for k in range(i,len(a)) if a[k][j]), None)
        if k is None:
            continue
        a[i], a[k] = a[k], a[i]
        for r in range(i+1,len(a)):
            if a[r][j]:
                s = a[r][j]/a[i][j]
                a[r] = [v-s*u for v,u in zip(a[r],a[i])]
        i += 1
    return i

def det(A):
    # Exact elimination on the integer synthesis matrix.
    a = [list(map(F, row)) for row in A]
    sign = 1
    for i in range(len(a)):
        k = next((k for k in range(i,len(a)) if a[k][i]), None)
        if k is None:
            return 0
        if k != i:
            a[i],a[k] = a[k],a[i]
            sign = -sign
        for r in range(i+1,len(a)):
            s = a[r][i]/a[i][i]
            a[r] = [u-s*v for u,v in zip(a[r],a[i])]
    return sign*prod(row[i] for i,row in enumerate(a))

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def times_omega(x):
    return (0,2,3,1)[x]

def turn(x):
    return tuple(map(times_omega,x))

def pull(x):
    a,b,c = x
    return (b,c,times_omega(a)^b^c)

def shear_T(x):
    a,b,c = x
    return (a,b,c^a^b)

def alt_pull(x):
    return shear_T(pull(shear_T(x)))

def orbit(pullback):
    row = mask8
    rows = []
    for _ in range(21):
        rows.append(row)
        row = [row[index[pullback(x)]] for x in X]
    check("mask returns under "+pullback.__name__, row == mask8)
    # p0=(1,0,0), so its kernel consists of addresses whose first digit is zero.
    h = [3 if x[0]==0 else -1 for x in X]
    H = []
    for _ in range(21):
        H.append(h)
        h = [h[index[pullback(x)]] for x in X]
    check("orthogonal contrasts under "+pullback.__name__,
          all(dot(u,v)==192*(i==j) for i,u in enumerate(H) for j,v in enumerate(H)))
    B = [[F(dot(col,h),192) for col in rows] for h in H]
    return rows,B

X = list(product(range(4),repeat=3))
index = {x:i for i,x in enumerate(X)}
sel = [i for i,(a,b,c) in enumerate(X) if (a==b)!=(a==c)]
mask8 = [8*int(i in sel)-3 for i in range(64)]
def orbits(row):
    return min(row, turn(row), turn(turn(row)))


check("invariant prefix dimensions", [len({orbits(x[:j]) for x in X}) for j in range(4)]
      == [1,2,6,22])
check("invariant pointing dimensions",len({orbits(X[i]) for i in sel})==8 and
      len({orbits(x) for i,x in enumerate(X) if i not in sel})==14)
pointing = [-1 if i in sel else 1 for i in range(64)]
signed = [s*v for s,v in zip(pointing,mask8)]
centred = [v-F(sum(signed),64) for v in signed]
check("compressed pointing sends centred mask to -1/4 times itself",
      centred == [-F(v,4) for v in mask8])
rows,B = orbit(pull)
check("invariant probe rank",rank(rows)==21)
sub = [[r[i] for i in sel] for r in rows]
check("torsion-supported observation rank 8 and nullity 16",rank(sub)==8 and len(sel)==24)
check("001 minus 002 is invisible",all(row[index[0,0,1]]==row[index[0,0,2]] for row in rows))
check("all 21 null-mean probes are turn invariant",all(sum(r)==0 and
      all(r[i]==r[index[turn(x)]] for i,x in enumerate(X)) for r in rows))
check("determinant in the specified station convention",det(B)==-2**19)
check("Gram trace and squared Frobenius norm",
      sum(dot(a,a) for a in B)==105 and
      sum(dot(a,b)**2 for a in B for b in B)==1+2*16**2+6*8**2+12*2**2)
check("sharp lower norm bound attained on the constant station vector",
      all(sum(r)==-1 for r in B))
check("upper norm bound attained on a period-three station vector",
      all(dot(r,[1,-1,0]*7)==-4*v for r,v in zip(B,[1,-1,0]*7)))
check("shear is involutive and commutes with the turn",all(shear_T(shear_T(x))==x
      and shear_T(turn(x))==turn(shear_T(x)) for x in X))
check("dual shear preserves every prefix algebra",all(
      x[:j]!=y[:j] or shear_T(x)[:j]==shear_T(y)[:j]
      for x,y in product(X,repeat=2) for j in (1,2,3)))
alt,A = orbit(alt_pull)
check("same initial physical probe",alt[0]==rows[0])
check("same five positions, different positive pair", [i for i,r in enumerate(A) if r[0]]
      ==[7,9,14,15,18] and [i for i,r in enumerate(A) if r[0]==1]==[14,15])
check("alternative determinant",det(A)==-260096)
support = {7,9,14,15,18}
hist = Counter()
for pair in combinations(sorted(support),2):
    col = [1 if i in pair else -1 if i in support else 0 for i in range(21)]
    hist[det([[col[(i-j)%21] for j in range(21)] for i in range(21)])]+=1
check("ten two-positive sign choices on fixed support",
      hist=={-524288:1,-260096:6,-88064:3})
print("All referee controls passed.")
