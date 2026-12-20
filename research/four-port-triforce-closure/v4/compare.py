"""Compare Gram and tensor sectors in the same real orthonormal station basis."""
from itertools import product
import sympy as s
from model import B, C, I, Id, J, M, kron, restrict

G=B.T*B
assert G==B*B.T and C*G==G*C
eigs=(1,2,8,16)
P={a:s.prod((G-b*Id)/(a-b) for b in eigs if b!=a) for a in eigs}
A=[P[1]+P[8],P[2],P[16]]
d=s.Matrix([3,-1,-1,-1])
E=J+d*d.T/12
Q=[restrict(sum((kron(*[I-E if j else E for j in bits])
                 for bits in product((0,1),repeat=3) if sum(bits)==k),s.zeros(64)))
   for k in (0,2,3)]
for family in (A,Q):
    assert sum(family,s.zeros(21))==Id
    assert [p.trace() for p in family]==[7,12,2]
    assert all(p==p.T==p**2 for p in family)
assert all(M*q==q*M for q in Q)
def common(p,q):
    return 21-(2*Id-p-q).to_DM().rank()
for name,rows in [('Individual',list(P.values())),('Grouped',A)]:
    print(name,'Gram vs tensor (0,2,3 circulating)')
    print('Intersection ranks',[[common(p,q) for q in Q] for p in rows])
    print('Overlap traces', [[(p*q).trace() for q in Q] for p in rows])
for p,q in zip(A,Q):
    print('Matched rank',p.trace(),'commutator rank',(p*q-q*p).rank())
    print('Full compression polynomial (including ambient zeros)',s.factor((p*q*p).charpoly().as_expr()))
    print('common vectors',[(v*s.ilcm(*[a.q for a in v])).T.tolist()[0] for v in (2*Id-p-q).nullspace()])
x=s.Symbol('x')
for m in (1,3,7,21):
    print('order',m,'Gram scalar',s.rem(sum(G[i,0]*x**i for i in range(21)),s.cyclotomic_poly(m,x),x))

# An independent test using period projectors and column-space ranks.
def period(m):
    return sum((C**j for j in range(0,21,m)),s.zeros(21))*s.Rational(m,21)
L1,L3,L7=map(period,(1,3,7))
assert L3*L7==L1
assert G==2*Id+6*L7+14*L3-21*L1
assert A==[L7,Id-L3-L7+L1,L3-L1]
expected=[[1,0,0],[0,4,0],[0,0,0]]
for i,p in enumerate(A):
    for j,q in enumerate(Q):
        rank=p.trace()+q.trace()-p.row_join(q).to_DM().rank()
        assert rank==common(p,q)==expected[i][j]
        assert p*q!=q*p
assert A[0]*s.ones(21,1)==Q[0]*s.ones(21,1)==s.ones(21,1)
assert (A[2]*Q[2]*A[2]).eigenvals()=={0:19,s.Rational(1,7):1,s.Rational(1,63):1}
assert (A[0]*Q[0]*A[0]).rank()==6
assert [p[i,i] for p in A for i in range(21)]==[p.trace()/21 for p in A for i in range(21)]
assert Q[0][0,0]==1 and Q[0][3,3]==s.Rational(1,9)
print("Period formulas, intersection ranks and projector checks passed.")
