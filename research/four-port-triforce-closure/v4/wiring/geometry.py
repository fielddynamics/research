"""Extract the two balanced differences before applying the torsion seed."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from model import s, M, C, Id, Ds, I, J, F, kron, restrict, v
from itertools import permutations

K = restrict(kron(I, I-F, J))
orbits = [[j, j+7, j+14] for j in range(7)]
triple, = [o for o in orbits if all(sum(D[j,j] for j in o)==1 for D in Ds)]
P = Id[triple,:]
m, k = (P*A*P.T for A in (M,K))
print("Stations", triple, "compressed M and K", m, k)
assert m == s.diag(45,11,11)/81
assert k == s.diag(0,0,2)/3
one = s.ones(3,1)

def balanced(A):
    # Unit coefficient at the last or first non-reference port, up to sign.
    row, = one.row_join(A*one).T.nullspace()
    return row.T

a, b = balanced(m), -balanced(k)
L = a.col_join(b)
print("Balanced rows", L)
assert L == s.Matrix([[0,-1,1],[1,-1,0]])
assert a*m == s.Rational(11,81)*a and b*k == s.zeros(1,3)
assert one.row_join(m*one).row_join(k*one).det()!=0
assert K*P.T*b.T == s.zeros(21,1)
for A in (M,K):
    leak = (Id-P.T*P)*A*P.T
    print("External coupling", [(j,list(leak.row(j))) for j in range(21) if not leak.row(j).is_zero_matrix])
    assert leak.rank()>0

# A chamber swap preserves common amplitude and reverses difference.
R = s.eye(3)[:,[1,2,0]]
assert L*L.T == s.Matrix([[2,1],[1,2]])
assert s.Matrix.vstack((R-s.eye(3)).T,one.T).rank()==3
for perm in permutations(range(3)):
    X = s.eye(3)[:,list(perm)]
    assert L*X != s.diag(1,-1)*L
    assert s.diag(1,X)*F == F*s.diag(1,X)
assert (L*L.T).eigenvals()=={3:1,1:1}
# Compare wiring options without changing the transport.
def scores(A):
    def read(y):
        u,w = y
        return 17+4*(u*u-w*w)/(u*u+w*w)
    return [read(A*R**j*P*v) for j in range(4)]

assert scores(L)==[13,17,21,13]
assert scores(L[::-1,:])==[21,17,13,21]
g=s.symbols('g',positive=True)
assert s.simplify(scores(s.diag(g,1)*L)[1]-(17+4*(g*g-1)/(g*g+1)))==0
print("M common, K difference",scores(L),"reverse",scores(L[::-1,:]))
print("Unequal amplitude ratio",scores(s.diag(g,1)*L))
# Necessity among real linear maps rejecting common offsets.
x,y,z,w=s.symbols('x y z w',real=True)
A=s.Matrix([[x,y,-x-y],[z,w,-z-w]])
assert (A*P*v)[0]==-x and (A*R**2*P*v)[1]==z+w
u,t=A.subs({x:0,w:-z})*R*P*v
assert s.expand(u**2-t**2)==y**2-z**2
# Equal changes on all ports and each perturbed port separately.
for j in range(3):
    print("Unit port",triple[j],list(L[:,j]))
print("All geometry assertions passed")
