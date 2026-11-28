"""Exact paired-face reduction of the inherited Stage IX H36 model.
No new hopping weights. All frequencies are dimensionless. Assertions validate
algebra, not a proposed physical interpretation. Run from any directory.
"""
from pathlib import Path
import json
import numpy as np
import sympy as sp
from native_h36 import native

HERE = Path(__file__).resolve().parent
H, O, S, signs, F, C, base, W = native()
h = sp.Matrix(H)
lam = sp.symbols('lambda')
I = sp.eye(36)


def face_order(chamber):
    """Address (i,j): diagonal central, off-diagonal lateral, inherited ports."""
    indices = []
    for i in range(4):
        f = F[4*chamber+i]
        lateral = iter(range(3))
        for j in range(4):
            column = 3 if i == j else next(lateral)
            indices.append(int(np.argmax(f[:, column])))
    return indices


ia, ib = face_order(0), face_order(1)
U, V = I[:, ia], I[:, ib]
E, D = U+V, U-V
B = I[:, O]
P = E.row_join(B[:, :1])
M = D.row_join(B[:, 1:])
assert len(set(ia+ib+O)) == 36
assert P.T*M == sp.zeros(17, 19)
assert P.T*h*M == sp.zeros(17, 19)
print('PASS paired addresses and exact parity block separation (17 + 19)')

# Within-face and cross-face tile blocks in the actual graph.
A = U.T*h*U
N = U.T*h*V
assert A == V.T*h*V == sp.kronecker_product(sp.eye(4), sp.eye(4)-sp.ones(4))
assert N == N.T
for i in range(4):
    for k in range(4):
        e = sp.eye(4)[:, i]+sp.eye(4)[:, k]
        expected = sp.zeros(4) if i == k else -e*e.T
        assert N[4*i:4*i+4, 4*k:4*k+4] == expected
print('PASS within-face clique and cross-chamber rank-one pair blocks')

T = sp.Matrix(np.column_stack((np.ones(4, dtype=int), S)))
assert T.T*T == 4*sp.eye(4)
for i in range(4):
    for j in range(4):
        assert B.T*h*E[:,4*i+j] == (sp.Matrix([-2,0,0,0]) if i==j else sp.zeros(4,1))
        assert B.T*h*D[:,4*i+j] == (sp.Matrix([0,*(-2*S[i])]) if i==j else sp.zeros(4,1))
print('PASS exact common and directional Origin equations')

p0 = lam**3+6*lam**2-11*lam-24
p1 = lam**4+2*lam**3-19*lam**2-4*lam+32


def block_char(basis):
    block = (basis.T*basis).inv()*basis.T*h*basis
    return sp.factor(block.charpoly(lam).as_expr())

cp, cm = block_char(P), block_char(M)
assert sp.expand(cp-lam**2*(lam-2)**3*(lam**3-7*lam+2)**3*p0)==0
assert sp.expand(cm-lam**3*(lam-3)*(lam-2)**2*(lam+1)*p1**3)==0
print('PASS exact characteristic polynomials')

# Origin resolvent R=(lambda I-H)^-1, four columns. Construct explicit
# rational expressions independently of the numerical eigensolver.
R = sp.zeros(36,4)
R[O[0],0]=(lam**2+6*lam-3)/p0
for c in range(3):
    R[O[c+1],c+1]=(lam**3+2*lam**2-11*lam+4)/p1
for i in range(4):
    for j in range(4):
        k=4*i+j
        r0=-(lam+3)/p0 if i==j else 2/p0
        R[ia[k],0]=R[ib[k],0]=r0
        for c in range(3):
            v=-(lam**2+lam-4)*int(S[i,c]) if i==j else (lam-3)*int(S[i,c])-(lam+1)*int(S[j,c])
            R[ia[k],c+1]=v/p1
            R[ib[k],c+1]=-v/p1
assert all(sp.cancel(e)==0 for e in (lam*I-h)*R-B)
print('PASS all 144 Origin resolvent entries against original 36-coordinate equations')

# Reachability/observability for a symmetric finite graph.
K0=sp.Matrix.hstack(*[h**k*B[:,0] for k in range(4)])
K1=sp.Matrix.hstack(*[h**k*B[:,1:] for k in range(5)])
K=K0.row_join(K1)
assert K0.rank()==3 and K1.rank()==12 and K.rank()==15
Knext=K.row_join(h*K)
assert Knext.rank()==15
assert K0.T*K1==sp.zeros(K0.cols,K1.cols)
print('PASS exact Origin-visible dimensions 3 + 12; invariant invisible complement 21')

# No distinguished face under simultaneous tetrahedral relabelling.
# A designated face gives a different symmetry restriction, not a new mode.
from itertools import permutations
for perm in permutations(range(4)):
    perm=list(perm)
    g=sp.zeros(16)
    for i in range(4):
        for j in range(4):
            g[4*perm[i]+perm[j],4*i+j]=1
    assert g.T*A*g==A and g.T*N*g==N
print('PASS all 24 simultaneous paired-label permutations preserve tile blocks')

# Explore roots and their residues without forcing agreement with any target.
roots={}
for label,p,numerator in [('scalar',p0,lam**2+6*lam-3),('polar',p1,lam**3+2*lam**2-11*lam+4)]:
    vals=sorted(float(sp.re(r)) for r in sp.nroots(p))
    weights=[float((numerator/sp.diff(p,lam)).subs(lam,r)) for r in vals]
    assert min(weights)>0 and abs(sum(weights)-1)<1e-12
    roots[label]=[dict(frequency=r,origin_weight=w) for r,w in zip(vals,weights)]
    print(label,roots[label])

# Static response of the bright resolvent only; full H is singular.
result={'even_charpoly':str(cp),'odd_charpoly':str(cm),'origin_visible':15,'origin_invisible':21,
        'even_visible':3,'odd_visible':12,'even_invisible':14,'odd_invisible':7,
        'scalar_transfer_denominator':str(p0),'polar_transfer_denominator':str(p1),
        'origin_spectral_weights':roots,
        'zero_frequency_scalar_self':str(sp.cancel(R[O[0],0]).subs(lam,0)),
        'zero_frequency_polar_self':str(sp.cancel(R[O[1],1]).subs(lam,0))}
(HERE/'results.json').write_text(json.dumps(result,indent=2)+'\n')
print('All paired-face algebra checks passed.')

# Independently construct orthonormal chains by exact Lanczos iteration.
# The sign of each off-diagonal is fixed by the positive-norm convention.
chains=[]
for o in O:
    q=B[:,O.index(o)]; previous=sp.zeros(36,1); beta=0
    vectors=[]; diagonal=[]; off=[]
    for _ in range(6):
        vectors.append(q)
        v=h*q-beta*previous
        a=sp.simplify((q.T*v)[0]); diagonal.append(a)
        v=sp.simplify(v-a*q)
        b=sp.sqrt(sp.simplify((v.T*v)[0]))
        if b==0: break
        off.append(b); previous,q=q,v/b; beta=b
    basis=sp.Matrix.hstack(*vectors)
    mat=sp.diag(*diagonal)
    for j,b in enumerate(off): mat[j,j+1]=mat[j+1,j]=b
    assert sp.simplify(basis.T*basis)==sp.eye(len(diagonal))
    assert sp.simplify(h*basis-basis*mat)==sp.zeros(36,len(diagonal))
    chains.append((basis,mat))
assert chains[0][1]==sp.Matrix([[0,2*sp.sqrt(2),0],[2*sp.sqrt(2),-3,2*sp.sqrt(3)],[0,2*sp.sqrt(3),-3]])
assert all(m==sp.Matrix([[0,2*sp.sqrt(2),0,0],[2*sp.sqrt(2),-1,2*sp.sqrt(2),0],[0,2*sp.sqrt(2),-2,sp.sqrt(2)],[0,0,sp.sqrt(2),1]]) for _,m in chains[1:])
L=sp.Matrix.hstack(*[basis for basis,_ in chains]); assert sp.simplify(L.T*L)==sp.eye(15)
print('PASS exact mutually orthogonal Lanczos chains, full-H intertwining')

# Distinguish Origin-only and filtered external observability.
filter_rows=sp.Matrix(C)
filter_history=sp.Matrix.vstack(*[filter_rows*h**k for k in range(7)])
assert filter_history.rank()==26
assert filter_history.col_join(K.T).rank()==26
print('PASS filtered-port history sees 11 additional dimensions beyond Origin history')
result['filtered_history_rank']=26
result['origin_and_filtered_invisible']=10
result['exact_chains']=[str(m) for _,m in chains]
(HERE/'results.json').write_text(json.dumps(result,indent=2)+'\n')
