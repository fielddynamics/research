"""Exact three-port test. Python 3 and SymPy. Run with assertions enabled."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from model import C, F, M, S, T, v, s, Ds, Id
H=C**7
orbits=[[j,j+7,j+14] for j in range(7)]
assert [o for o in orbits if all(sum(D[i,i] for i in o)==1 for D in Ds)]==[[0,7,14]]
P=Id[[0,7,14],:]
R=s.eye(3)[:,[1,2,0]]
assert P*H==R*P
assert P*(C*S)**7==R*P
w=P*v
assert w==s.Matrix([0,1,1])
L=s.Matrix([[0,-1,1],[1,-1,0]])
B=s.Matrix([[0,-1],[1,-1]])
assert L*R==B*L and B**3==s.eye(2)
G=s.Matrix([[2,-1],[-1,2]])
assert B.T*G*B==G
K=s.diag(1,R)
Z=s.zeros(2,1).row_join(L)
assert F*K==K*F and Z*F==s.Rational(2,9)*Z and Z*K==B*Z
def read(u):
    a,b=u
    assert a*a+b*b
    return 17+4*(a*a-b*b)/(a*a+b*b)
expected=[13,17,21,13]
f=s.Matrix([0,*w])
for n in range(7):
    u=Z*f
    assert u==s.Rational(2,9)**n*B**n*L*w
    assert read(u)==expected[n%3]
    print("port",n,list(u),read(u))
    f=K*F*f
# Check all six choices of ordered edges sharing one reference.
from itertools import permutations
for i,j,k in permutations(range(3)):
    A=s.Matrix([s.eye(3).row(i)-s.eye(3).row(k),s.eye(3).row(j)-s.eye(3).row(k)])
    print("numerator, denominator, reference",i,j,k,[read(A*R**n*w) for n in range(3)])
# Fixed chamber junction, compress onto chamber polarization (a+b,a-b).
a,b=s.symbols('a b',real=True)
D=Ds[1]
E=Id-D
J=E.row_join(D).col_join(D.row_join(E))
V=((a+b)*Id).col_join((a-b)*Id)
assert (V.T*J*V-2*((a*a+b*b)*E+(a*a-b*b)*D)).expand()==s.zeros(21)
assert (C*S)**21==Id
assert L*P*M != s.Rational(2,9)*L*P
for name,A in [('ideal signed',(C*S)**7),('seven common',(C*M)**7),('seven difference',T**7),('one coarse signed',H*S*M)]:
    y=v
    out=[]
    for n in range(4):
        out.append(read(L*P*y))
        y=A*y
    assert (out==expected)==(name=='ideal signed')
    print(name,[float(t) for t in out])
y=z=v
out=[]
for n in range(4):
    out.append(read(L*P*(y+z)/2))
    y=(C*M)**7*y
    z=T**7*z
assert out!=expected
print("seven same side",[float(t) for t in out])
# A repeated eigenvalue after 21 steps is necessary for a nonzero
# exact two-dimensional rotation quotient at seven-step sampling.
# Certify simple spectrum by reduction of the integer-scaled matrix.
p=1000003
assert s.isprime(p)
def poly(A):
    X=729*A
    assert all(t.is_Integer for t in X)
    Y=Id
    for _ in range(21):
        Y=(X*Y)%p
    return Y.charpoly().as_poly().set_modulus(p)
f=poly(C*M)*poly(T)
print("degree and gcd degree",f.degree(),f.gcd(f.diff()).degree())
assert f.degree()==42 and f.gcd(f.diff()).degree()==0
