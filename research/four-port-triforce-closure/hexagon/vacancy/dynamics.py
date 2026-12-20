"""Check phase gating, stationary free energy and an illustrative bath coupling."""
import sys
from pathlib import Path
import sympy as s
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'flux'))
from port import D, I, U, R
if not __debug__:
    raise RuntimeError("Enable assertions")
P=D*D.T/6
C=I-(I+R**2+R**4)/3
Q=C-P
v=s.symbols("v",positive=True)
# Covariance v on the dipoles, unmodified quadrupoles.
gated=v*P+Q
observed=[]
for n in range(3):
    propagated=U**n*gated*(U**n).T
    observed.append(s.factor(s.trace(P*propagated)/2))
assert [s.expand(o) for o in observed]==[v,(v+3)/4,(v+3)/4]
print("Mean dipole energy after one phase-specific tilt:",observed)
assert U*(v*C)*U.T==v*C
# Gaussian relative entropy on the active subspace only.
def cost(d):
    return d*(v-1-s.log(v))/2
assert s.simplify(cost(P.rank())-(v-1-s.log(v)))==0
assert s.simplify(cost(C.rank())-2*cost(P.rank()))==0
print("Gaussian KL: one measured pair",cost(P.rank()),"stationary active space",cost(C.rank()))
# A lossless enlargement with identical external active modes.
a=s.symbols("a",real=True)
L=s.Matrix([[s.cos(a),s.sin(a)],[-s.sin(a),s.cos(a)]])
O=s.kronecker_product(L,s.eye(6))*s.diag(U,I)
assert (O.T*O-s.eye(12)).applyfunc(s.trigsimp)==s.zeros(12)
w=s.symbols('w',positive=True)
next_cov=(O*s.diag(w*C,v*C)*O.T)[:6,:6]
assert (next_cov-(w*s.cos(a)**2+v*s.sin(a)**2)*C).applyfunc(s.trigsimp)==s.zeros(6)
print("Optional refreshed reservoir: next variance =",w*s.cos(a)**2+v*s.sin(a)**2)
# Blocked encounters: renewal at independent one-stage trials vs static masks.
b=s.symbols('b',nonnegative=True)
m=s.symbols('m')
assert s.solve(s.Eq(m,b*(1+m)),m)[0].equals(b/(1-b))
# Under a static iid mask, a period-three walk can miss forever.
for i in range(6):
    orbit={list(U**n*I[:,i]).index(1) for n in range(3)}
    assert len(orbit)==3
assert b**len(orbit)==b**3
print("Frozen independent mask: probability of never accessing a vacancy =",b**3)
print("All dynamics checks passed")
