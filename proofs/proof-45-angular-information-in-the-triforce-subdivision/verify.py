"""Proof 45. Exact algebra and independent spherical integration.
Run with Python 3, NumPy and SymPy. No repository imports or file writes.
"""
from itertools import permutations
from itertools import product
from math import pi
import numpy as np
from numpy.polynomial.legendre import leggauss
import sympy as sp

exact_groups, numerical_groups = set(), set()


def check(groups, name, condition):
    if not condition:
        raise AssertionError(name)
    if name not in groups:
        print("PASS", name)
    groups.add(name)



S = [v for v in product((1,-1), repeat=3) if np.prod(v)==1]
# Eight octant moments. Integral means of |x|, |yz|, |xyz| respectively.
sp_half=sp.Rational(1,2)
magnitudes = [1, *([sp_half]*3), *([2/(3*sp.pi)]*3),1/(4*sp.pi)]
H = sp.Matrix([[1,x,y,z,x*y,y*z,z*x,x*y*z] for x,y,z in product((1,-1), repeat=3)])
check(exact_groups, "Walsh orthogonality", H.T*H == 8*sp.eye(8))
check(exact_groups, "octant moment rank", (H*sp.diag(*magnitudes)).rank() == 8)
print('exact Walsh orthogonality and octant rank 8')
# Restriction to the sphere. The cubic columns include mixtures of degrees 1 and 3.
def basis(x,y,z,half=sp_half):
    return [1+0*x,x,y,z,x*y,y*z,z*x,x*x-y*y,y*y-z*z,x*y*z,
            x*(x*x-half),y*(y*y-half),z*(z*z-half),
            x*(y*y-z*z), y*(z*z-x*x), z*(x*x-y*y)]

def ranks(M):
    return tuple(M[:,:n].rank() for n in (1,4,9,16))

corners = [sp.Matrix(t)/sp.sqrt(3) for t in product((1,-1), repeat=3)]
axes = [s*sp.eye(3)[:,k] for k in range(3) for s in (1,-1)]
for nodes,expected in [(corners,(1,4,7,8)),(corners+axes,(1,4,9,13))]:
    A=sp.Matrix([basis(*p) for p in nodes])
    check(exact_groups, f"{len(nodes)} point ranks", ranks(A)==expected)
    print('exact point ranks through degrees 0,1,2,3:',len(nodes),expected)

W=sp.Matrix([[6,1,1,1],[1,4,2,2],[1,2,4,2],[1,2,2,4]])/9
a=sp.Matrix([[3,1,1,1]])/6
check(exact_groups, "planar operator rank and stationary mean", W.rank()==4 and sp.ones(1,4)*W==sp.ones(1,4))
check(exact_groups, "angular weight mismatch", a*W==sp.Matrix([[21,11,11,11]])/54 and a*W!=a)
check(exact_groups, "lateral contrast gain", (W-sp.eye(4)*sp.Rational(2,9))*sp.Matrix([[0,0],[1,1],[-1,0],[0,-1]])==sp.zeros(4,2))
print('exact angular weights before and after planar transfer:',a,a*W)

# On the nullspace of the eight octant means, scale each column by its
# nonzero response in one lateral sector (proved in Section 3).
# Rows grouped by positive-product octant and smallest absolute coordinate.
R=[]
for s in S:
    for k in range(3):
        col=[int(k==i) for i in range(3)]
        R.append([col[0]-col[1],col[1]-col[2]]+
                 [s[i]*(3*col[i]-1) for i in range(3)]+
                 [s[i]*(col[(i+1)%3]-col[(i+2)%3]) for i in range(3)])
check(exact_groups, "residual rank", sp.Matrix(R).rank()==8)
print('exact rank on eight remaining modes after column rescaling: 8')

# T_d acts by signed coordinate permutations preserving sign product.
# Compute characters of the tile permutation representation and its summands.
irreps = []
for p in permutations(range(3)):
    for signs in S:
        O=sp.diag(*map(int,signs))*sp.eye(3)[list(p),:]
        check(exact_groups, "24 orthogonal actions", O.T*O == sp.eye(3))
        fix=sum(int(O*sp.Matrix(t)==sp.Matrix(t)) for t in S)
        # A tile is an ordered (face opposite i, vertex j), using i=j at centre.
        chars = [1, O.det(), sum(int(p[i]==i) for i in range(3))-1, O.det()*O.trace(), O.trace()]
        check(exact_groups, "tile permutation character", sp.Matrix(chars).dot(sp.Matrix([2,0,1,1,3])) == fix**2)
        irreps.append(chars)
C = sp.Matrix(irreps)
check(exact_groups, "irreducible character inner products", C.T*C == 24*sp.eye(5))
print('exact tetrahedral character checks over all 24 symmetries')
# Independent quadrature. Integrate on each actual planar triangle with
# dOmega = |p dot (e1 cross e2)| du dv / |p|^3, using a square-to-triangle map.

def averages(n):
    t,w=leggauss(n)
    u,v=(t[:,None]+1)/2,(t[None,:]+1)/2
    def sample(p,b,c):
        e,h=b-p,c-p
        r=p+u[...,None]*e+((1-u)*v)[...,None]*h
        l=np.linalg.norm(r,axis=-1)
        wt=np.outer(w,w)*(1-u)*abs(p@np.cross(e,h))/(4*l**3)
        x,y,z=np.moveaxis(r/l[...,None],-1,0)
        # Gm=b=1, R=3. Each column is the positive magnitude of the pair potential.
        def rod(q):
            return 1/np.sqrt(10-6*q)+1/np.sqrt(10+6*q)
        f=np.array(basis(x,y,z,0.5)+[rod(x),rod(y)])
        return np.sum(f*wt,axis=(1,2))/wt.sum(),wt.sum()
    V=np.array(S,dtype=float)
    rows=[]; weights=[]; labels=[]
    for i in range(4):
        js=[j for j in range(4) if i!=j]
        mids=[(V[j]+V[k])/2 for j in js for k in js if j<k]
        for j in [i]+js:
            verts=mids if j==i else [V[j]]+[(V[j]+V[k])/2 for k in js if k!=j]
            r,a0=sample(*verts)
            labels.append((i,j)); rows.append(r); weights.append(a0)
    check(numerical_groups, f"tile areas at order {n}", np.allclose(weights,[pi/2,pi/6,pi/6,pi/6]*4,atol=2e-12,rtol=0))
    return np.array(rows),labels

def nranks(A):
    return tuple(int(np.linalg.matrix_rank(A[:,:n],tol=1e-10)) for n in (1,4,9,16))
Y,labels=averages(48)
Y2,_=averages(72)
check(numerical_groups, "quadrature refinement", np.max(abs(Y-Y2))<2e-12)
A=Y[:,:16]
# Appendix. Construct all 256 entries analytically. delta = asin(sqrt(2/3)).
delta = sp.asin(sp.sqrt(sp.Rational(2, 3)))
area = sp.pi/6
d = -(1-1/sp.sqrt(3))/(2*area)
p = (sp.Rational(1,3)-delta/sp.sqrt(2))/(16*area)
r = -(1+delta/sp.sqrt(2))/(16*area)
linear = (sp.pi/4-delta/sp.sqrt(2))/area
cross = 1/(3*sp.sqrt(3)*area)

def calibrated_row(face, vertex):
    if face == vertex:
        x, y, z = (-v for v in S[face])
        return [m*b for m,b in zip(magnitudes,[1,x,y,z,x*y,y*z,z*x,x*y*z])] + [0]*8
    s = S[vertex]
    k, = [i for i in range(3) if s[i] == S[face][i]]
    row = [1] + [s[i]*(linear if i == k else (3*sp_half-linear)/2) for i in range(3)]
    # xy, yz, zx are complementary to z, x, y. Sign product is positive.
    row += [s[i]*(cross if i == k else (2/sp.pi-cross)/2) for i in (2,0,1)]
    row += [1/(4*sp.pi)]
    row += [m*b for m,b in zip([d,d,p,p,p,r,r,r],R[3*vertex+k])]
    return row

exact = sp.Matrix([calibrated_row(*label) for label in labels])
# Place xyz before the two diagonal quadratics for the two-stage inverse.
walsh_order = [0,1,2,3,4,5,6,9,7,8,10,11,12,13,14,15]
check(numerical_groups, "256 analytical entries vs both quadratures",
      all(np.max(abs(np.array(exact, dtype=float)-B[:,walsh_order])) < 2e-12 for B in (Y,Y2)))
# Apply the two-stage inverse simultaneously to all sixteen basis inputs.
octants = []
patterns = []
for j, s in enumerate(S):
    positive = sum((exact[labels.index((i,j)),:] for i in range(4) if i != j),sp.zeros(1,16))/3
    for sign, reading in [(1, positive), (-1, exact[labels.index((j,j)),:])]:
        x, y, z = [sign*v for v in s]
        patterns.append([1,x,y,z,x*y,y*z,z*x,x*y*z])
        octants.append(reading)
first = sp.diag(*[sp.S.One/m for m in magnitudes])*sp.Matrix(patterns).T*sp.Matrix.vstack(*octants)/8
first = first.applyfunc(sp.simplify)
check(exact_groups, "eight recovered Walsh columns", first == sp.eye(16)[:8,:])
residual = exact - exact[:,:8]*first
blocks = []
for k in range(3):
    rows = [labels.index((next(i for i in range(4) if i != j and S[i][k] == S[j][k]), j))
            for j in range(4)]
    blocks.append(sp.Matrix([[1,*s] for s in S]).T * residual[rows,:]/4)
# q = a_x (x^2-y^2) - a_z (y^2-z^2).
second = [blocks[0][0,:]/d, -blocks[2][0,:]/d]
second += [blocks[i][i+1,:]/(2*p) for i in range(3)]
second += [(blocks[(i+1)%3][i+1,:]-blocks[(i+2)%3][i+1,:])/(2*r) for i in range(3)]
recovered = sp.Matrix.vstack(first,*second).applyfunc(sp.simplify)
check(exact_groups, "full analytical left inverse", recovered == sp.eye(16))

# Recombine octants from actual face/vertex labels.
for i,t in enumerate(S):
    for sg in (1,-1):
        octant = (A[labels.index((i,i))] if sg<0 else
                  np.mean([A[k] for k,(f,j) in enumerate(labels) if j==i and f!=j], axis=0))
        x,y,z = [sg*q for q in t]
        targets = [float(m)*b for m,b in zip(magnitudes,[1,x,y,z,x*y,y*z,z*x,x*y*z])]
        check(numerical_groups, "octant moments", np.allclose(octant[[0,1,2,3,4,5,6,9]],targets,atol=2e-12,rtol=0))
        check(numerical_groups, "eight functions invisible to octants", max(abs(octant[[7,8,10,11,12,13,14,15]]))<2e-12)
print('tile areas and octant moments, quadrature orders 48 and 72')

# A face is represented by its central mean and one average of the three laterals.
D=np.kron(np.eye(4),np.array([[1,0,0,0],[0,1/3,1/3,1/3]]))
T=np.kron(np.eye(4),np.array(W,dtype=float))
rot=[S.index((y,z,x)) for x,y,z in S]
P=np.eye(16)[[labels.index((rot[i],rot[j])) for i,j in labels]]
Q=(np.eye(16)+P+P@P)/3
for label,op,expected in [
    ('16 patches',np.eye(16),(1,4,9,16)),
    ('central and lateral mean per face',D,(1,4,7,8)),
    ('four planar W blocks',T,(1,4,9,16)),
    ('one global threefold average',Q,(1,2,3,6))]:
    actual=nranks(op@A)
    check(numerical_groups, label+" ranks", actual==expected)
    print('numerical ranks through degrees 0,1,2,3:',label,actual)
check(numerical_groups, "quadrupole gain", np.allclose(T@A[:,7:9],2*A[:,7:9]/9))
check(numerical_groups, "pooled quadrupoles", np.allclose(D@A[:,7:9],0))
check(numerical_groups, "turn-averaged quadrupoles", np.allclose(Q@A[:,7:9],0))
delta=Y[:,16]-Y[:,17]
check(numerical_groups, "uncompressed potential difference", abs(max(abs(delta))-0.04275646)<5e-9)
check(numerical_groups, "pooled rod reading", max(abs(D@delta))<1e-12)
check(numerical_groups, "turn-averaged rod reading", max(abs(Q@delta))<1e-12)
check(numerical_groups, "pointwise gain on rod differences", max(abs(T@delta-2*delta/9))<1e-12)
check(numerical_groups, "transmitted potential difference", abs(max(abs(T@delta))-0.00950144)<5e-9)
print("rod, peak absolute tile-mean change at R=3b in Gm/b:",max(abs(delta)))
print("rod, peak change after planar transfer:",max(abs(T@delta)))
print(f"PASS {len(exact_groups)} exact and {len(numerical_groups)} numerical check groups")
