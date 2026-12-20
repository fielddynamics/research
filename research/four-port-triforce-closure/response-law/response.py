"""Exact checks for a proposed two-chamber response law. Run python response.py."""
import sympy as s
from itertools import product
import csv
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
Ks=[restrict(kron(*([I]*j+[I-F]+[J]*(2-j)))) for j in range(3)]
for D,K,n in zip(Ds,Ks,[1,4,16]):
    assert K.rank()==D.rank()==n and D*K==K and K==K.T
    print('rank, reflected trace, difference trace',n,21-n,21-2*n)
K=Ks[1]
D=Ds[1]
assert (9*K).eigenvals()=={0:17,4:2,7:2}
assert [j for j in range(21) if D[j,j]]==[1,4,14,16]
x=s.symbols('x',positive=True,real=True)
# Dimensionless x = omega*Z/(2*kappa), using exp(i*omega*t).
Rstar=Id-D
Sstar=Id-2*D
Ps=[Rstar,(7*D-9*K)/3,(9*K-4*D)/3]
assert sum(Ps,s.zeros(21))==Id
for P,lam in zip(Ps,[0,s.Rational(4,9),s.Rational(7,9)]):
    assert P**2==P and P.T==P and K*P==lam*P
S=sum((P*(s.I*x-lam)/(s.I*x+lam) for P,lam in zip(Ps,[0,s.Rational(4,9),s.Rational(7,9)])),s.zeros(21))
R=(Id+S)/2
T=(Id-S)/2
def check(M):
    assert M.applyfunc(s.cancel)==s.zeros(21)
check((s.I*x*Id+K)*S-(s.I*x*Id-K))
check(R.H*R+T.H*T-Id)
check(R.H*T+T.H*R)
assert S.applyfunc(lambda y:s.limit(y,x,0))==Sstar
assert Rstar.trace()/Sstar.trace()==s.Rational(17,13)
print('Unitary two-sided scattering and low frequency ratio verified.')
M=restrict(kron(F,F,F))
C=Id[:,list(range(1,21))+[0]]
direct=s.diag(*M.diagonal())
rows=[]
for i,v in enumerate(V):
    k=sum(j!=0 for j in v)
    amp=s.Rational(3**k+2,9**k)
    total=s.Rational(11**k+2*7**k,81**k)
    assert M[i,i]==amp and M[:,i].dot(M[:,i])==total
    rows.append([i,''.join(map(str,v)),k,amp,amp**2,total,total-amp**2])
with open('gains.csv','w',newline='') as out:
    w=csv.writer(out)
    w.writerow(['station','frequency','support','matched amplitude','matched intensity','total intensity','other outputs'])
    w.writerows(rows)
assert (C*direct)**21==direct.det()*Id
assert (C*M)**21!=M.det()*Id
assert M.det()==s.Rational(5**18*2**30,9**48)
for title,P in [('matched',direct.det()**2),('determinant',M.det()**2),('total product',s.prod(row[5] for row in rows))]:
    print(title,'product',float(P),'geometric mean',float(P**s.Rational(1,21)))
print('Station groups',[[row[0] for row in rows if row[2]==k] for k in (1,2,3)])
print('Relative to alpha^21, matched:',float(direct.det()**2*137.035999177**21))
print('energy ratio for one-side vs differential excitation',Rstar.trace()/Id.trace())
# Add a weak in-phase reference at amplitude e/2 before the bond.
e=s.symbols('e',real=True)
for Y,expected in [(Rstar,17),(Sstar,13)]:
    partial=s.prod(1+e*y/2 for y in Y.diagonal())
    assert (partial**2).diff(e).subs(e,0)==expected
    # Multiplicativity also gives this slope for the normalized Gram determinant
    # when the bond mixes stations.
    assert (M*(Id+Y/2)).det()==M.det()*partial.subs(e,1)
print('Interference slopes verified.')
# Nested prefix reflections on V. Distinguish R1 and R2 from the scattering R.
P1=restrict(kron(I,J,J))
P2=restrict(kron(I,I,J))
assert P1*P2==P2*P1==P1 and P2-P1==D
R1,R2=2*P1-Id,2*P2-Id
assert R1.T*R1==R2.T*R2==Id
assert R1*R2==R2*R1==Sstar==Ds[0]-Ds[1]+Ds[2]
assert (Id+Sstar)/2==Rstar==Ds[0]+Ds[2]
assert Sstar.T*Sstar==Id and Sstar.trace()==13 and Rstar.trace()==17
assert (Rstar.T*Rstar).trace()/(Sstar.T*Sstar).trace()==s.Rational(17,21)
assert M*P1==P1*M and M*P2==P2*M and M*Sstar==Sstar*M
assert C*M!=M*C and C*Sstar!=Sstar*C
# Product of the signed matched amplitudes equals that of the unsigned ones.
assert (C*Sstar*direct)**21==direct.det()*Id
step=C*Sstar*M
assert step**21!=M.det()*Id
for name,A in [('signed matched',C*Sstar*direct),('signed mixed',step)]:
    green=(Id-A).inv()
    ratio=(Rstar*green).trace()/(Sstar*green).trace()
    assert (ratio==s.Rational(17,13))==(name=='signed matched')
    print(name,'weighted Green trace ratio',ratio,ratio.evalf(14))
# Sector intersection table.
d=s.Matrix([3,-1,-1,-1])
E=J+d*d.T/12
sectors=[restrict(sum((kron(*[I-E if b else E for b in bits])
         for bits in product((0,1),repeat=3) if sum(bits)==k),s.zeros(64))) for k in (0,2,3)]
assert all(Y*Z==Z*Y for Y in Ds for Z in sectors)
assert [[(Y*Z).trace() for Z in sectors] for Y in Ds]==[[1,0,0],[2,2,0],[4,10,2]]
fano=[i for i,v in enumerate(V) if len(set(v)-{0})==1]
assert fano==[0,1,2,7,14,15,20]
print('Nested reflections, signed routing, joint ranks and Fano indices verified.')
