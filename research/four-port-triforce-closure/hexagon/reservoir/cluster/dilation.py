"""Exact overlap lift and finite-memory test. Run python dilation.py."""
from itertools import permutations, product
from fractions import Fraction
import csv
import numpy as np
import sympy as s
import model as m

# Joint area counts in eighteenth-tile units. Pairing outer tips is an input.
cells=[]
for i,j in permutations((1,2,3),2):
    cells += [(0,0)]*2+[(0,j),(i,0)]+[(i,j)]*4
assert len(cells)==48
for i in (1,2,3):
    cells += [(i,i)]*8
A,B=[s.Matrix([list(s.eye(4).row(p[k])) for p in cells])/s.sqrt(18)
     for k in (0,1)]
F=m.F
assert A.T*A==B.T*B==s.eye(4) and B.T*A==F
R=B-A*F
assert A.T*R==s.zeros(4) and R.T*R==m.I-F**2 and R.rank()==3
assert A.row_join(B).rank()==7

# P_a project on uniform, central contrast and lateral circulation.
d=s.Matrix([3,-1,-1,-1])
p=[m.J,d*d.T/12,m.I-m.J-d*d.T/12]
v=[s.Integer(1),s.Rational(5,9),s.Rational(2,9)]
assert sum((x*q for x,q in zip(v,p)),s.zeros(4))==F
assert all(q*r==(q if i==j else s.zeros(4))
           for i,q in enumerate(p) for j,r in enumerate(p))
root=sum((s.sqrt(1-x*x)*q for x,q in zip(v,p)),s.zeros(4))
assert (root*root+F**2-m.I).applyfunc(s.simplify)==s.zeros(4)
# Tensor isometries need no explicit 72^3-row arrays.
M,Y,T,I=m.M,m.C*m.S,m.T,m.Id
assert Y.T*Y==I and T==Y*M and M.T==M
assert (I-M*M).rank()==(I-T*T.T).rank()==21
assert Y*(I-M*M)*Y.T==I-T*T.T
spectrum=[v[0],v[1],v[2],v[2]]
assert sum(1 for a,b,c in product(spectrum,repeat=3) if (a*b*c)**2!=1)==63
assert m.restrict(m.kron(F,F,F))==M
from collections import Counter
eigs=Counter({s.Rational(5,9):3,s.Rational(25,81):3,s.Rational(125,729):1,s.Rational(4,81):6,s.Rational(20,729):6,s.Rational(8,729):2})
z=s.Symbol("z")
assert M.charpoly(z).as_expr()==s.expand(s.prod((z-x)**c for x,c in eigs.items()))
assert sum(eigs.values())==21 and max(eigs)==s.Rational(5,9)
print('72 pieces, joint rank 7. Complement ranks 3, 63, 21.')
print('local gain, multiplicity, complementary power')
for x,c in sorted(eigs.items(),reverse=True):
    print(x,c,1-x*x)

# Joint dipole marginal for independent microscopic signs after coarse graining.
P=m.Id[:,[0,7,14]]
P=P*(s.eye(3)-s.ones(3)/3)*P.T
G=m.U*P*m.U.T/192
assert G*G==G and G.trace()==2
correction=sum(x*x for x in G.diagonal())/(2*18**3)
assert correction==s.Rational(1,18**4)
print('sign microfield energy variance',1-correction)
for n in [21,42]:
    print('fixed shell n, zero-load susceptibility',n,Fraction(n-2,n+2))

def arr(mat):
    return np.array(mat,float)

def defect(mat):
    vals,V=np.linalg.eigh(mat)
    return (V*np.sqrt(1-vals**2))@V.T

N=arr(M)
L=arr(Y)
t=arr(T)
D=defect(N)
E=L@D@L.T
# True canonical dilation and an alternative obtained by transporting output only.
O=np.block([[t,E],[D,-t.T]])
K=np.block([[t,L@D],[D,-N]])
H=np.eye(21)[:,[0,7,14]]@np.array([[0,2],[1,-1],[-1,-1]])/np.sqrt([2,6])
assert np.allclose(H@H.T,arr(P))
rows=[]
for name,op in [('canonical',O),('output_transport',K)]:
    assert np.linalg.norm(op@op.T-np.eye(42))<1e-12
    assert np.linalg.norm(op[:21,21:]@op[:21,21:].T-(np.eye(21)-t@t.T))<1e-12
    err=(op@op)[:21,:21]-t@t
    assert np.linalg.svd(err,compute_uv=False).min()>=56/81-1e-12
    print(name,'two-step residual singular range',np.linalg.svd(err,compute_uv=False)[[-1,0]])
    for j in range(22):
        rec=np.linalg.matrix_power(op,j)[:21,:21]
        fresh=np.linalg.matrix_power(t,j)
        def corr(X):
            return np.linalg.norm(H.T@X@H,'fro')**2/2
        rows.append(dict(completion=name,lag=j,reuse_energy_corr=corr(rec),
                         fresh_energy_corr=corr(fresh),memory_norm=np.linalg.norm(rec-fresh,2)))
        if j in (1,2,3,21):
            print('lag, reuse, fresh',j,corr(rec),corr(fresh))
with open('memory.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys())
    w.writeheader()
    w.writerows(rows)
print('All checks passed.')

