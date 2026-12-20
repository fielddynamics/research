"""Python 3 with sympy and mpmath. Exact algebra, then numerical checks."""
import sympy as s
import mpmath as mp
from itertools import product
r=s.Rational
W=s.Matrix([[6,1,1,1],[1,0,2,2],[1,2,0,2],[1,2,2,0]])/9
F=W+s.diag(0,4,4,4)/9
o=s.ones(4,1)
d=s.Matrix([3,-1,-1,-1])
assert F*o==o and F.T*o==o and 9*F*d==5*d
assert (9*F).eigenvals()=={9:1,5:1,2:2}
assert r(5,9)**2/r(2,9)**2==r(25,4)
D=range(4)
X=list(product(D,repeat=3))
def mul(a,b):
    return 0 if a*b==0 else 1+(a+b-2)%3
def orb(x):
    return tuple(sorted(tuple(mul(a,t) for t in x) for a in (1,2,3)))
def L(x):
    a,b,c=x
    return mul(2,c),a^c,b^c
def B(x):
    a,b,c=x
    return c,a^c,b
def scale(x):
    return tuple(mul(2,t) for t in x)
def add(f,g):
    return lambda x:tuple(a^b for a,b in zip(f(x),g(x)))
def cycles(f):
    pts=set(map(orb,X[1:]))
    out=[]
    while pts:
        v=pts.pop()[0]
        k=1
        while orb(f(v)) in pts:
            v=f(v)
            pts.remove(orb(v))
            k+=1
        out.append(k)
    return sorted(out)
assert cycles(L)==[21] and cycles(lambda x:scale(B(x)))==[7,7,7]
assert cycles(add(B,scale))==[21]
y=(1,0,0)
for _ in range(21): y=add(B,scale)(y)
print("H^21 on e1",y)
print('B+omega I cycles',cycles(add(B,scale)))
v=(1,0,0)
V=[]
for i in range(21):
    V.append(v)
    v=L(v)
assert v==scale(V[0])
def wave(x,v):
    a,b,c=[mul(p,q) for p,q in zip(x,v)]
    return 3 if a^b^c==0 else -1
U=s.Matrix([[wave(x,v) for v in V] for x in X])
H=s.ones(64,1).row_join(U)
left=s.diag(r(1,64),*([r(1,192)]*21))*H.T
assert left*H==s.eye(22)
def restrict(P):
    R=left*P*H
    assert P*H==H*R
    return R
K=s.kronecker_product
last=restrict(K(s.eye(16),F))
coarse=[0,1,2,5,15,17]
fine=[i for i in range(22) if i not in coarse]
assert last.extract(coarse,fine)==s.zeros(6,16) and last.extract(coarse,coarse)==s.eye(6)
raw=restrict(K(W,W,W))
closed=restrict(K(F,F,F))
assert (729*raw).eigenvals()=={343:1,147:3,63:3,27:1,28:6,12:6,-8:2}
assert (729*closed).eigenvals()=={729:1,405:3,225:3,125:1,36:6,20:6,8:2}
order=[i-1 for i in coarse[2:]]
def weights(w): return s.diag(*[w if i in order else 1 for i in range(21)])
C=s.eye(21)[:,list(range(1,21))+[0]]
for name,P in [('last',last),('tensor',closed)]:
    T=P[1:,1:]
    assert P[0,0]==1 and P[0,1:]==s.zeros(1,21) and P[1:,0]==s.zeros(21,1)
    assert all(t>=0 for t in T)
    assert (C*T)**21!=s.eye(21)*T.det()
    print(name,'nonzero outputs of station 2',[(i,x) for i,x in enumerate(T[:,2]) if x])
    for sign in [1,-1]:
        step=C*T*weights(sign)
        assert step**21!=s.eye(21)*step.det()
        print(name,'sign',sign,'trace step',step.trace())
        green=(s.eye(21)-step).inv()
        ratio=(weights(0)*green).trace()/(weights(-1)*green).trace()
        assert ratio!=r(17,13)
        print("same-kernel weighted trace ratio",ratio.evalf(13))
a,b,c=s.symbols('t1 t2 t3')
p=a*b**4*c**16
A=C*s.diag(*[a if i==0 else b if i in order else c for i in range(21)])
N=sum((A**k for k in range(21)),s.zeros(21))
assert (s.eye(21)-A)*N==(1-p)*s.eye(21)
assert N.diagonal()==s.ones(1,21)
for w in [0,-1,1]:
    assert (weights(w)*N).trace()==17+4*w
print('Closure, both spectra and resolvent verified.')
# Solar benchmark: positive conormal jump j4 P4, exterior decaying.
mu=r(3,5)
eta=r(7,5)
beta=1/eta
k=1-beta
t=s.symbols('t')
P4=s.legendre(4,t)
D0=1-k*t**2
poly=s.Poly(P4*(k*D0+3*(beta**2*t**2-(1-t**2)/2)),t)
# t=sin(theta)/sqrt(k). Integrate cos^(2j-4) for j=0..3.
u=s.sqrt(k/beta)
theta=s.atan(u)
ints=[u+u**3/3,u,theta,(theta+u*beta)/2]
def moment(n):
    return sum((-1)**j*s.binomial(n,j)*ints[j] for j in range(n+1))/k**(n+r(1,2))
coef=s.simplify(-sum(poly.nth(2*n)*moment(n) for n in range(4))/(mu*s.sqrt(eta)))
mp.mp.dps=50
bb=mp.mpf(5)/7
def integrand(t):
    dd=1-(1-bb)*t*t
    return (35*t**4-30*t**2+3)/8*((1-bb)*dd+3*(bb**2*t*t-(1-t*t)/2))/dd**mp.mpf('2.5')
check=-mp.sqrt(bb)*mp.quad(integrand,[0,1])/mp.mpf('.6')
assert abs(mp.mpf(str(coef.evalf(55)))-check)<mp.mpf('1e-48')
print('jump coefficient',coef,coef.evalf(16))
# Alternative interior boundary conditions, cylindrical radius squared h.
h,z=s.symbols('h z')
A2,A4,A0=s.symbols('A2 A4 A0')
f=A0+A2*(z**2-eta*h/2)+A4*(z**4-3*eta*h*z**2+3*eta**2*h**2/8)
assert s.expand(4*s.diff(f,h)+4*h*s.diff(f,h,2)+eta*s.diff(f,z,2))==0
for typ,expr in [('Dirichlet',f),('Neumann',mu*(2*h*s.diff(f,h)+eta*z*s.diff(f,z)))]:
    eq=s.Poly(expr.subs({h:1-t*t,z:t})-P4,t)
    sol=s.solve(eq.all_coeffs(),[A0,A2,A4],dict=True)[0]
    print(typ,sol,'coefficient',(2+eta)*sol[A2])
gs=6.7e-14
j=gs*4.3e-9
R=1.44*3.085677581491367e16
print('Q2 for jump',float(coef)*j/R,'benchmark ratio',3.4e-27/abs(float(coef)*j/R))
# Verify the repaired generator on every vector and test the purported ratio.
for x in X:
    y=x
    for i in range(1,22):
        y=add(B,scale)(y)
        if i==3: assert y==scale(add(B,lambda t:B(B(t)))(x))
        if i==7: assert y==add(B,lambda t:scale(scale(B(B(t)))))(x)
        if i==21: assert y==scale(x)
print("All generator identities checked on 64 vectors.")
