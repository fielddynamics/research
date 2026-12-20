"""Exact receiver checks for the pasted companion search, using SymPy.
The only numerical results are spectral radii from charpoly roots.
Run python receiver_check.py without -O.
"""
from itertools import product
import sympy as s
D=range(4)
X=list(product(D,repeat=3))
I=s.SparseMatrix.eye(64)
def mul(a,b):
    return 0 if a*b==0 else 1+(a+b-2)%3
def perm(f):
    cols=[X.index(f(*x)) for x in X]
    assert len(set(cols))==64
    return s.SparseMatrix(I[:,cols])
G=perm(lambda a,b,c:tuple(mul(2,x) for x in (a,b,c)))
Q=(I+G+G**2)/3
assert G**3==I
def orbit_basis(g):
    """Unnormalized indicators of the supplied permutation's orbits."""
    seen=set()
    cols=[]
    for i in range(64):
        if i in seen: continue
        v=I[:,i]
        o=v+g*v+g**2*v
        ids=[k for k,t in enumerate(o) if t]
        seen.update(ids)
        cols.append(o/3 if len(ids)==1 else o)
    B=s.Matrix.hstack(*cols)
    assert g*B==B and B.T*B==s.diag(1,*([3]*21))
    return B
def left(B):
    return (B.T*B).inv()*B.T
def restrict(A,B):
    R=left(B)*A*B
    assert A*B==B*R
    return R
def find_shift():
    for c0,c1,c2 in product((1,2,3),D,D):
        # A primitive cubic has no field root.
        if any((mul(mul(x,x),x)^mul(c2,mul(x,x))^mul(c1,x)^c0)==0 for x in D): continue
        M=perm(lambda a,b,c:(b^mul(a,c2),c^mul(a,c1),mul(a,c0)))
        if M**21==G and M**9!=I:
            assert M**63==I and M*G==G*M
            print('c2,c1,c0:',c2,c1,c0)
            return M
    raise ValueError
M=find_shift()
W=s.Matrix([[6,1,1,1],[1,0,2,2],[1,2,0,2],[1,2,2,0]])/9
one=s.ones(4,1)
d=s.Matrix([3,-1,-1,-1])
assert 9*W*one==6*one+d and 9*W*d==3*one+4*d
J4=one*one.T/4
Pc=s.eye(4)-J4
assert (9*W).eigenvals()=={7:1,3:1,-2:2}
assert (9*Pc*W*Pc).eigenvals()=={0:1,4:1,-2:2}
assert (s.Rational(4,9)/s.Rational(-2,9))**2==4
kron=s.kronecker_product
P0,P1,P2=[kron(s.eye(4**k),s.ones(4**(3-k))/(4**(3-k))) for k in range(3)]
D1,D2,D3=P1-P0,P2-P1,I-P2
T=kron(s.eye(16),W)
assert T*G==G*T
B=orbit_basis(G)
assert B*left(B)==Q
assert [(Q*A).rank() for A in (D1,D2,D3,P2)]==[1,4,16,6]
assert (9*restrict(T,B)).eigenvals()=={7:6,3:6,-2:10}
assert (Q*P2*T*Q*D3).rank()==6
dark=Q*kron(s.eye(16),Pc-d*d.T/12)
assert dark.rank()==10 and 9*T*dark==-2*dark and P2*T*dark==s.zeros(64)
# Same Walsh convention as the pasted script. Check the dual orbits directly.
h=s.Matrix([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]])/2
H=kron(h,h,h)
assert H*H==I
Ghat=H*G*H
assert Ghat==G**2
V=H*orbit_basis(Ghat)[:,1:]
assert V*left(V)==Q-P0
C=restrict(M,V)
assert C**21==s.eye(21) and sum((C**j for j in range(21)),s.zeros(21))==s.ones(21)
t1,t2,t3=s.symbols('t1 t2 t3')
J21=s.zeros(21)
for Dk,tk,n in [(D1,t1,1),(D2,t2,4),(D3,t3,16)]:
    block=restrict(Dk,V)
    assert block.is_diagonal() and block.trace()==n
    J21+=tk*block
assert (C*J21)**21==t1*t2**4*t3**16*s.eye(21)
print('Spectrum, dark modes, transfer and symbolic return passed.')
# Constant followed by 21 zero-sum columns, all kept unnormalized.
F=s.ones(64,1).row_join(V)
def radius(A):
    roots=[]
    for factor,multiplicity in A.charpoly().as_poly().factor_list()[1]:
        roots.extend(factor.nroots(n=24,maxsteps=500))
    return max(abs(complex(z)) for z in roots)
for name,R in [('A local',D3*T*D3),('global',(I-P0)*T*(I-P0)),('B retained',T)]:
    Z=restrict(M*R,F)
    power=Z**21
    assert power[1:,1:]!=power[1,1]*s.eye(21)
    ranks=[(Z**j)[:,1:].to_DM().rank() for j in (1,2,3,4,21)]
    if name=='B retained':
        assert Z[0,1:]!=s.zeros(1,21) and Z[1:,0]!=s.zeros(21,1)
    else:
        assert Z[0,:]==s.zeros(1,22) and Z[:,0]==s.zeros(22,1)
    print(name,'ranks from V at steps 1,2,3,4,21:',ranks,'rho:',radius(Z))
    print('21-step mean leakage rank:',power[0,1:].rank())
# Mapping chapter addresses to central-zero coordinates requires conjugating the switch too.
S=perm(lambda a,b,c:(a,b,c^a))
assert S*S==I and S*G==G*S and S*M!=M*S
assert (S*M*S)*(S*T*S)==S*(M*T)*S
print('All exact assertions passed.')
# Compare Chapter 6 in original abc addresses. Pullback f(L^T x) has
# L^T x = (b,c,omega*a+b+c), and S changes only the bond's centre.
Cbook=perm(lambda a,b,c:(b,c,mul(2,a)^b^c)).T
assert Cbook**21==G**2
book=restrict(Cbook*S*D3*T*D3*S,V)
print('Chapter 6 local projection ranks at steps 1..6,21:',
      [(book**j).to_DM().rank() for j in [1,2,3,4,5,6,21]])
# Joint dimensions of the two decompositions in the central-zero convention.
bright=J4+d*d.T/12
circulating=s.eye(4)-bright
sectors=[]
for count in [0,2,3]:
    sector=sum((kron(*[circulating if bit else bright for bit in bits])
                for bits in product([0,1],repeat=3) if sum(bits)==count),s.zeros(64))
    sectors.append(restrict(sector,V))
joint=[]
for grade in [D1,D2,D3]:
    R=restrict(grade,V)
    assert all(R*P==P*R for P in sectors)
    joint.append([(R*P).trace() for P in sectors])
assert joint==[[1,0,0],[2,2,0],[4,10,2]]
print('Grade by circulating count:',joint)
local=restrict(M*D3*T*D3,V)
image=local**4
assert image.rank()==(local**5).rank()==7
assert ((s.eye(21)-sectors[0])*image).rank()==7
print('Intersection of stable image with all-bright contrasts:',
      7-((s.eye(21)-sectors[0])*image).rank())
