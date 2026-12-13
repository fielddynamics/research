"""Supplement A. Exact checks for chamber compression and axial reconstruction. Run with Python 3 and SymPy.
Optional --repo /path/to/fielddynamics-research uses its actual graph and tensor.
"""
from argparse import ArgumentParser
from pathlib import Path
import sys
import sympy as s

I, ones, kron = s.eye, s.ones, s.kronecker_product
sqrt = s.sqrt
count = 0


def check(label, result):
    global count
    if not result:
        raise AssertionError("FAIL " + label)
    count += 1
    print("PASS", label)


def eq(X, Y):
    return all(s.simplify(e) == 0 for e in X-Y)


def comm(X, Y):
    return X*Y-Y*X


# Signs ordered (S, -S). Axis pair digits are read most significant bit first.
S = s.Matrix([[1,1,1], [1,-1,-1], [-1,1,-1], [-1,-1,1]])
X = S.col_join(-S)
T = S/2
P = T*T.T
n = ones(3,1)/sqrt(3)
N = s.Matrix([[0,-1,1],[1,0,-1],[-1,1,0]])
A = T*N*T.T/sqrt(3)
q = T*n
Q = q*q.T
H = P-Q
sx = s.Matrix([[0,1],[1,0]])
sz = s.diag(1,-1)
F, D = kron(sx,I(4)), kron(sz,I(4))
P8, H8 = kron(I(2),P), kron(I(2),H)
zero = s.zeros(8)
bits = [tuple((1-k)//2 for k in v) for v in X.tolist()]
order = [int(''.join(str(i) for i in v),2) for v in bits]


def signed(i,j):
    digits = [2*a+b for a,b in zip(bits[i],bits[j])]
    return S.extract(digits,range(3)).det()/8


K = s.Matrix(8,8,signed)
Kd = D*K*D
check("Hadamard frame and normalized axial projector", T.T*T==I(3) and A**2==-H and Q==P+A**2)
check("Signed tensor in chamber order", K==D*X*N*X.T*D/8 and
      K==sqrt(3)*kron((I(2)+sx)/2,A) and Kd==sqrt(3)*kron((I(2)-sx)/2,A))
check("Squared operators have trace -6 but sum of all entries zero",
      all((M*M).trace()==-6 and sum(M*M)==0 for M in (K,Kd)))
Z = kron(I(2),A)
T1,T2,T3 = kron(sx,A)/2,kron(sz,A)/2,kron(sz*sx,H)/2
check("Canonical generators", T1==(K-Kd)/(2*sqrt(3)) and all(comm(Z,U)==zero for U in (T1,T2,T3)))
check("Cyclic brackets", comm(T1,T2)==T3 and comm(T2,T3)==T1 and comm(T3,T1)==T2)
check("Chamber commutator", 3*D*T3==(Kd**2-K**2)/2)
check("Generator minimal polynomial", T1*T1==-H8/4 and T1**3==-T1/4)
rot = I(8)-H8+2*T1
check("Actual matrix exponential", eq((s.pi*T1).exp(),rot))
check("Transverse transfer, complement fixed",
      rot.T*rot==I(8) and rot*H8==kron(sx,A) and rot*(I(8)-H8)==I(8)-H8)
check("The transfer also rotates and squares to minus identity transversely",
      rot*rot==I(8)-2*H8 and rot*H8!=F*H8)

masks = []
for m in range(4):
    base = ones(2)
    base[m//2,m%2] = 0
    masks.append(kron(base,base,base).extract(order,order))
G0,G1,G2,G3 = masks
check("Mask multiplicities and signed support", all(
    sum(G[i,j] for G in masks)==4-len({2*a+b for a,b in zip(bits[i],bits[j])})
    and (K[i,j]!=0)==(sum(G[i,j] for G in masks)==1)
    for i in range(8) for j in range(8)))
check("Six signed entries per mask", all(
    sum(int(v!=0) for v in G.multiply_elementwise(K))==6 for G in masks))
check("One signed block per omitted digit in (S,-S) order", all(
    G.multiply_elementwise(K)==sqrt(3)*kron(I(2)[:,m//2]*I(2)[m%2,:],A)/2
    for m,G in enumerate(masks)))
Sigma = sum(masks,zero)
U0 = kron(I(2),ones(4,1)/2)
Uq = kron(I(2),q)
check("Transverse subspace invariant for all masks",all(comm(M,H8)==zero for M in masks))
transverse = [s.Matrix(a) for a in (
    [[-1,1],[1,0]], [[1,-1],[0,1]], [[1,0],[-1,1]], [[0,1],[1,-1]])]
check("Four transverse restrictions", all(
    G*H8==kron(g,H) for G,g in zip(masks,transverse)))
leaks = s.Matrix.hstack(*[(U0.T*M*Uq).reshape(4,1) for M in masks])
check("All axial-to-mean matrix elements", leaks==sqrt(3)/4*s.Matrix([
    [-2,3,-1,3],[3,-2,3,-1],[-1,3,-2,3],[3,-1,3,-2]]))
check("No nonzero linear combination of bare masks preserves all six contrasts",
      leaks.det()==-s.Rational(243,256))
check("Compressed sum", P8*Sigma*P8==kron(ones(2),H+Q/4))
check("Compressed parity and triangular differences",
      P8*(G3-G0)*P8==kron(sz,H-5*Q/4) and P8*(G2-G1)*P8==kron(sz*sx,H-5*Q/4))
check("Uncompressed parity combination acts exactly on the trapped pair",
      (G3-G0)*K==D*K and (G3-G0)*K*(G3-G0)==Kd)
check("Leakage into the means", U0.T*Sigma*Uq==3*sqrt(3)*ones(2)/4)
E = T.col_join(s.zeros(4,3))
U = ones(8,1)/sqrt(8)
M = (I(8)-P8)*Sigma*E
check("Single-chamber signed axial amplitude", M==s.Rational(3,8)*ones(8,3)
      and M==sqrt(s.Rational(27,8))*U*n.T)
check("Complementary intensity identity",
      (A*T).T*A*T+s.Rational(8,27)*M.T*M==I(3))
B = A*T + sqrt(s.Rational(8,27))*q*U.T*M
check("Exact recovery of Corollary 1",eq(B,T*(N/sqrt(3)+n*n.T)) and eq(B.T*B,I(3)))
even,odd = (E+F*E)/sqrt(2),(E-F*E)/sqrt(2)
Me,Mo = [(I(8)-P8)*Sigma*V for V in (even,odd)]
check("Balanced and opposite preparations have different factors",
      Me.T*Me==s.Rational(27,4)*n*n.T and Mo==s.zeros(8,3))

check("Parity reorientation restores the axial signal on opposite rings",
      D*odd==even and eq(U.T*Sigma*D*odd, sqrt(s.Rational(27,4))*n.T))
check("Body-diagonal circular amplitudes remain mean-free even through the sum",
      eq(U.T*Sigma*even*(I(3)-n*n.T),s.zeros(1,3)))
check("Transverse and parity-aligned axial read recovers the same frame",
      eq(A*T+2*q*U.T*Sigma*D*odd/sqrt(27),B))

alpha,beta=s.symbols("alpha beta", real=True)
mixed=alpha*E+beta*F*E
check("Arbitrary signed pair law",eq((I(8)-P8)*Sigma*mixed,(alpha+beta)*M))
check("Axial and transverse inputs separate",M*n==sqrt(s.Rational(27,8))*U
      and M*(I(3)-n*n.T)==s.zeros(8,3) and A*T*n==s.zeros(4,1))

# Global convexity of the sextic and of its sixth root.
angle=s.symbols("theta",real=True)
lam,t=s.symbols("lambda t",real=True)
g=1+lam*t/2
gp2=9*lam**2*t*(1-t)
gpp=9*lam*(1-2*t)
wave=1+lam*s.sin(3*angle)**2/2
check("Angular derivatives used in the polar Hessian",
      s.trigsimp(wave.diff(angle,2)-gpp.subs(t,s.sin(3*angle)**2))==0 and
      s.trigsimp(wave.diff(angle)**2-gp2.subs(t,s.sin(3*angle)**2))==0)
kernel=s.expand(g**2+g*gpp/6-5*gp2/36)
check("Sextic kernel affine in sin^2(3 theta)",s.degree(kernel,t)==1 and
      kernel.subs(t,0)==1+3*lam/2 and s.expand(kernel.subs(t,1)-(1+lam/2)*(1-lam))==0)
check("Hessian determinant and hexagonal limit",s.expand(30*g*(6*g+gpp)-25*gp2-180*kernel)==0
      and kernel.subs({lam:s.Rational(74,27),t:1})==-s.Rational(3008,729))
u=s.symbols("u",positive=True)
gu=u**s.Rational(1,6)
check("Sixth root curvature has the same numerator",
      s.simplify(u**s.Rational(11,6)*(gu+gu.diff(u)*gpp+gu.diff(u,2)*gp2)
                 -(u**2+u*gpp/6-5*gp2/36))==0)

# Glued and isolated boundary conventions.
edges=[(0,1),(0,2),(0,3),(2,3),(1,3),(1,2)]
R=s.Matrix(4,6,lambda i,j:int(i in edges[j]))
L=8*I(6)-R.T*R
check("Midpoint spectrum", L.eigenvals()=={2:1,6:3,8:2})
check("Corner resolvent",eq(R*(L-lam*I(6)).inv()*R.T,6*(I(4)-P)/(2-lam)+2*P/(6-lam)))
schur=(3-lam/2)*I(4)-R*(L-lam*I(6)).inv()*R.T
check("Glued Schur complement",eq(schur,
      (8-lam)/((2-lam)*(6-lam))*(4*P-lam*(6-lam)*I(4)/2)))
check("Only the corner resolvent loses the pole at eight",
      schur.applyfunc(s.cancel).subs(lam,8)==s.zeros(4) and L.rank()==6
      and (L-8*I(6)).rank()==4)
free=(3*I(4)).row_join(-R).col_join((-R.T).row_join(L))
check("Isolated degree-three corners",s.expand(free.charpoly(lam).as_expr().subs(free.charpoly(lam).gen,lam)
      -lam*(lam-5)*(lam-8)**2*(lam**2-9*lam+16)**3)==0)
# Flywheel eigenvalues and overlap signs. Ratios use scale-independent eigenvectors.
G=s.Matrix([[3,-1,0],[-1,3,0],[0,0,1]])
A0=s.Matrix([[-2,1,-2],[0,1,0],[-6,2,-s.Rational(99,10)]])
A1=s.Matrix([[0,-1,0],[-1,0,-2],[2,-6,2]])/2
chi=s.Rational(59,308)


def coeff(gain,l):
    d=(A0+gain*A1-l*I(3)).nullspace()[0]
    h=s.simplify(d.dot(G*A1*d)/(2*d.dot(G*d)))
    core=s.simplify(d[2]**2/d.dot(G*d))
    return d,h,core,s.simplify(2*chi*core/h)


l0=(-119-sqrt(11041))/20
v0,h0,c0,b0=coeff(0,l0)
v1,h1,c1,b1=coeff(1,-s.Rational(11,2)-sqrt(22))
mid=coeff(0,(-119+sqrt(11041))/20)
top=coeff(0,1)
check("Zero-gain pencil",s.expand(40*(lam*I(3)-A0).det()
      -4*(lam-1)*(10*lam**2+119*lam+78))==0)
witness=s.Matrix([5,15,-4])
check("Upper witness, occupation and overlap",
      (A0+A1)*witness==s.Rational(11,10)*witness and witness.dot(G*witness)==616
      and witness.dot(G*A1*witness)==236 and s.Rational(16,616)==s.Rational(2,77))
check("Zero-gain slopes and directions",h0>0 and mid[1]<0 and top[1]==-s.Rational(1,12)
      and v0[1]==mid[0][1]==top[0][2]==0 and top[0][1]==3*top[0][0])
check("First-order lower v coefficient is nonzero",(v0[0]/2+v0[2])/(1-l0)>0)
check("Weak-field and unit-overlap ratio bounds",
      s.Rational(52546092,10**8)<b0<s.Rational(52546093,10**8)
      and s.Rational(91426938,10**8)<b1<s.Rational(91426939,10**8))
check("Core current to flux ratio is not constant",b1>b0 and b0>0)
print("Lower core fraction at zero gain",c0.evalf(12))
print("Lower current ratio at zero gain (limit) and g=1", b0.evalf(12),b1.evalf(12))

parser=ArgumentParser(description=__doc__)
parser.add_argument("--repo", type=Path, help="also check the repository tensor and 33-site graph")
args=parser.parse_args()
if args.repo:
    lab=args.repo.resolve()/"research"
    sys.path[:0]=[str(lab/"lattice"),str(lab/"hadamard-null-cone-vortex-flywheel"/"closure-audit")]
    import ring
    import stage_vii as model
    idx=[ring.cube.index(b) for b in bits]
    check("Repository signed tensor",K==ring.K.extract(idx,idx))
    center=s.Matrix([[s.Rational(str(model.H[model.O,model.inner[i,j]])) for i in range(2) for j in range(4)]])
    check("Center response only after inserting the proposed mask map",
          center*E==s.zeros(1,3) and center*even==s.zeros(1,3) and center*Sigma*E==-3*sqrt(3)*n.T)
    check("No center response from opposite currents until parity reorientation",
          center*Sigma*odd==s.zeros(1,3) and eq(center*Sigma*D*odd,-3*sqrt(6)*n.T))
    def rational(X):
        return s.Matrix(X).applyfunc(lambda x:s.Rational(str(x)))
    check("Native graph coefficients", rational(model.A)==A0 and rational(model.C)==A1 and rational(model.G)==G)
print(f"{count}/{count} checks passed.")
