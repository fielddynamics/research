"""Read-only check for Field Lab v25. Place next to MODEL.md or pass the source folder as argument."""
from pathlib import Path
import sys
from itertools import product, permutations
import numpy as np

base = Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()
if not (base/'reference/gfd64/model.py').exists() and (base/'gfd-engine').exists():
    base = base/'gfd-engine'
sys.path.insert(0,str(base))
from reference.gfd64.model import full, chi, contacts, T, c, u

# Use twice the coordinates, keeping every matrix identity integral.
H=full()
K=np.rint(2*H).astype(np.int64)
assert np.array_equal(K,2*H)
W=K[:128,128:]
frames=[2*np.eye(4,dtype=int)]
for block in (W[:64],W[64:]):
    F=np.unique(block[block.any(axis=1)],axis=0)
    assert F.shape==(4,4)
    assert len(block[block.any(axis=1)])==16
    frames.append(F)
for j,F in enumerate(frames):
    assert np.array_equal(F@F.T,4*np.eye(4))
    for G in frames[:j]:
        assert np.all(abs(F@G.T)==2)
X=np.vstack(frames)
V=set(map(tuple,np.vstack([X,-X])))
assert len(V)==24
assert V==set(product([-1,1],repeat=4))|set(map(tuple,np.vstack([X[:4],-X[:4]])))
print("Three orthonormal bases, cross-overlap magnitude 1/2. Antipodal completion has 24 vertices.")

# An independent check of the regular 24-cell graph and quaternion group.
def mul(x,y):
    a,b,c1,d=x
    e,f,g,h=y
    q=np.array([a*e-b*f-c1*g-d*h,a*f+b*e+c1*h-d*g,a*g-b*h+c1*e+d*f,a*h+b*g-c1*f+d*e])
    assert not np.any(q%2)
    return tuple(q//2)
assert all(mul(v,w) in V for v,w in product(V,repeat=2))
edges=[(v,w) for v,w in product(V,repeat=2) if np.dot(v,w)==2]
assert len(edges)==192
assert all(sum(a==v for a,b in edges)==8 for v in V)
print("96 undirected nearest-neighbor edges. All 576 quaternion products close.")
R=set()
for v in V:
    conj=(v[0],-v[1],-v[2],-v[3])
    r=np.array([mul(mul(v,b),conj)[1:] for b in X[1:4]])//2
    perm=tuple(np.argmax((T@r)@T.T,axis=1))
    assert np.array_equal(T@r,T[list(perm)])
    assert sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))%2==0
    R.add(perm)
assert len(R)==12 and {p[:2] for p in R}==set(permutations(range(4),2))
assert {tuple([c[i],u[i]]) for i,j in contacts}=={p[:2] for p in R}
assert np.all(chi[contacts].sum(axis=1)==0)
assert not W[:64][chi!=0].any() and not W[64:][chi!=0].any()
print("12 tetrahedral rotations act freely and transitively on 12 ordered contacts.")
print("The 24 signed-shell tiles per chamber have zero direct Origin coupling.")

M=np.eye(132,dtype=np.int64)[:,128:]
for k,diag in enumerate(([0]*4,[8]*4,[-24,-8,-8,-8],[352,224,224,224]),1):
    M=K@M
    assert np.array_equal(M[128:],2**k*np.diag(diag))
    print(f'Origin block of H^{k} = diag{tuple(diag)}')
# Compare Fibonacci periods using (F_n,F_{n+1}) as the state.
for m in (2,5,9,10,16,64):
    x,y,total=0,1,0
    for n in range(1,m*m+1):
        total+=x
        x,y=y,(x+y)%m
        if (x,y)==(0,1):break
    assert (x,y)==(0,1)
    print(f'Fibonacci mod {m}: period {n}, sum of least nonnegative residues {total}')
