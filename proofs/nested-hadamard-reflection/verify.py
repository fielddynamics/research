"""Exact address-space tests for the nested reflection lemma. Requires SymPy."""
from itertools import product
import sympy as sp

passed = 0


def check(name, condition):
    global passed
    if not condition:
        print("FAIL", name)
        raise SystemExit(1)
    print("PASS", name)
    passed += 1


def rank(matrix):
    return matrix.to_DM().rank()


X = list(product(range(4), repeat=3))
I = sp.eye(64)
Z = sp.zeros(64)
turn = (0, 2, 3, 1)
G = I[:, [X.index(tuple(turn[i] for i in x)) for x in X]]
Q = (I + G + G**2) / 3
P = [sp.Matrix([[sp.Rational(int(x[:j] == y[:j]), 4**(3-j))
                 for y in X] for x in X]) for j in range(4)]
D = [P[i+1] - P[i] for i in range(3)]
V = Q - P[0]
check("common turn has order three", G**3 == I and G != I)
check("fixed-space projection", Q.T == Q and Q*Q == Q and rank(Q) == 22)
check("nested symmetric prefix means", all(
    P[i].T == P[i] and P[i]*P[j] == P[min(i, j)] for i in range(4) for j in range(4)))
check("common turn preserves each prefix space", all(G*p == p*G for p in P))
check("raw detail ranks", [rank(p) for p in D] == [3, 12, 48])
check("fixed prefix ranks", [rank(Q*p) for p in P] == [1, 2, 6, 22])
check("fixed detail ranks", [rank(Q*p) for p in D] == [1, 4, 16])
check("constant removed", V*V == V and rank(V) == 21 and V*P[0] == Z)
H = sp.Matrix([[1,1,1,1], [1,-1,1,-1], [1,1,-1,-1], [1,-1,-1,1]]) / 2
W = sp.kronecker_product(H,H,H)
check("Walsh basis orthonormal", W.T*W == I)
grades = [max([i+1 for i, a in enumerate(x) if a] or [0]) for x in X]
check("Walsh last digit selects the detail", all(
    W.T*p*W == sp.diag(*[int(k == i) for k in grades]) for i,p in enumerate(D,1)))
R, S = [2*p-I for p in P[1:3]]
check("two orthogonal involutions", all(r.T*r == I and r*r == I for r in (R,S)))
check("product reverses the middle", R*S == S*R == I-2*D[1])
s = sp.Symbol("s", real=True)
A = lambda k: I + (k-1)*D[1]
# Check the coefficients of 1 and (s-1) separately.
check("all face means and fine details retained", P[1]*D[1] == Z and D[2]*D[1] == Z)
check("middle scaled", D[1]*D[1] == D[1] and D[1].T == D[1])
check("full address trace", sp.expand(A(s).trace()) == 52 + 12*s)
check("fixed trace including the constant",
      sp.expand(Q.trace() + (s-1)*(Q*D[1]).trace()) == 18 + 4*s)
check("constant is retained for every setting",
      D[1]*P[0] == Z and Q*P[0] == P[0] and P[0].trace() == 1)
t0, t1 = V.trace(), (V*D[1]).trace()
check("signed trace", sp.expand(t0+(s-1)*t1) == 17+4*s)
check("energy trace", sp.expand(t0+(2*(s-1)+(s-1)**2)*t1) == 17+4*s**2)
check("ranks at the three settings", [rank(V*A(k)) for k in (-1,0,1)] == [21,17,21])
check("mean of endpoints", A(0) == (I+R*S)/2)
y = sp.Matrix([(4,2,1,1)[b] + 2*c-3 for a,b,c in X])
check("worked example with within-channel variation",
      R*S*y == sp.Matrix([(0,2,3,3)[b]+2*c-3 for a,b,c in X]))
J = sp.diag(-1,1,1,1)
point = sp.kronecker_product(J,J)
flip = sp.eye(16)[:, [4*j+i for i,j in product(range(4), repeat=2)]]
check("independent trace checks", point != flip and
      all(sp.expand(1+(sp.eye(16)+s*f).trace()) == 17+4*s for f in (point,flip)))
k = sp.Symbol("k")
def pointing_excess(n):
    # One reversed child among n, after two cuts.
    signs = [-1] + [1]*(n-1)
    return sum(a*b for a in signs for b in signs)
check("pointing and transposition coefficients agree only at one and four labels",
      sp.factor((k-2)**2-k) == (k-4)*(k-1)
      and all(pointing_excess(n) == (n-2)**2 for n in range(1, 13))
      and [n for n in range(1, 13) if pointing_excess(n) == n] == [1, 4])
print(f"{passed}/{passed} checks passed.")
