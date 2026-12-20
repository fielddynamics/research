"""Check the TetB atlas against the chapter's address and frequency conventions."""
from itertools import product
from collections import Counter
import sympy as s

X=list(product(range(4),repeat=3))
def digits(a,b):
    return tuple(2*((a>>i)&1)+((b>>i)&1) for i in (2,1,0))
def mul(a,b):
    return 0 if a*b==0 else 1+(a+b-2)%3
def rotate(x):
    return tuple(mul(3,i) for i in x)
def shared(a,b):
    return any(t in (0,7) for t in (a,b,a^b))
def inner(x):
    return len(set(x))==3
def swap(x):
    return tuple((0,2,1,3)[i] for i in x) if inner(x) else x
def contact(x):
    a,b,c=x
    return (a,b,a^b^c) if inner(x) else x
atlas={digits(a,b):(a,b) for a,b in product(range(8),repeat=2)}
assert set(atlas)==set(X)
shells=Counter()
for x,(a,b) in atlas.items():
    assert digits(b,a^b)==rotate(x)
    assert shared(a,b)==(not inner(x))
    i,j,k=x
    radius=35+64*(i==j)+32*(i==k)+16*(j==k)
    assert radius==(7-2*a)**2+(7-2*b)**2+(7-2*(a^b))**2
    shells[radius, int((i==j)!=(i==k))]+=1
print('Counts by (64 r^2, torsion indicator)',sorted(shells.items()))
v=(1,0,0)
V=[]
for _ in range(21):
    V.append(v)
    a,b,c=v
    v=mul(2,c),a^c,b^c
def h(x,v):
    a,b,c=[mul(i,j) for i,j in zip(x,v)]
    return 4*int((a^b^c)==0)-1
H=s.Matrix([[h(x,v) for v in V] for x in X])
assert H.T*H==192*s.eye(21)
m=s.Matrix([int((i==j)!=(i==k)) for i,j,k in X])
u=s.Matrix([int(shared(*atlas[x])) for x in X])
assert sum(m)==24 and sum(u)==40 and all(a<=b for a,b in zip(m,u))
assert 4*(u-m)==s.ones(64,1)+H[:,15]
mc=m-s.ones(64,1)*s.Rational(3,8)
uc=u-s.ones(64,1)*s.Rational(5,8)
assert mc.dot(mc)==uc.dot(uc)==15 and mc.dot(uc)==9
print('Signed coefficients of the centered masks, multiplied by 8')
for z in (mc,uc):
    print([(i,t) for i,t in enumerate(H.T*z/24) if t])
D=s.diag(*[int(z==0 and y!=0) for x,y,z in V])
modes=[D]
for action in (contact,swap):
    A=H[[X.index(action(x)) for x in X],:]
    S=H.T*A/192
    assert H*S==A and S*S==s.eye(21) and S.trace()==13
    assert S[:,14]==s.eye(21)[:,14]
    modes.append((s.eye(21)-S)/2)
assert D[14,14]==1
for i,j in [(0,1),(0,2),(1,2)]:
    rank=21-modes[i].col_join(modes[j]).rank()
    print('Intersection of even spaces',('depth','contact','exchange')[i],('depth','contact','exchange')[j],rank)
    if i==0 and j==1:assert rank==13
    if i==1 and j==2:assert rank==16
print('All hexagram assertions passed.')
