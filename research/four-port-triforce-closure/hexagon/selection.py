"""Exact hexagon selection tests. Python 3, SymPy. Run with assertions on."""
from itertools import permutations
from pathlib import Path
import sys
import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "v4"))
import model as m

I = s.eye(6)
labels = [(0,1),(2,1),(2,0),(1,0),(1,2),(0,2)]
A = s.Matrix([list(s.eye(3).row(i)) for i,j in labels])
B = s.Matrix([list(s.eye(3).row(j)) for i,j in labels])
D = A-B
R = I[:,[1,2,3,4,5,0]]
J = R**3
SA,SB = A*A.T-I, B*B.T-I
U = SB*SA
assert J*D == -D and J*U*J == U.T and U**3 == I
assert U**2*D == -J*U*D
assert (I+U+U**2)*D == s.zeros(6,3)
assert U*R**2 == R**2*U
assert s.ones(1,6)*D == s.zeros(1,3)
assert (I+R**2+R**4)*D == s.zeros(6,3)
# All six simultaneous relabellings preserve the two incidence matchings.
for perm in permutations(range(3)):
    G = I[:,[labels.index((perm[i],perm[j])) for i,j in labels]]
    assert G*SA == SA*G and G*SB == SB*G
    assert G*J == J*G

# Derive the face pair from the three-grade orbit before reading the seed.
o, = [list(range(j,21,7)) for j in range(7)
      if all(sum(d[i,i] for i in range(j,21,7))==1 for d in m.Ds)]
P = m.Id[o,:]
M = P*m.M*P.T
K = P*m.restrict(m.kron(m.I,m.I-m.F,m.J))*P.T
one = s.ones(3,1)
def candidates(T):
    return [i for i in range(6) if (D.row(i)*T*one)[0]==0]
ma, kb = candidates(M), candidates(K)
assert ma == [1,4] and kb == [0,3]
balanced = [j for j in range(6) if set((j,(j+1)%6)) & set(ma)
            and set((j,(j+1)%6)) & set(kb)]
assert balanced == [0,3]
print("Orbit",o,"M-balanced vertices",ma,"K-balanced vertices",kb)
print("Balanced references",balanced,"common label q on opposite faces")

# Recover constant values by equal-weight least squares separately per face.
H = (3*s.eye(3)-s.ones(3))/2
assert A.pinv() == A.T/2 and B.pinv() == B.T/2
for n,(a,b) in enumerate([(1,-1),(-1,0),(0,1),(1,-1)]):
    assert A.T*U**n*D/2 == a*H
    assert B.T*U**n*D/2 == b*H
    print("Face factors",n,a,b,"signed read",17+s.Rational(8*a*b,a*a+b*b))
# Even a general chamber-exchange-equivariant linear detector has equal
# common powers and equal difference powers at steps 1 and 2.
assert (I+J)*U**2*D == -(I+J)*U*D
assert (I-J)*U**2*D == (I-J)*U*D
x = P*m.v
assert x == s.Matrix([0,1,1])
y = D*x
assert y + U*y + U**2*y == s.zeros(6,1)
print("Seed",list(x),"face signal",list(H*x))

# A fixed lossless two-channel analyzer maps the first and third local
# inputs onto opposite parity axes iff they are nonzero and orthogonal.
# The middle reading then requires equal endpoint energies.
def eligible(O):
    found=[]
    for k in range(6):
        L = I[[(k+1)%6,k],:]
        t0,t1,t2 = [L*O**n*y for n in range(3)]
        assert t0+t1+t2 == s.zeros(2,1)
        gram = t0.row_join(t2).T*t0.row_join(t2)
        print("edge",k,"endpoint Gram",list(gram))
        if gram[0,0] and gram == gram[0,0]*s.eye(2):
            # Columns t2 and t0 define the common and difference axes.
            W = t2.row_join(t0).T/s.sqrt(gram[0,0])
            assert W*W.T == s.eye(2)
            assert [(17+4*((W*t)[0]**2-(W*t)[1]**2)/t.dot(t))
                    for t in (t0,t1,t2)] == [13,17,21]
            found.append(k)
    return found
forward, reverse = eligible(U), eligible(U.T)
assert forward == [0,4] and reverse == [1,3]
print("Lossless candidates forward/reverse",forward,reverse)
print("Conditional intersection with balanced pairs",
      sorted(set(forward)&set(balanced)),sorted(set(reverse)&set(balanced)))
# At the B-side q pair, imposing neither an angle nor a target, compare
# the spectra of the natural pair exchange and the directed intensity bias.
L = I[[1,0],:]
swap = s.Matrix([[0,1],[1,0]])
bias = s.diag(1,-1)
assert L*SB == swap*L
had = s.Matrix([[1,1],[1,-1]])/s.sqrt(2)
assert had.T*swap*had == bias and swap*bias*swap == -bias
assert L*J == I[[4,3],:]
for label,T in [('pair swap',swap),('directed bias',bias)]:
    z = [L*U**n*y for n in range(4)]
    print(label,[17+4*w.dot(T*w)/w.dot(w) for w in z])
# General real symmetric local observable after any unitary analyzer
# has real quadratic part [[c,d],[d,-c]] on these real probe vectors.
c,d = s.symbols("c d",real=True)
G = s.Matrix([[c,d],[d,-c]])
assert [s.expand((w.dot(G*w))/w.dot(w)) for w in z] == [-c,-d,c,-c]
assert (L*U*D).row(0) == -(L*U*D).row(1)
print("Local normalized biases",-c,-d,c)
# Phase-sensitive calibration and the reflection symmetry of the q edge.
g = s.symbols("g", real=True)
observable = s.Matrix([[c,d+s.I*g],[d-s.I*g,-c]])
assert observable**2 == (c*c+d*d+g*g)*s.eye(2)
probes = [s.Matrix(w) for w in [(1,0),(0,1),(1,1),(1,s.I)]]
assert [s.expand((w.H*observable*w)[0]/(w.H*w)[0]) for w in probes] == [c,-c,d,-g]
reflection = I[:,[labels.index((2-i,2-j)) for i,j in labels]]
assert L*reflection == swap*L
assert reflection*U == U*reflection
# Leaving the initial difference plane after step one.
assert (D.row_join(U*D)).rank()==4 and D.rank()==2
print("Calibrated endpoint, in-phase and quadrature biases",c,-c,d,-g)
print("All selection checks passed")
