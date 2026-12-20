"""Rebuild the orbit from the field action. Check signed synthesis by two routes."""
from itertools import combinations, product
from collections import Counter
import sympy as sp

passed = 0


def check(name, condition):
    global passed
    if not condition:
        print("FAIL", name)
        raise SystemExit(1)
    print("PASS", name)
    passed += 1


# 0,1,2,3 encode zero, one, omega, omega^2. Addition is bitwise XOR.
def mul(a,b):
    return 0 if not a or not b else 1+(a+b-2)%3


def scale(a,v):
    return tuple(mul(a,t) for t in v)


def step(p):
    a,b,c = p
    return mul(2,c), a^c, b^c


def contrast(p,x):
    a,b,c = [mul(i,j) for i,j in zip(p,x)]
    return 3 if a^b^c == 0 else -1


def grade(p):
    a, b, c = p
    if not any(p):
        raise ValueError("zero has no projective grade")
    return 3 if c else 2 if b else 1


def iterate(p, n, action=step):
    for _ in range(n):
        p = action(p)
    return p


pts = list(product(range(4), repeat=3))
check("sixth power of L", all(
    iterate(p,6) == tuple(x ^ y ^ z for x,y,z in
                          zip(p, scale(3,step(p)), iterate(p,2))) for p in pts))
orbit = [(1,0,0)]
for _ in range(21):
    orbit.append(step(orbit[-1]))
check("return up to the scalar omega", orbit.pop() == (2,0,0))
check("all 63 nonzero frequencies exactly once",
      {scale(k,p) for p in orbit for k in (1,2,3)} == set(pts)-{(0,0,0)})
check("channel stations", [i for i,(_,b,c) in enumerate(orbit) if b and not c] == [1,4,14,16])
U = sp.Matrix([[contrast(p,x) for p in orbit] for x in pts])
I = sp.eye(21)
check("raw Gram matrix", U.T*U == 192*I)
C = I[:,list(range(1,21))+[0]]
check("station shift has order 21", C**21 == I and C**7 != I and C**3 != I)
check("address pullback realizes C", U*C == U[[pts.index((b,c,mul(2,a)^b^c))
                                                for a,b,c in pts],:])
mask = sp.Matrix([int((a==b) != (a==c)) for a,b,c in pts])
centred8 = 8*mask-3*sp.ones(64,1)
v = U.T*centred8/192
check("mask recovered without a fitted coefficient", U*v == centred8)
check("positive stations", [i for i,a in enumerate(v) if a==1] == [7,14])
check("negative stations", [i for i,a in enumerate(v) if a==-1] == [9,15,18])
check("no remaining components", v.dot(v)==5)
u = sp.Matrix([3 if a==b else -1 for a,b,c in pts])
w = sp.Matrix([3 if a==c else -1 for a,b,c in pts])
check("form labels", U[:,14] == u and U[:,7] == w)
check("orthonormal coordinates", (U.T*centred8/8).applyfunc(
    lambda a: sp.simplify(a/sp.sqrt(192))) == sp.sqrt(3)*v)
support = [i for i,c in enumerate(v) if c]
check("unsigned difference set", sorted((i-j)%21 for i in support for j in support
                                       if i!=j)==list(range(1,21)))
B = sp.Matrix.hstack(*(C**j*v for j in range(21)))
check("signed cyclic polynomial", B==C**7+C**14-C**9-C**15-C**18)
check("rank", B.to_DM().rank()==21)
check("signed determinant by integer elimination", B.det(method="domain-ge")==-2**19)
check("balanced seventh-root differences", sorted((i-j)%7 for i in (3,5,6)
      for j in (3,5,6) if i!=j)==list(range(1,7)))
check("Chinese remainder pairs", len({(j%3,j%7) for j in range(21)})==21)
z=sp.Symbol('z')
p=sum(v[j]*z**j for j in range(21))
norms=[sp.resultant(sp.cyclotomic_poly(n,z),p,z) for n in (1,3,7,21)]
check("cyclotomic factors", norms==[-1,16,512,64])
check("determinant by root products", sp.prod(norms)==-16*(8*2**2)**3==B.det())
check("Gram characteristic polynomial", (B.T*B).charpoly(z).as_expr()==sp.expand(
    (z-1)*(z-16)**2*(z-8)**6*(z-2)**12))
check("all three grades visible", Counter(map(grade,orbit)) == {1:1,2:4,3:16})
check("signed mask grades", Counter(grade(orbit[i]) for i in support) == {2:1,3:4})

# Work with sqrt(192) times the address probes. Generate their shifts by
# address pullback independently of the station matrix and its inverse.
def pullback(x):
    a,b,c = x
    return b,c,mul(2,a)^b^c


idx = {x:i for i,x in enumerate(pts)}
perm = [idx[pullback(x)] for x in pts]
columns = [centred8]
for _ in range(20):
    columns.append(columns[-1][perm,:])
reads = sp.Matrix.hstack(*columns).T
check("lifted probes from direct address shifts", reads == B.T*U.T and columns[-1][perm,:] == centred8)
# Apply reconstruction simultaneously to every address impulse. The expected
# projection is computed from the three common turns and DC subtraction.
avg = sum((sp.eye(64)[:,[idx[scale(k,x)] for x in pts]] for k in (1,2,3)),
          sp.zeros(64))/3
proj = avg - sp.ones(64)/64
check("all 64 impulses recover their invariant projection",
      U*B.T.inv()*reads/192 == proj)
check("only invariant contrasts are observed", reads*proj == reads and
      reads.to_DM().rank() == 21)
slots = [i for i,t in enumerate(mask) if t]
triples = {tuple(sorted(idx[scale(k,pts[i])] for k in (1,2,3))) for i in slots}
check("eight full torsion triples", len(triples) == 8 and
      set().union(*triples) == set(slots))
restricted = reads[:,slots]
check("torsion rank eight and nullity sixteen",
      restricted.to_DM().rank() == 8 and restricted.cols == 24)
delta = sp.eye(64)
hidden = sp.Matrix.hstack(*(delta[:,i]-delta[:,j] for i,b,c in sorted(triples)
                            for j in (b,c)))
check("within-triple differences span the restricted kernel",
      hidden.to_DM().rank() == 16 and reads*hidden == sp.zeros(21,16))
check("001 minus 002 is invisible", reads*(delta[:,idx[0,0,1]] -
      delta[:,idx[0,0,2]]) == sp.zeros(21,1))
fine = U[:,[i for i,p in enumerate(orbit) if grade(p) == 3]]
check("all sixteen fine contrasts remain visible",
      (reads*fine).to_DM().rank() == 16 and hidden.T*fine == sp.zeros(16))
ones = sp.ones(21,1)
period3 = sp.Matrix([1,-1,0]*7)
check("sharp lower bound", B.T*ones == -ones)
check("sharp upper bound", B.T*period3 == -4*period3)
spectrum = sp.roots((B.T*B).charpoly(z).as_expr(), z)
check("condition number from the verified Gram spectrum",
      sum(spectrum.values()) == 21 and sp.sqrt(max(spectrum)/min(spectrum)) == 4)

# On general matrices the dual Gram weight works for every matrix unit.
gram_inv = (B.T*B).inv()
check("dual Gram trace formula on every matrix unit",
      all((gram_inv*(B.T[:,i]*B[j,:])).trace() == int(i == j)
          for i,j in product(range(21), repeat=2)))
check("unweighted normalized sum fails for a general operator",
      B*B.T != 5*I)
check("normalized diagonal sum for every diagonal operator",
      (B*B.T).diagonal() == 5*sp.ones(1,21))
s = sp.Symbol("s", real=True)
depth = sp.diag(*[s if grade(p)==2 else 1 for p in orbit])
local = B.T*depth*B/5
check("single reading and total trace",
      sp.expand(local[0,0]-(s+4)/5) == 0 and sp.expand(local.trace()) == 17+4*s)

# Fix the mask and change the transport relative to it.
def shear(p):
    a,b,c = p
    return a^c,b^c,c


def alternative(p):
    return shear(step(shear(p)))


check("involutive shear fixes the line and preserves all grades",
      all(shear(shear(p)) == p and (p[2] or shear(p) == p)
          and (not any(p) or grade(p) == grade(shear(p))) for p in pts))
alt = [iterate(orbit[0], j, alternative) for j in range(21)]
check("alternative orbit and period", alt == list(map(shear,orbit)) and
      alternative(alt[-1]) == scale(2,orbit[0]))
alt_U = sp.Matrix([[contrast(p,x) for p in alt] for x in pts])
alt_v = alt_U.T*centred8/192
check("fixed physical mask with changed sign locations", alt_U*alt_v == centred8 and
      [i for i,t in enumerate(alt_v) if t] == support and
      [i for i,t in enumerate(alt_v) if t==1] == [14,15])
alt_B = sp.Matrix.hstack(*(C**j*alt_v for j in range(21)))
check("alternative determinant", alt_B.det(method="domain-ge") == -260096)
hist = Counter()
for pair in combinations(support,2):
    signed = [1 if i in pair else -1 if i in support else 0 for i in range(21)]
    poly = sp.Poly(sum(signed[i]*z**(i-7) for i in support),z)
    if poly.degree()!=11 or poly.eval(1)!=-1 or sp.gcd(poly, sp.Poly(z**21-1,z)).degree():
        raise AssertionError(pair)
    hist[sp.Matrix(21,21,lambda i,j:signed[(i-j)%21]).det(method="domain-ge")] += 1
check("all ten signings are cyclic with the stated determinant counts",
      hist == {-524288:1, -260096:6, -88064:3})
check("exact inverse denominators", sp.ilcm(*(a.q for a in B.inv()))==8)
check("positive intensities cannot distinguish a global sign",
      (B.T*v).applyfunc(lambda a:a**2)==(B.T*(-v)).applyfunc(lambda a:a**2))
print(f"{passed}/{passed} checks passed.")
