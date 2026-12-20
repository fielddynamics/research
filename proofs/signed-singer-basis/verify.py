"""Rebuild the orbit from the field action. Check signed synthesis by two routes."""
from itertools import product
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


pts = list(product(range(4), repeat=3))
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
check("all three grades visible", Counter(1 if not b and not c else 2 if not c else 3
      for a,b,c in orbit)=={1:1,2:4,3:16})
check("signed mask grades", Counter(2 if not orbit[i][2] else 3 for i in support)=={2:1,3:4})
check("dual detector reconstruction", B.T.inv()*B.T==I)
check("exact inverse denominators", sp.ilcm(*(a.q for a in B.inv()))==8)
check("positive intensities cannot distinguish a global sign",
      (B.T*v).applyfunc(lambda a:a**2)==(B.T*(-v)).applyfunc(lambda a:a**2))
print(f"{passed}/{passed} checks passed.")
