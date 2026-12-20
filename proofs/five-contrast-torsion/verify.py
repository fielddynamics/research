"""Five-contrast location mask. Only the Python standard library is required."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

passed = 0


def check(name, condition):
    global passed
    if not condition:
        print("FAIL", name)
        raise SystemExit(1)
    print("PASS", name)
    passed += 1


# Binary coordinates in the basis (1, omega). Reduce omega^2 to omega+1.
def mul(x, y):
    a, b = x & 1, x >> 1
    c, d = y & 1, y >> 1
    return ((a*c) ^ (b*d)) | (((a*d) ^ (b*c) ^ (b*d)) << 1)


def dot(p, x):
    return mul(p[0], x[0]) ^ mul(p[1], x[1]) ^ mul(p[2], x[2])


def scale(k, x):
    return tuple(mul(k, t) for t in x)


def d(t):
    return 3 if t == 0 else -1


def trace(t):
    return t ^ mul(t, t)


K = range(4)
units = range(1, 4)
X = list(product(K, repeat=3))
check("field multiplication", mul(2,2) == 3 and mul(2,3) == 1 and
      all({mul(k,x) for x in units} == set(units) for k in units))
check("finite field trace", list(map(trace,K)) == [0,0,1,1])
check("product law on all 16 pairs", all(d(u)*d(v) == sum(d(u ^ mul(k,v))
      for k in units) for u,v in product(K,repeat=2)))
mask = {(a,b,c): int((b == a) != (c == a)) for a,b,c in X}
sel = {x for x in X if mask[x]}
check("one-centre count by face", Counter(x[0] for x in sel) == {i:6 for i in K})
check("selected and complement", len(sel) == 24 and len(set(X)-sel) == 40)
check("common-turn symmetry", all(mask[x] == mask[scale(2,x)] for x in X))
check("worked address pair", mask[0,0,1] == 1 and mask[0,2,3] == 0)
check("exclusive-or expansion", all(8*mask[a,b,c]-3 == d(a^b)+d(a^c)-d(a^b)*d(a^c)
      for a,b,c in X))
# Representatives normalize the last nonzero digit to 1.
reps = [p for p in X if next((t for t in p[::-1] if t),0) == 1]
def rep(p):
    return next(scale(k,p) for k in units if scale(k,p) in reps)


check("21 projective directions", len(reps)==21)
h = {p:[d(dot(p,x)) for x in X] for p in reps}
check("all Walsh orbit sums", all(h[p][i] == sum((-1)**trace(dot(scale(k,p),x))
      for k in units) for p in reps for i,x in enumerate(X)))
check("orthogonal Gram", all(sum(a*b for a,b in zip(h[p],h[q])) == 192*(p==q)
      for p in reps for q in reps))
positive = {(1,1,0),(1,0,1)}
negative = {rep((1^k,1,k)) for k in units}
line = positive | negative
check("full projective line", len(line)==5 and
      line == {p for p in reps if p[0]^p[1]^p[2] == 0})
# Compute the coefficients by inner products without using the proposed expansion.
coef = {p:F(sum((8*mask[x]-3)*v for x,v in zip(X,h[p])),192) for p in reps}
check("signed support", all(coef[p] == int(p in positive)-int(p in negative) for p in reps))
check("pointwise reconstruction", all(sum(coef[p]*h[p][i] for p in reps)
      == 8*mask[x]-3 for i,x in enumerate(X)))
planes = {p:{x for x in X if dot(p,x)==0} for p in line}
core = {(a,a,a) for a in K}
check("all planes have 16 addresses", all(len(t)==16 for t in planes.values()))
check("every pair meets exactly on the core", all(planes[p]&planes[q]==core
      for p in line for q in line if p!=q))
check("punctured positive planes", set.union(*(planes[p]-core for p in positive))==sel)
check("punctured negative planes", set.union(*(planes[p]-core for p in negative))==set(X)-sel-core)


def mean(x,j):
    return F(sum(mask[y] for y in X if x[:j]==y[:j]),4**(3-j))


details = [[mean(x,j)-mean(x,j-1) for x in X] for j in (1,2,3)]
check("middle projection", all(8*z==d(a^b) for z,(a,b,c) in zip(details[1],X)))
check("grade counts", [sum(p[j]!=0 and not any(p[j+1:]) for p in line)
      for j in range(3)]==[0,1,4])
check("squared grade norms", [sum(t*t for t in g) for g in details]==[0,3,12])
check("centred norm", sum((F(mask[x])-F(3,8))**2 for x in X)==15)
print(f"{passed}/{passed} checks passed.")
