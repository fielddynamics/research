"""Standalone v4 audit. Run python verify_v4.py with SymPy, assertions enabled.
C sends station j to j+1. U below is the unnormalized Walsh embedding,
so we call the station gauge gauge. All matrices are real unless stated.
"""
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

from itertools import combinations
from collections import Counter
r=s.Rational
assert __debug__
# 1. The gauge is fixed by epsilon[0]=+1 and the forward-shift convention.
sign=list(S.diagonal())
assert S.is_diagonal() and s.prod(sign)==1
eps=[1]
for a in sign:
    eps.append(a*eps[-1])
assert eps.pop()==1
gauge=s.diag(*eps)
assert gauge*gauge==Id and gauge*C*gauge==C*S
x,y,z=s.symbols('t1 t2 t3')
D=x*Ds[0]+y*Ds[1]+z*Ds[2]
assert gauge*C*D*gauge==C*S*D
assert (C*S*D)**21==(C*D)**21==x*y**4*z**16*Id
print('Gauge signs:',eps)
print('Negative gauge stations:',[i for i,e in enumerate(eps) if e==-1])
# Explicit Walsh convention, uniform row first.
H4=s.Matrix([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]])/2
assert H4*F*H4.T==s.diag(1,(2*s.eye(3)+s.ones(3))/9)
A=C*M
assert M*S==S*M and gauge*M!=M*gauge
assert gauge*T*gauge==C*gauge*M*gauge
assert (T[5,16],T[16,5])==(-r(7,81),r(7,81))
assert A[5,16]==A[16,5]==r(7,81)
assert T.trace()==A.trace() and (T**2).trace()!=(A**2).trace()
print('Unsigned and signed two-step traces:',(A**2).trace(),(T**2).trace())
print('Negative two-step loops:',[(i,j) for i,j in combinations(range(21),2) if T[i,j]*T[j,i]<0])
assert T.det()==A.det()==r(5**18*2**30,9**48)
for n in (1,21):
    pos,neg=A**n,T**n
    g=pos.charpoly().as_poly().gcd(neg.charpoly().as_poly())
    assert g.degree()==0
    print('Step count',n,'characteristic gcd:',g.as_expr(),
          'traces:',pos.trace().evalf(12),neg.trace().evalf(12))
# Support-preserving Walsh block for any finite positive duration.
# Diagonal a and off-diagonal b of the contrast block give 2ab+b^2
# between different projective points on the same two-digit support.
a,b=s.symbols('a b',positive=True)
W=H4.T*s.diag(1,(a-b)*s.eye(3)+b*s.ones(3))*H4
for i,j in [(4,16),(15,5)]:
    # Unnormalized physical patterns have squared norm 192.
    val=(U[:,i].T*kron(W,W,W)*U[:,j])[0]/192
    assert s.expand(val-2*a*b-b*b)==0
print('Loop magnitude on each edge for general a,b:',2*a*b+b*b)

# 2. Incidence, the signed line and both choices of constant offset.
flag=[{j for j in range(21) if P[j,j]} for P in Ds]
assert flag[0]=={0} and flag[0]|flag[1]=={j for j,k in enumerate(V) if k[2]==0}
assert flag[2]=={j for j,k in enumerate(V) if k[2]!=0}
line={j for j,(a0,b0,c0) in enumerate(V) if a0^b0^c0==0}
assert line=={7,9,14,15,18} and line&flag[1]=={14}
assert [len(q&line) for q in flag]==[0,1,4]
assert S*v==v-2*Id[:,14] and (Id+S)*v/2==v-Id[:,14]
one=s.ones(64,1)
original=(3*one+U*v)/8
reflected=(3*one+U*S*v)/8
rebased=(one+U*S*v)/8
assert original==s.Matrix([int((i==j)!=(i==k)) for i,j,k in X])
assert reflected==original-U[:,14]/4
assert Counter(reflected)=={r(-3,4):4,r(5,4):12,r(1,4):48}
assert Counter(rebased)=={-1:4,1:12,0:48}
print('Flag intersection:',[sorted(q&line) for q in flag])
print('Original, reflected, rebased counts:',Counter(original),Counter(reflected),Counter(rebased))

# 3. Classical generator; Lindblad extension on populations.
d=s.Matrix([3,-1,-1,-1])
Pc=d*d.T/12
Pl=I-J-Pc
assert all(P*P==P==P.T for P in (J,Pc,Pl))
assert F==J+r(5,9)*Pc+r(2,9)*Pl
u,w=s.symbols('u w',positive=True)  # log(9/5), log(9/2)
Q=-u*Pc-w*Pl
def swap(i,j):
    order=list(range(4))
    order[i],order[j]=order[j],order[i]
    return I[:,order]
rates={(i,j):u/4 if i==0 else (4*w-u)/12 for i,j in combinations(range(4),2)}
assert r(9,2)**4/r(9,5)==r(3645,16)
assert sum((rate*(swap(i,j)-I) for (i,j),rate in rates.items()),s.zeros(4))==Q
rho=s.diag(*s.symbols('p0:4'))
flow=s.zeros(4)
for (i,j),rate in rates.items():
    t=swap(i,j)
    assert t*t.T==t.T*t==I
    flow+=rate*(t*rho*t.T-rho)
assert (flow-s.diag(*(Q*rho.diagonal().T))).applyfunc(s.expand)==s.zeros(4)
def lift(Y,j):
    return kron(*[Y if k==j else I for k in range(3)])
def sum3(Y):
    return sum((lift(Y,j) for j in range(3)),s.zeros(64))
Ac=restrict(sum3(Pc))
Al=restrict(sum3(Pl))
assert Ac*Al==Al*Ac and Ac.trace()==18 and Al.trace()==30
# Check the simultaneous eigenvalue relation for every occupation count.
def projector(Y,m):
    return s.prod((Y-k*Id)/(m-k) for k in range(4) if k!=m)
sectors=[]
for h in range(4):
    for l in range(4-h):
        P=projector(Ac,h)*projector(Al,l)
        if P.trace():
            assert P*P==P and M*P==r(5,9)**h*r(2,9)**l*P
            sectors.append((h,l,P.trace()))
assert sum(n for h,l,n in sectors)==21
print('Central, circulating, multiplicity:',sectors)
# A single jump need not preserve the selected rotation-invariant Hilbert space.
single=lift(swap(0,1),0)*U
assert U*U.T*single!=192*single
# Mixed-unitary generator lives on 64x64 density matrices. Only its diagonal
# population restriction is identified here with the classical generator.
assert 3*len(rates)==18
L1,L2=s.log(r(9,5)),s.log(r(9,2))
mean=(18*L1+30*L2)/21
q=M.det()**r(2,21)
assert s.simplify(q**21 - s.exp(-42*mean)) == 0  # Both bases positive.
alpha=1/s.Rational('137.035999177')
tau=-s.log(alpha)/(2*mean)
for label,val in [('mean amplitude rate',mean),('q(1)',q),('inverse',1/q),
                  ('tau*',tau),('unit-duration reduction (%)',100*(1-tau)),
                  ('relative excess vs target (%)',100*(1/tau-1))]:
    print(label,val.evalf(16))
# For the full positive-duration family the only negative two-edge cycles
# are on two-digit support. Verify using the projective Walsh matrix.
def entry(i,j):
    x,y=V[i],V[j]
    if any(bool(p)!=bool(q) for p,q in zip(x,y)):
        return 0
    return sum(s.prod(a if p==mul(k,q) else b
                      for p,q in zip(x,y) if p) for k in (1,2,3))
Z=s.Matrix(21,21,entry)
assert Z.subs({a:r(1,3),b:r(1,9)})==M
d0,e0=a*a+2*b*b,2*a*b+b*b
difference=((C*Z)**2).trace()-((C*S*Z)**2).trace()
assert s.expand(difference-4*e0*(e0+2*d0))==0
print('Unsigned minus signed two-step trace:',s.factor(difference))
print('All checks passed.')
