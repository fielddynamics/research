"""Common Chapter 6 coordinates for the central-zero v4 bond."""
import sympy as s
from itertools import product
I=s.eye(4)
J=s.ones(4)/4
F=s.Matrix([[6,1,1,1],[1,4,2,2],[1,2,4,2],[1,2,2,4]])/9
def mul(a,b):
    return 0 if a*b==0 else 1+(a+b-2)%3
def L(x):
    a,b,c=x
    return mul(2,c),a^c,b^c
X=list(product(range(4),repeat=3))
v=(1,0,0)
V=[]
for _ in range(21):
    V.append(v)
    v=L(v)
def wave(x,v):
    a,b,c=[mul(p,q) for p,q in zip(x,v)]
    return 3 if a^b^c==0 else -1
U=s.Matrix([[wave(x,v) for v in V] for x in X])
assert U.T*U==192*s.eye(21)
def restrict(M):
    A=U.T*M*U/192
    assert M*U==U*A
    return A
kron=s.kronecker_product
Id=s.eye(21)
Ds=[restrict(kron(*([I]*j+[I-J]+[J]*(2-j)))) for j in range(3)]
M=restrict(kron(F,F,F))
S=Id-2*Ds[1]
C=Id[:,list(range(1,21))+[0]]
T=C*S*M
v=s.Matrix([1 if i in (7,14) else -1 if i in (9,15,18) else 0 for i in range(21)])
B=s.Matrix.hstack(*[C**j*v for j in range(21)])
