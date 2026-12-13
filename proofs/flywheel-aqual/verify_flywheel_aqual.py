"""Proof checks with exact SymPy arithmetic. Use --lab for the original graph runs."""
import argparse
from collections import Counter
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path
import subprocess
import sys

import sympy as s

ROOT = Path(__file__).resolve().parents[2]
LAB = ROOT / "research" / "lattice"
I = s.eye
J = s.ones
kron = s.kronecker_product
S = s.Matrix([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
T = S / 2
P = I(4) - J(4)/4
N = s.Matrix([[0,-1,1], [1,0,-1], [-1,1,0]])
n = J(3,1) / s.sqrt(3)
# Chamber signs (S, -S). Deleting rows 0 and 4 leaves + axes then - axes.
ORDER = [0,3,5,6,7,4,2,1]
OUTER = [1,2,3,5,6,7]
COUNT = 0


def check(label, ok):
    global COUNT
    if not ok:
        raise AssertionError("FAIL " + label)
    print("PASS", label)
    COUNT += 1


def gasket():
    H = J(4,1).row_join(S)/2
    words = list(product(range(4), repeat=3))
    seed = s.Matrix([s.LeviCivita(*w) if all(w) else 0 for w in words])
    tensor = kron(H,H,H)*seed
    check("Three Hadamard sweeps give signed minors", all(
        8*t == S.extract(w,range(3)).det() for t,w in zip(tensor, words)))
    check("Orientation including zero entries", all(
        2*t == sum(s.LeviCivita(*w,m) for m in range(4)) for t,w in zip(tensor,words)))
    def index(a,b):
        return sum(4**i * (2*((a>>i)&1) + ((b>>i)&1)) for i in range(3))
    K8 = s.Matrix(8,8,lambda i,j: tensor[index(ORDER[i],ORDER[j])])
    masks = []
    for m in range(4):
        M = J(2)
        M[m//2,m%2] = 0
        masks.append(kron(M,M,M))
    check("Four 27-entry masks", all(sum(A)==27 for A in masks))
    check("Lucas identities for all 64 pairs", all(
        [A[a,b] for A in masks] == [int(((7-a)&(7-b))==0),comb(a,b)%2,
                                    comb(b,a)%2,comb(a+b,a)%2]
        for a,b in product(range(8),repeat=2)))
    mult = sum(masks,s.zeros(8))
    check("Mask multiplicities 4,36,24", Counter(mult)=={3:4,2:36,1:24})
    check("Exactly singly covered entries survive", all(
        (mult[a,b]==1)==(tensor[index(a,b)]!=0) for a,b in product(range(8),repeat=2)))
    K = K8.extract(OUTER,OUTER)
    blocks = [A.extract(ORDER,ORDER) for A in masks]
    axis = T*n
    projector = kron(I(2),P)
    transverse = kron(I(2),P-axis*axis.T)
    A = T*N*T.T/s.sqrt(3)
    check("Chamber parity in full (S,-S) order", K8==kron(J(2),s.diag(0,N))/2)
    check("Bare masks preserve transverse but leak from full contrasts", all(
        g*transverse==transverse*g and (I(8)-projector)*g*projector!=s.zeros(8) for g in blocks))
    total = sum(blocks,s.zeros(8))
    check("Compressed sum on six contrasts",
          projector*total*projector==kron(J(2),P-3*axis*axis.T/4))
    lost = (I(8)-projector)*total*T.col_join(s.zeros(4,3))
    check("Single-chamber signed mean", lost==s.Rational(3,8)*J(8,3))
    check("Complementary axial and transverse norms",
          (A*T).T*A*T+s.Rational(8,27)*lost.T*lost==I(3))
    transfer = kron(s.Matrix([[0,1],[1,0]]),A)
    rotor = I(8)-transverse+transfer
    check("Quarter-turn exchange fixes axial and mean components",
          rotor.T*rotor==I(8) and rotor*(I(8)-transverse)==I(8)-transverse and
          rotor**2==I(8)-2*transverse)
    check("Axial rows vanish and six-point K is even", K==kron(J(2),N)/2 and K8.rank()==K.rank() and K8.extract([0,4],range(8))==s.zeros(2,8))
    G = [A.extract(OUTER,OUTER) for A in blocks]
    parts = [K.multiply_elementwise(A) for A in G]
    check("Signed masks select single chamber blocks", all(
        A == kron(I(2)[:,m//2]*I(2)[m%2,:],N)/2 for m,A in enumerate(parts)))
    a,b,c,d = parts
    check("Nilpotent steps and return products",
          b*b==c*c==s.zeros(6) and b*c==a*a and c*b==d*d)
    U = I(3)-J(3)/3
    Q = kron(I(2),U)
    g0,g1,g2,g3 = [s.Matrix(m) for m in (
        [[-1,1],[1,0]],[[1,-1],[0,1]],[[1,0],[-1,1]],[[0,1],[1,-1]])]
    check("Four unsigned restrictions on transverse contrasts",
          all(A*Q==kron(g,U) for A,g in zip(G,(g0,g1,g2,g3))))
    F = s.Matrix([[0,1],[1,0]])
    check("Golden spectra and integral shears",
          all(g.trace()==g.det()==-1 for g in (g0,g3)) and
          all(g.det()==1 and (g-I(2))**2==s.zeros(2) for g in (g1,g2)))
    check("Golden squares are shear products", g0**2==g1*g2 and g3**2==g2*g1)
    D = kron(s.diag(1,-1),I(3))
    Kd = D*K*D
    check("Unsigned masks give parity, exchange and chiral generator",
          kron(g3-g0,U)==D*Q and (g0+g3+I(2))/2==F and
          kron(g2-g1,U)==D*kron(F,U))
    check("Both quadratic projectors", -K*K/3==kron(I(2)+F,U)/2
          and -Kd*Kd/3==kron(I(2)-F,U)/2)
    verts = [s.Matrix([1,0]),s.Matrix([-1,s.sqrt(3)])/2,s.Matrix([-1,-s.sqrt(3)])/2]
    pts = [(3*verts[i]+verts[j])/8 for i,j in permutations(range(3),2)]
    check("Projected face radius and two alternating squared chord lengths",
          all(p.dot(p)==s.Rational(7,64) for p in pts) and
          Counter((x-y).dot(x-y) for x,y in combinations(pts,2)) ==
          {s.Rational(k,64):v for k,v in [(3,3),(12,3),(21,6),(27,3)]})
    return K8, K, Kd, D, Q


def cavity(K,Kd,D,Q):
    edges = [(0,1),(0,2),(0,3),(2,3),(1,3),(1,2)]
    R = s.Matrix(4,6,lambda i,j: int(i in edges[j]))
    L = 8*I(6)-R.T*R
    W = I(3).col_join(-I(3))/s.sqrt(2)
    check("Six midpoints in signed-axis order", R.T*S/2==W*s.sqrt(2))
    check("Tetrahedral incidence Gram", R*R.T==2*I(4)+J(4))
    check("Octahedral midpoint block eigenvalues", L.eigenvals()=={2:1,6:3,8:2})
    check("Exactly two compact modes", R*K==s.zeros(4,6) and
          K.rank()==6-R.rank()==2 and L*K==8*K)
    check("Full odd space and transverse dual", L*W==6*W and
          L*Kd==6*Kd and Kd.rank()==(R*Kd).rank()==2 and Kd*W*n==s.zeros(6,1))
    check("Normalized incidence is exactly the four-face frame",
          R*W/s.sqrt(2)==T and T.T*T==I(3) and T*T.T==P)
    check("Static Schur complement has only the contrast stiffness",
          3*I(4)-R*L.inv()*R.T==s.Rational(8,3)*P)
    T1 = (K-Kd)/(2*s.sqrt(3))
    check("Flywheel generator commutes with midpoint block",
          L*T1==T1*L and T1*K==K*T1 and T1*Kd==Kd*T1)
    check("Only the dual reaches the corners", R*T1*W/s.sqrt(2)==-T*N/(2*s.sqrt(3)))
    axial = W*n*n.T*W.T
    B = R*(Kd/s.sqrt(3)+axial)*W/s.sqrt(2)
    check("Axial projector from odd complement", axial==W*W.T+Kd**2/3)
    check("Completed frame through incidence", (B-T*(N/s.sqrt(3)+n*n.T)).expand()==s.zeros(4,3) and (B.T*B).expand()==I(3))
    check("Parity converts an invisible transverse pair to a visible pair",
          D*K*D==Kd and (R*D*K).rank()==2)
    z = s.Symbol("z")
    schur = (3-z/2)*I(4)-R*(L-z*I(6)).inv()*R.T
    expected = (8-z)/((2-z)*(6-z))*(4*P-z*(6-z)*I(4)/2)
    check("Spectral Schur identity with half weight per corner",
          (schur-expected).applyfunc(s.cancel)==s.zeros(4))
    check("Corner resolvent has a removable singularity at eight",
          (R*(L-z*I(6)).inv()*R.T).applyfunc(s.cancel).subs(z,8)==-I(4))
    # Both local sectors mix under an explicit odd term, absent at zero strength.
    u = s.Symbol("u")
    check("Proposed parity coupling gives a two-level splitting",
          ((L+u*D-7*I(6))**2*Q-(1+u**2)*Q).expand()==s.zeros(6))

def energy_refinement():
    # y = T x gives the four parent potentials in the contrast gauge.
    edges = list(combinations(range(4),2))
    R = s.Matrix(4,6,lambda i,j: int(i in edges[j]))
    mid = (8*I(6)-R.T*R).inv()*R.T*T
    check("Harmonic midpoint extension", mid==R.T*T/6)
    maps = []
    for i in range(4):
        child = s.Matrix.vstack(*(T.row(i) if j==i else
            mid.row(edges.index(tuple(sorted((i,j))))) for j in range(4)))
        maps.append(T.T*child)
    check("Four child gradients", all(
        M==(I(3)+S.row(i).T*S.row(i))/6 for i,M in enumerate(maps)))
    check("Sum of four quadratic energies", sum((M.T*M for M in maps),s.zeros(3))==2*I(3)/3)
    paths = [I(3)]
    for depth in range(1,4):
        paths = [M*parent for M in maps for parent in paths]
        gram = sum((Y.T*Y for Y in paths),s.zeros(3))
        check(f"Shared norm over {len(paths)} child contrasts",
              s.Rational(3,2)**depth*gram==I(3))

    def slope(v):
        return s.simplify(sum(s.sqrt((M*v).dot(M*v)) for M in maps))
    axis,diag = slope(I(3)[:,0]),slope(n)
    check("Distinct first corrections on unit directions",
          axis==2*s.sqrt(6)/3 and s.simplify(diag-(2+s.sqrt(6))/3)==0 and axis>diag)


def refinement():
    # Glue half-size cells by exact integer barycentric coordinates.
    cells = [tuple(tuple(row) for row in I(4).tolist())]
    for depth in range(1,4):
        cells = [tuple(tuple(a+b for a,b in zip(v,w)) for w in cell)
                 for cell in cells for v in cell]
        interior = sorted({p for cell in cells for p in cell if max(p)<2**depth})
        pos = {v:i for i,v in enumerate(interior)}
        size = len(pos)
        L = s.zeros(size)
        for cell in cells:
            for v in cell:
                if v in pos:
                    L[pos[v],pos[v]] += 3
                    for w in cell:
                        if w in pos and v!=w:
                            L[pos[v],pos[w]] -= 1
        null = [size-(L-k*I(size)).to_DM().rank() for k in (6,8)]
        check(f"Dirichlet depth {depth} on {size} sites, multiplicities 6/8 = {null}",
              size==2*4**depth-2 and null==[4**(depth-1)+2,4**depth-2])


def flywheel():
    A = s.Matrix([[-2,1,-2],[0,1,0],[-6,2,-s.Rational(99,10)]])
    C = s.Matrix([[0,-1,0],[-1,0,-2],[2,-6,2]])/2
    G = s.Matrix([[3,-1,0],[-1,3,0],[0,0,1]])
    g,l = s.symbols("g l")
    M = A+g*C
    check("Positive metric and symmetric pencil", G.is_positive_definite and G*M==M.T*G)
    d = s.Matrix([5,15,-4])
    check("Stationary witness and overlap",
          (A+C)*d==s.Rational(11,10)*d and
          d.dot(G*C*d)/(2*d.dot(G*d))==s.Rational(59,308) and
          d[2]**2/d.dot(G*d)==s.Rational(2,77))
    p = (40*(l*I(3)-M).det()).expand()
    check("Simple branches on the entire gain interval",
          s.Poly(s.discriminant(p,l),g).count_roots(0,2)==0)
    R = s.Poly(s.resultant(p,p.diff(g),l),g)
    lo,hi = [s.Rational(a,10**12) for a in (324122394753,324122394754)]
    check("Unique stationary derivative zero in certified bracket",
          R.count_roots(0,2)==R.count_roots(lo,hi)==1 and R.eval(lo)*R.eval(hi)<0)
    for x in (0,1,2):
        roots = s.Poly(p.subs(g,x),l).intervals(eps=s.Rational(1,100000))
        signs = []
        for (a,b),mult in roots:
            parts = [s.Poly(p.diff(v).subs(g,x),l) for v in (g,l)]
            if mult!=1 or any(d.count_roots(a,b) for d in parts):
                raise ArithmeticError("Insufficient root isolation")
            signs.append(s.sign(-parts[0].eval(a)/parts[1].eval(a)))
        check(f"Signs of ordered overlaps at gain {x}", signs==[1,-1,1 if x else -1])
    for i,expr in [(1,g**2*(10*g-31)/20),(2,4*g*(g**2-2*g+8))]:
        e = I(3)[i,:]
        check(f"Nonzero mode component {i+1} on the open interval",
              s.expand(e.col_join(e*M).col_join(e*M*M).det()-expr)==0)
    X = s.Matrix(s.symbols("a b c"))
    cross = s.Matrix.hstack(*(X.cross(e) for e in I(3).columnspace()))
    block = s.Matrix(4,4,lambda i,j:S.row(i).cross(S.row(j)).dot(X))
    check("Central current cross product", block==-S*cross*S.T)
    for i in range(4):
        a,b,c = [S.row(j) for j in range(4) if j!=i]
        check(f"Ring {i} mean orientation", (-1)**i*(a.cross(b)+b.cross(c)+c.cross(a))==4*S.row(i))
    check("Transverse null and rank-one completion",
          cross**2==X*X.T-X.dot(X)*I(3) and cross*X==s.zeros(3,1))
    p = s.Matrix(s.symbols("x y z"))
    z = n.dot(p)
    check("Polar trace difference", s.expand(s.prod(n.cross(p)+n*z)-s.prod(n.cross(p))
          -z*(5*z**2-3*p.dot(p))/(6*s.sqrt(3)))==0)
    r,b = s.symbols("r b",positive=True)
    mu = r/(1+r)
    W = -b-s.log(1-b)
    L = r-s.log(1+r)
    check("Inverse marginal cost and conjugate", s.simplify(W.diff(b).subs(b,mu)-r)==0
          and s.simplify((mu*r-W.subs(b,mu)-L).expand(log=True))==0)
    check("Flux and longitudinal susceptibility", s.simplify((r**2/2-L).diff(r)-r*mu)==0
          and s.simplify((r*mu).diff(r)-r*(r+2)/(1+r)**2)==0)


def lab(K8):
    sys.path.insert(0,str(LAB))
    import ring
    idx = [ring.cube.index(tuple(map(int,format(i,"03b")))) for i in ORDER]
    check("Compare to original 64-pair signed tensor", ring.K.extract(idx,idx)==K8)
    for filename in ("verify_currents.py","verify_branch.py","verify_response.py"):
        result = subprocess.run([sys.executable,"-B",filename],cwd=LAB/"06-flywheel-aqual",
                                stdout=subprocess.PIPE,text=True)
        check("Study 06 "+filename, result.returncode==0)


if __name__ == "__main__":
    args = argparse.ArgumentParser()
    args.add_argument("--lab",action="store_true")
    options = args.parse_args()
    matrices = gasket()
    cavity(*matrices[1:])
    refinement()
    energy_refinement()
    flywheel()
    if options.lab:
        lab(matrices[0])
    print(f"{COUNT}/{COUNT} checks passed.")
