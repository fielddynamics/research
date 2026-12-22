"""Standalone algebra checks. Python 3.10+, SymPy, assertions enabled."""
from itertools import combinations, permutations, product
from collections import Counter, defaultdict
from math import prod
import sympy as s
if not __debug__:
    raise RuntimeError("Do not disable assertions")
I=s.I
R=s.Rational
signs=list(product((-1,1),repeat=3))
def axis(a,i):return tuple(x*int(i==j) for j,x in enumerate(a))
def eq(a,b=0):
    d=s.cancel(s.expand(a-b))
    assert d==0,d
def zero(x):
    for a in x:eq(a)
def det(a,b):return s.expand(s.im(s.conjugate(a)*b))
def rotate(a):
    x,y,z=a
    return (-y,x,z)
# Reconstruct the contacts from the 32 actual triangular tiles in 3-space.
cells=[frozenset()]
Y={}; X={}
for a in signs:
    Y[a]=len(cells)
    cells.append(frozenset(axis(a,i) for i in range(3)))
for a in signs:
    for i in range(3):
        X[a,i]=len(cells)
        cells.append(frozenset([a]+[axis(a,j) for j in range(3) if j!=i]))
groups=defaultdict(list)
for j,T in enumerate(cells):
    for e in combinations(T,2):groups[frozenset(e)].append(j)
assert Counter(map(len,groups.values()))=={2:24,4:12}
for a,b in groups:assert sum((x-y)**2 for x,y in zip(a,b))==2
rows=list(groups.values())+[[0,y] for y in Y.values()]
B=s.zeros(44,33)
pair={}
for h,row in enumerate(rows):
    for j in row:B[h,j]=1
    for j,k in combinations(row,2):
        assert (j,k) not in pair
        pair[j,k]=pair[k,j]=h
assert len(pair)==208 and sum(B)==112
# Recover exact contact orbits under signed coordinate permutations.
orbits=[set() for row in rows]
sets=[frozenset(row) for row in rows]
for p in permutations(range(3)):
    for a in signs:
        def act(v):return tuple(a[i]*v[p[i]] for i in range(3))
        ix=[cells.index(frozenset(map(act,tile))) for tile in cells]
        for h,row in enumerate(rows):
            orbits[h].add(sets.index(frozenset(ix[j] for j in row)))
assert all(len(orbit)==(8 if 0 in row else 12 if len(row)==4 else 24)
           for orbit,row in zip(orbits,rows))
print('PASS  48 symmetries, channel orbits of sizes 24, 12 and 8. 104 pair bonds, 112 incidences.')
# Port geometry and normalized weights as in Proofs 40, 41, 45, 46.
G0=s.Matrix([[2,1],[1,4]])/18
F=s.diag(0,4,4,4)/9
for i,j in permutations(range(1,4),2):
    F+=s.eye(4)[[0,i],:].T*G0*s.eye(4)[[0,j],:]
a=s.Matrix([[3,1,1,1]])/6
K=F+s.ones(4,1)*a*(s.eye(4)-F)
assert K==s.Matrix([[21,2,2,2],[6,11,5,5],[6,5,11,5],[6,5,5,11]])/27
assert F==s.Matrix([[6,1,1,1],[1,4,2,2],[1,2,4,2],[1,2,2,4]])/9
for M in (K,F):assert M*s.ones(4,1)==s.ones(4,1)
assert a*K==a
print('PASS  Sector assembly, same-tile return, constant preservation and angular conservation.')
# Equal inputs, common amplitude calibration versus unit norm.
g2,g4=s.symbols('g2 g4',positive=True)
assert s.solve(2*g2-4*g4,g4)==[g2/2]
eq((g2/2)**2/g2**2,R(1,4))
eq((2*g2**2/4)/g2**2,R(1,2))
r,z=s.symbols('r z',positive=True) # beta/alpha and gamma/alpha
res=(1-2*r)**2
assert s.solve(res-r,r)==[R(1,4),1]
assert res.subs(r,R(1,4))==R(1,4) and res.subs(r,R(1,3))==R(1,9)
print('PASS  Normalization tests. Common amplitude gives r=1/4. Unit norm gives r=1/2.')
weights=[z if 0 in row else r if len(row)==4 else 1 for row in rows]
G=B.T*s.diag(*weights)*B
# Verify the exact restriction for all Walsh blocks, including origin.
for D in product((0,1),repeat=3):
    k=sum(D)
    T=s.zeros(33,4+int(k==0))
    for a in signs:
        chi=prod(a[i]**D[i] for i in range(3))
        T[Y[a],3]=chi
        for i in range(3):T[X[a,i],i]=chi
    if k==0:T[0,4]=1
    M=s.zeros(T.cols)
    for i in range(3):
        for j in range(3):M[i,j]=1
        M[i,i]+=1+2*r*(1-D[i])
        M[3,i]=M[i,3]=2*r*(1-D[i])
    M[3,3]=z+2*r*(3-k)
    if k==0:M[3,4],M[4,3],M[4,4]=z,8*z,8*z
    zero(G*T-T*M)
    if k in (1,2):
        for lam,required in ((1,1),(1+2*r,res)):
            N=M-lam*s.eye(4)
            ans=s.linsolve((N[:,:3].row_join(N[:,3].diff(z)),-N[:,3].subs(z,0)))
            eq(next(iter(ans))[-1],required)
print('PASS  Full symbolic Walsh restriction and the two possible origin strengths.')
# Check the entire first-branch eigenspace, not a selected vector.
quartets=B[[k for k,row in enumerate(rows) if len(row)==4],:]
def branch_test(value):
    G1=G.subs({r:value,z:1})
    N=s.Matrix.hstack(*(G1-s.eye(33)).nullspace())
    assert N.cols>0
    assert (quartets*N).rank()==0
    print(f'PASS  r={value}, z=1: all 12 four-tile sums vanish on the full {N.cols}-dimensional eigenvalue-1 space.')
for value in (R(1,4),R(1,3)):branch_test(value)
# At the exceptional constant-block ratio the contact sums coincide but need not vanish.
N=s.Matrix.hstack(*(G.subs({r:R(12,55),z:1})-s.eye(33)).nullspace())
out=quartets*N
assert out.rank()==1 and all(out[i,:]==out[0,:] for i in range(12))
print('PASS  Exceptional r=12/55 has identical contact sums. Changes of amplitude do not restore a ring.')
# Full symbolic solution, second branch. A point of the family may give
# zero spoke strength at r=1/2, explicitly excluded in the theorem.
w=2-r
U=w-2*I
V=-2+I*w
f=1-2*r
lam=1+2*r
v=s.zeros(33,1)
for a in signs:
    i,j,k=a
    v[Y[a]]=i+I*j
    tips=[-i+V*j,U*i-I*j,(f-U)*i+(f*I-V)*j]
    for m in range(3):v[X[a,m]]=tips[m]
    expected=(9-w**2,(w+3)*(3-w-2*r)) if i*j==1 else (w**2-1,(w-1)*(w+1+2*r))
    for m in range(3):eq(det(tips[m],tips[(m+1)%3]),expected[int(m!=0)])
zero(G.subs(z,res)*v-lam*v)
amp=B*v
for a in signs:
    i,j,k=a
    p,q=Y[a],Y[rotate(a)]
    mid=pair[p,q]
    eq(v[q],I*v[p])
    eq(det(v[p],amp[mid]),2*(w+3 if i*j==1 else w-1))
    eq(det(amp[mid],v[q]),2*(w-1 if i*j==1 else w+3))
print('PASS  Symbolic second-branch eigenstate and sign identities for the entire open family.')
def carrier(t):
    W=s.diag(*(s.sqrt(s.sympify(x).subs({r:t,z:res.subs(r,t)})) for x in weights))
    C=W*B
    H=s.zeros(77)
    H[33:,:33]=-C
    H[:33,33:]=-C.T
    def flux(i,j):return -2*H[i,j]*det(psi[i],psi[j])
    v0=v.subs(r,t)
    L=s.sqrt(lam.subs(r,t))
    psi=(L*v0).col_join(C*v0)
    zero(H*psi+L*psi)
    for i in range(77):eq(sum(flux(i,j) for j in range(77) if H[i,j]))
    links=[]
    for a in signs:
        for i,j in [(Y[a],Y[rotate(a)])]+[(X[a,m],X[a,(m+1)%3]) for m in range(3)]:
            mid=33+pair[i,j]
            links.extend([flux(i,mid),flux(mid,j)])
    assert len(links)==64 and all(x>0 for x in links)
    print(f'PASS  r={t}, z={res.subs(r,t)}: 77 eigen-equations, 77 site balances, 64 positive directed steps.')
for t in (R(1,4),R(1,3),R(3,4)):carrier(t)
print('ALL CHECKS PASSED')
