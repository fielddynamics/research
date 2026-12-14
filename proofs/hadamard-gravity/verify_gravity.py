"""Exact checks for the Hadamard cycle and gravitational response paper.
Run with Python 3.10+ and SymPy. No measured constants are used.
"""
from itertools import product
from math import prod
import sympy as s

checks = []

def check(name, condition):
    if not condition:
        raise AssertionError(name)
    checks.append(name)
    print(f"{len(checks):02d}  PASS  {name}")

# Polynomial coordinates in F4, in order 0, 1, w, w+1.
def mul(a, b):
    out = (a if b & 1 else 0) ^ (a << 1 if b & 2 else 0)
    return out ^ 7 if out & 4 else out

def scale(a, v):
    return tuple(mul(a, x) for x in v)

def trace(x):
    return x ^ mul(x, x)

def pairing(x, y):
    return sum(trace(mul(i, j)) for i, j in zip(x, y)) % 2

def L(v):
    a, b, c = v
    return mul(2, c), a ^ c, b ^ c

def LT(v):
    a, b, c = v
    return b, c, mul(2, a) ^ b ^ c

def grade(v):
    return max((i for i in (1,2,3) if v[i-1]), default=0)

def prefix(j, X):
    return s.Matrix([[int(a[:j] == b[:j]) for b in X] for a in X]) / 4**(3-j)

def run():
    X = list(product(range(4), repeat=3))
    I = s.eye(21)
    J = s.ones(21)
    H = s.Matrix([[(-1)**trace(mul(a,b)) for b in range(4)] for a in range(4)])
    W = s.Matrix([[(-1)**pairing(a,b) for b in X] for a in X])
    check("field trace has values in F2", set(map(trace, range(4))) == {0,1})
    check("tetrahedral Gram matrix", H[:,1:]*H[:,1:].T == 4*s.eye(4)-s.ones(4))
    check("four point return with signed input and output",
          -s.diag(-1,1,1,1)*(s.ones(4)/2-s.eye(4))*s.diag(-1,1,1,1) == H[[0,1,3,2],:]/2)
    check("three sweeps equal direct character read", s.kronecker_product(H,H,H) == W)
    check("Parseval", W*W.T == 64*s.eye(64))
    Z = s.Matrix(64,64,lambda i,j:int((int(i)&int(j))==int(j)))
    binary = Z*s.diag(*[(-2)**i.bit_count() for i in range(64)])*Z.T
    # Tr(a*b) has F2 matrix [[0,1],[1,1]] in the polynomial basis.
    swap = [X.index(tuple((0,2,3,1)[a] for a in v)) for v in X]
    check("Pascal subset factorization with trace pairing", binary[swap,:] == W)
    check("all 4096 adjoint pairings", all(pairing(L(v),x)==pairing(v,LT(x))
                                            for v in X for x in X))
    check("L is a permutation", len(set(map(L,X))) == 64)
    check("projective compatibility", all(L(scale(t,v))==scale(t,L(v))
                                          for t in range(4) for v in X))
    orbit = []
    v = (1,0,0)
    for _ in range(63):
        orbit.append(v)
        v = L(v)
    check("nonzero orbit has length 63", v == orbit[0] and set(orbit) == set(X[1:]))
    check("L^21 is scalar w", all(orbit[(i+21)%63] == scale(2,u)
                                 for i,u in enumerate(orbit)))
    check("L^3 minus L^2 minus L equals w I",
          all(tuple(a^b^c for a,b,c in zip(L(L(L(x))),L(L(x)),L(x)))==scale(2,x) for x in X))
    lines = [{scale(t,v) for t in (1,2,3)} for v in orbit[:21]]
    check("partition of nonzero frequencies", len(set.union(*lines))==63 and
          all(len(g)==3 for g in lines))
    # Columns of F are unnormalized orbit sums in the original 64 addresses.
    F = s.Matrix.hstack(*(sum((W[:,X.index(v)] for v in group),s.zeros(64,1))
                           for group in lines))
    check("orbit sums have squared length 192", F.T*F == 192*I)
    check("common mass is separate", s.ones(1,64)*F == s.zeros(1,21))
    check("each column reads a 16-site plane", all(list(F[:,i]).count(3)==16 and
          list(F[:,i]).count(-1)==48 for i in range(21)))
    R = s.eye(64)[[X.index(scale(2,x)) for x in X],:]
    check("all invariant contrasts recovered", F*F.T/192 ==
          (s.eye(64)+R+R**2)/3-s.ones(64)/64)
    P = s.eye(64)[[X.index(LT(x)) for x in X],:]
    C = I[:,list(range(1,21))+[0]]
    check("address permutation induces the cycle", P*F == F*C)
    check("cycle preserves the common coefficient", P*s.ones(64,1)==s.ones(64,1))
    check("shorter periods excluded", C**21 == I and all(C**k != I for k in range(1,21)))
    g = list(map(grade,orbit[:21]))
    print("    grade sequence", *g)
    check("multiplicities", [g.count(i) for i in range(1,4)] == [1,4,16])
    for j in range(1,4):
        D = s.diag(*[int(t==j) for t in g])
        check(f"prefix projection on grade {j}", (prefix(j,X)-prefix(j-1,X))*F == F*D)
    M = s.diag(*[int(t==2) for t in g])
    U, E = I-2*M, I-M
    check("return and even projection", U**2==I and E**2==E and 2*E==I+U)
    check("signed traces", [A.trace() for A in (U,E,I)] == [13,17,21])
    check("sign alone carries no attenuation", (C*U)**21 == I)
    check("a literal projection stops the cycle", (C*E)**21 == s.zeros(21))
    a,b,c = s.symbols("a b c")
    T = s.diag(*[(a,b,c)[t-1] for t in g])
    check("symbolic weighted return", (C*T)**21 == a*b**4*c**16*I)
    z = [s.Rational(i+1,22)*s.I**i for i in range(21)]
    D = s.diag(*z)
    check("unequal complex amplitudes", (C*D)**21 == D.det()*I)
    check("intensity determinant", (D.H*D).det() == s.conjugate(prod(z))*prod(z))
    check("a single blocked channel stops every input", (C*D*s.diag(0,*([1]*20)))**21 == s.zeros(21))
    check("sample unequal diagonal fails to commute and a scalar diagonal commutes", (C*D-D*C).norm() != 0 and
          C*(a*I)==(a*I)*C)
    # Source derivatives computed as products of 21 intensity factors.
    e = s.Symbol("e")
    def response(A):
        return prod(1+e*x for x in A.diagonal())
    f, h = response(E), response(U)
    check("even source polynomial", f == (1+e)**17)
    check("signed reference polynomial", h == (1+e)**17*(1-e)**4)
    check("slope calibration", f.diff(e).subs(e,0)/h.diff(e).subs(e,0)==s.Rational(17,13))
    check("normalised logarithmic curvatures",
          [s.simplify(-s.log(y).diff(e,2).subs(e,0)/y.diff(e).subs(e,0)**2)
           for y in (f,h)] == [s.Rational(1,17),s.Rational(21,169)])
    check("different intensities with identical product",
          prod([s.Rational(1,4)]*21)==prod([s.Rational(1,2),s.Rational(1,8)]+[s.Rational(1,4)]*19))
    # Obtain scan rows by conjugating the actual middle projection.
    B = s.Matrix.vstack(*[(C**k*M*C.T**k).diagonal() for k in range(21)])
    A = B+I
    check("first projective line", [i for i in range(21) if A[0,i]] == [0,1,4,14,16])
    check("shifted projective line intersections", A.T*A == 4*I + J)
    check("four entries per row and column", B*s.ones(21,1)==4*s.ones(21,1)
          and B.T*s.ones(21,1)==4*s.ones(21,1))
    check("exact mask determinant", B.det(method="domain-ge")==76832)
    p = (D.H*D).diagonal().T
    y = s.Matrix([s.trace(C**k*M*C.T**k*D.H*D) for k in range(21)])
    check("recovery from measured sums", B.inv()*y == p)
    check("uniform scan criterion", B.inv()*s.ones(21,1)==s.ones(21,1)/4)
    # Three scans for the grade-constant model, followed by a control.
    Q = s.Matrix([[int(j==k) for k in (1,2,3)] for j in g])
    B3 = (B*Q)[[0,1,20],:]
    check("three scan rows", B3 == s.Matrix([[0,4,0],[0,0,4],[1,0,3]]))
    check("grade recovery", B3.inv() == s.Matrix([[0,-s.Rational(3,4),1],
          [s.Rational(1,4),0,0],[0,s.Rational(1,4),0]]))
    equal = s.ones(3,1)/8
    unequal = s.Matrix([s.Rational(1,128),s.Rational(1,4),s.Rational(1,8)])
    check("equal grade products", prod(Q*equal)==prod(Q*unequal)==s.Rational(1,8)**21)
    check("distinct scan triples", B3*equal==s.ones(3,1)/2 and
          B3*unequal==s.Matrix([1,s.Rational(1,2),s.Rational(49,128)]))
    check("each pair of the three selected sums has rank two",
          all(B3[rows,:].rank()==2 for rows in ([0,1],[0,2],[1,2])))
    check("L seventh power on all addresses",
          all(orbit[(i+7)%63] == scale(2,tuple(j^k for j,k in zip(v,L(L(v)))))
              for i,v in enumerate(orbit)))
    # Unit column norms, overlap 3/5. Scaling by 1/2 gives a contraction.
    S = I.copy()
    S[0,1], S[1,1] = s.Rational(3,5), s.Rational(4,5)
    S /= 2
    check("identical scans with mixing", B*(S.T*S).diagonal().T == s.ones(21,1))
    check("smaller determinant with mixing", (S.T*S).det()==s.Rational(16,25)/4**21)
    check("mixed cycle fails scalar identity", (C*S)**21 != S.det()*I)
    check("orthogonality alone cannot fix routing", (C*C.T)**21==I and
          (C*U*C.T)**21 != (U*C.T).det()*I)
    # G formula and variational energy have an independent normalisation.
    alpha, me, hb, speed, kappa, r, m1, m2 = s.symbols("alpha m_e hbar c kappa r m_1 m_2",positive=True)
    beta = f.diff(e).subs(e,0)*alpha**21/h.diff(e).subs(e,0)
    coupling = s.sqrt(kappa*beta)
    phi = lambda m:-coupling*m/(kappa*me*r)
    pair = hb*speed*coupling*(m1*phi(m2)+m2*phi(m1))/(2*me)
    G = s.Rational(17,13)*alpha**21*hb*speed/me**2
    check("conditional pair energy", s.simplify(pair+G*m1*m2/r)==0)
    check("attractive radial force", s.simplify(-pair.diff(r)+G*m1*m2/r**2)==0)
    print(f"\n{len(checks)} checks passed. Exact finite algebra and conditional identities only.")

if __name__ == "__main__":
    run()
