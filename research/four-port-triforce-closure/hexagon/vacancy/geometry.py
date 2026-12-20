"""Exact six-site and four-face geometry. Imports the preceding port model."""
from pathlib import Path
import sys
from itertools import product
import sympy as s
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'flux'))
from port import D, R, U, I, J, seed
if not __debug__:
    raise RuntimeError("Enable assertions")

P = D*D.T/6
L = 2*I-R-R.T
C = I-(I+R**2+R**4)/3
Q = C-P
for projector,rank in [(P,2),(Q,2),(C,4)]:
    assert projector.T == projector == projector**2 and projector.rank()==rank
assert L*P==P and L*Q==3*Q and P*Q==s.zeros(6)
assert J*P==-P and J*Q==Q
assert U*C==C*U and U.T*U==U**3==I
assert P*U*P==P*U**2*P==-P/2
assert sum(((U**n).T*P*U**n for n in range(3)),s.zeros(6))==3*C/2
assert (I+U+U**2)*C==s.zeros(6)
assert P*seed==seed
for n,share in enumerate([1,s.Rational(1,4),s.Rational(1,4),1]):
    assert P*(U**n).T*P*U**n*P==share*P
    assert P*(U**n).T*Q*U**n*P==(1-share)*P
print("Dipole and quadrupole ranks",P.rank(),Q.rank())
print("Dipole fractions from a dipole launch: 1, 1/4, 1/4, 1")
print("Mean-square dipole fraction for every nonzero state in im(C): 1/2")

# Four body diagonals. The six rows for each face are tangent to it.
signs=[t for t in product([1,-1], repeat=3) if s.prod(t)==1]
T=s.Matrix(signs)/2
V=s.Matrix.vstack(*(D*s.diag(*t)/s.sqrt(2) for t in signs))
H=V/s.sqrt(8)
assert H.T*H==T.T*T==s.eye(3)
assert T*T.T==s.eye(4)-s.ones(4)/4
assert H*T.T*T==H and (H*T.T).rank()==3
assert len(set(tuple(row) for row in V.tolist()))==12
for j,t in enumerate(signs):
    face=V[6*j:6*j+6,:]
    assert face*s.Matrix(t)==s.zeros(6,1)
    assert face.T*face==3*s.eye(3)-s.Matrix(t)*s.Matrix(t).T
for a,b,c in V.tolist():
    assert a*a+b*b+c*c==1 and a*b*c==0
    assert a**4+b**4+c**4-s.Rational(3,5)==-s.Rational(1,10)
print("24 labelled samples, 12 distinct directions, V.T V =",V.T*V)
print("Unit-direction harmonics: cubic 0, quartic -1/10")
# Equal covariance in the four-dimensional invariant subspace is stationary.
assert U*C*U.T==C and s.trace(P*C)==2 and s.trace(C)==4
# The orbit itself does not generate a Gaussian covariance.
orbit=s.Matrix.hstack(*[U**i*seed for i in range(3)])
assert orbit.rank()==2
print("One three-step orbit spans only",orbit.rank(),"dimensions")
# Oriented closed walks of the actual reflection permutation.
b=s.Symbol("b",real=True)
assert s.expand((I-b*U).det()-(1-b**3)**2)==0
assert [s.trace(U**n) for n in range(1,7)]==[0,0,6,0,0,6]
print("Closed-walk determinant",s.factor((I-b*U).det()))
print("All geometry checks passed")
