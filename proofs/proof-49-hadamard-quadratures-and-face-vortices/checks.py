"""Additional exact checks. Run python checks.py beside verify.py (SymPy)."""
from math import prod
from itertools import combinations, product
from collections import defaultdict, Counter
import sympy as S
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
sgn=list(product((-1,1),repeat=3))
def point(s,k):return tuple(c*int(j==k) for j,c in enumerate(s))
tiles=[set()]
Y={}
X={}
for s in sgn:
    Y[s]=len(tiles)
    tiles.append({point(s,j) for j in range(3)})
for s in sgn:
    for k in range(3):
        X[s,k]=len(tiles)
        tiles.append({s}|{point(s,j) for j in range(3) if j!=k})
groups=defaultdict(list)
for j,T in enumerate(tiles):
    for a,b in combinations(T,2):groups[frozenset((a,b))].append(j)
assert Counter(map(len,groups.values()))=={2:24,4:12}
contacts=list(groups.values())+[[0,j] for j in Y.values()]
B=S.zeros(44,33)
for k,g in enumerate(contacts):
    for i in g:B[k,i]=1
A=S.zeros(33)
edges=[]
for i,j in combinations(range(33),2):
    if (i==0 and j<=8) or len(tiles[i]&tiles[j])==2:
        A[i,j]=A[j,i]=1
        edges.append((i,j))
assert len(edges)==104
counts=S.diag(8,*([4]*8),*([3]*24))
deg=S.diag(8,*([10]*8),*([5]*24))
assert B.T*B==A+counts
assert S.diag(*(B.T*B*S.ones(33,1))) - B.T*B==deg-A
assert A*S.ones(33,1)==deg*S.ones(33,1)
print('PASS  36 segments + 8 spokes. 104 bonds. Exact incidence and Laplacian identities.')
eta=S.symbols('eta',real=True)
I=S.I
omega=(-1+I*S.sqrt(3))/2
D=[1,omega,omega**2]
V=S.zeros(33,1)
U=S.zeros(33,1)
for s in sgn:
    a,b,c=s
    p=a*b*c
    V[Y[s]]=-2*eta*p*(a+I*b)
    U[Y[s]]=2*eta*p*(a+I*b)
    z=(2*a-I*b,-a+2*I*b,-a-I*b)
    q=(-2*I*b,-2*a,-2*(a+I*b))
    for k in range(3):
        V[X[s,k]]=S.expand(p*(D[k]+eta*z[k]))
        U[X[s,k]]=S.expand(D[k]+eta*p*q[k])
for s in sgn:
    a,b,c=s
    assert S.expand(V[Y[-b,a,c]]+I*V[Y[s]])==0
def null(m):assert m.applyfunc(S.expand)==S.zeros(*m.shape)
G=B.T*B
null(G*V-V)
null(G*U-3*U)
for k,g in enumerate(contacts):
    if len(g)==4: null(B[k,:]*V)
print('PASS  All eight turns multiply by -i. Gram eigenvalues 1 and 3 verified.')
print('PASS  All twelve four-tile contact sums vanish for the L=2 witness.')
# Treat the auxiliary variables as dynamical on an enlarged graph as a control.
H=S.zeros(77)
H[:33,33:]=-B.T
H[33:,:33]=-B
F=V.col_join(B*V)
null(H*F+F)
for k,g in enumerate(contacts):
    for j in g:
        if j<=8: assert S.expand(S.im(S.conjugate(V[j])*F[33+k]))==0
print('PASS  Explicit auxiliary-site control has zero medial channel currents.')
# Generalized weighted Laplacian with arbitrary positive origin mass.
muO=S.symbols('muO',positive=True)
for E,v in [(5,U),(7,V)]:
    mass=1+S.Rational(6,E)
    M=S.diag(muO,*([mass]*8),*([1]*24))
    null((deg-A-E*M)*v)
    assert (deg-A-E*S.eye(33))*v != S.zeros(33,1)
    null(S.ones(8,8)*v[1:9,:])
    print('PASS  Weighted Laplacian E/t =',E,'medial mass =',mass)
# Independent symbolic check of the weak graph equation with arbitrary bond rates
# and of the translated-kernel line identity using a degree-four test polynomial.
f=S.Matrix(S.symbols('f:33'))
inc=S.zeros(33,len(edges))
J=S.Matrix(S.symbols('J:104'))
for k,(i,j) in enumerate(edges):inc[i,k]=-1;inc[j,k]=1
assert S.expand((f.T*inc*J)[0]-sum(J[k]*(f[j]-f[i]) for k,(i,j) in enumerate(edges)))==0
x,y,z,s=S.symbols('x y z s')
K=x**2*y*z+y**3+x*y-z**2
xx=(x,y,z)
a=S.symbols('a:3')
b=S.symbols('b:3')
r=[a[i]+s*(b[i]-a[i]) for i in range(3)]
L=K.subs(dict(zip(xx,[xx[i]-r[i] for i in range(3)])))
assert S.expand(L.diff(s)+sum((b[i]-a[i])*L.diff(xx[i]) for i in range(3)))==0
print('PASS  Arbitrary 104-bond weak balance. Kernel chain-rule polynomial control.')

# Generalized static contact energy. Each row of B gets its geometric class.
alpha,beta,gamma=S.symbols('alpha beta gamma',positive=True)
weights=[gamma if 0 in row else (alpha if len(row)==2 else beta) for row in contacts]
Gw=B.T*S.diag(*weights)*B
null(Gw.subs(gamma,alpha)*V-alpha*V)
second=(alpha-2*beta)**2/alpha
h=2-2*beta/alpha
V2=S.zeros(33,1)
for s in sgn:
    a,b,c=s
    parity=a*b*c
    V2[Y[s]]=eta*parity*(a+I*b)
    direction=[h*a-I*b, -a+h*I*b, -a-I*b]
    for j in range(3):
        V2[X[s,j]]=D[j]+eta*parity*direction[j]
    for j in range(3):
        v,w=[V2[X[s,k%3]] for k in [j,j+1]]
        assert S.expand(S.im(S.conjugate(v)*w).subs(eta,0)-S.sqrt(3)/2)==0
null(Gw.subs(gamma,second)*V2-(alpha+2*beta)*V2)
for s in sgn:
    a,b,c=s
    assert S.expand(V2[Y[-b,a,c]]+I*V2[Y[s]])==0
for bits in product((0,1),repeat=3):
    k=sum(bits)
    T=S.zeros(33,4+int(k==0))
    if k==0:T[0,4]=1
    for s in sgn:
        factor=prod(s[i]**bits[i] for i in range(3))
        for i in range(3):T[X[s,i],i]=factor
        T[Y[s],3]=factor
    N=S.zeros(T.cols)
    for i in range(3):
        for j in range(3):N[i,j]=alpha
        N[i,i]+=alpha+2*beta*(1-bits[i])
        N[3,i]=N[i,3]=2*beta*(1-bits[i])
    N[3,3]=gamma+2*beta*(3-k)
    if k==0:N[3,4],N[4,3],N[4,4]=gamma,8*gamma,8*gamma
    null(Gw*T-T*N)
    # Solve directly for gamma with prescribed y=1.
    if k in (1,2):
        for energy,expected in [(alpha,alpha),(alpha+2*beta,second)]:
            a0=N-energy*S.eye(4)
            rhs=a0[:,3]
            augmented=a0[:,:3].row_join(rhs.diff(gamma))
            solutions=S.linsolve((augmented,-rhs.subs(gamma,0)))
            assert S.cancel(next(iter(solutions))[-1]-expected)==0
print('PASS  Weighted Walsh equations, both resonance branches and exact 33-site witnesses.')
# Check that equal geometric length for the tile edges does not extend
# to the rays from the origin to medial centroids.
def norm2(a,b): return sum((u-v)**2 for u,v in zip(a,b))
assert {norm2(*seg) for seg in groups}=={2}
assert {norm2([S.Rational(t,3) for t in s],(0,0,0)) for s in sgn}=={S.Rational(1,3)}
from itertools import permutations
id4=S.eye(4)
sector=S.Matrix([[2,1],[1,4]])/18
F=S.diag(0,4,4,4)/9
for i,j in permutations((1,2,3),2):
    F+=id4[[0,i],:].T*sector*id4[[0,j],:]
assert F==S.Matrix([[6,1,1,1],[1,4,2,2],[1,2,4,2],[1,2,2,4]])/9
ang=S.Matrix([[3,1,1,1]])/6
K=F+S.ones(4,1)*ang*(id4-F)
assert ang*K==ang and K==S.Matrix([[21,2,2,2],[6,11,5,5],[6,5,11,5],[6,5,5,11]])/27
assert K*S.ones(4,1)==S.ones(4,1) and F*S.ones(4,1)==S.ones(4,1)
assert not (F.free_symbols | K.free_symbols)
print('PASS  Port matrices, segment and spoke lengths, angular weights and conserved means.')
