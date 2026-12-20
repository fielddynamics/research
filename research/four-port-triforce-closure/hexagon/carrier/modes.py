"""Exact dipole reduction, four faces and a reciprocal counterexample."""
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")
I=s.eye(6)
R=I[:,[1,2,3,4,5,0]]
L=2*I-R-R.T
P=s.Matrix([[s.cos(j*s.pi/3),s.sin(j*s.pi/3)] for j in range(6)])
assert L.eigenvals()=={0:1,1:2,3:2,4:1}
assert L*P==P and P.T*P==3*s.eye(2)
# All symmetric circulant quadratic kernels give a scalar dipole block.
a,b,c,d=s.symbols("a b c d")
K=a*I+b*(R+R.T)+c*(R**2+(R.T)**2)+d*R**3
assert (K*P-(a+b-c-d)*P).applyfunc(s.expand)==s.zeros(6,2)
print("Ring spectrum",L.eigenvals(),"dipole eigenvalue",a+b-c-d)
# Any orthonormal tangent frame gives E E.T = I - n n.T.
N=s.Matrix([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/s.sqrt(3)
faces=[s.eye(3)-N[i,:].T*N[i,:] for i in range(4)]
assert sum(faces,s.zeros(3))==8*s.eye(3)/3
ell=s.symbols("ell",nonnegative=True)
assert ((I+ell*L)*P/(1+ell)-P).applyfunc(s.cancel)==s.zeros(6,2)
print("Four face sum",sum(faces,s.zeros(3)))
# Normalized radial response and its actual Jacobian.
u,v,w=s.symbols("u v w",positive=True)
X=s.Matrix([u,v,w])
r=s.sqrt(X.dot(X))
f=s.Function('f')
x=s.symbols('x',positive=True)
df=s.diff(f(x),x).subs(x,r)
Jac=(f(r)*X).jacobian(X)
assert (Jac-f(r)*s.eye(3)-df*X*X.T/r).applyfunc(s.simplify)==s.zeros(3)
loads=[x,x*(1+2*x+3*x**2+x**3)/(1+3*x+2*x**2+x**3)]
for j,t in enumerate(loads):
    F=s.factor(1/(1+t))
    H=s.factor(F+x*s.diff(F,x))
    assert s.cancel(t*t.subs(x,1/x)-1)==0
    assert s.cancel(F+F.subs(x,1/x)-1)==0
    assert F.subs(x,1)==s.Rational(1,2)
    assert s.limit((1-F)/x,x,0)==s.limit(x*F,x,s.oo)==1
    for fn in [t,t.diff(x),H]:
        assert all(all(c>0 for c in s.Poly(p,x).all_coeffs() if c)
                   for p in s.fraction(s.cancel(fn)))
    assert H.subs(x,1)==[s.Rational(1,4),s.Rational(3,14)][j]
    assert (s.cancel(H-F**2)==0)==(j==0)
    print("load",t,"H_perp",F,"H_parallel",H)
    print("at x=1",F.subs(x,1),H.subs(x,1),"ratio minus 1",(F/H-1).subs(x,1))
t=s.Function("t")(x)
F=1/(1+t)
assert s.simplify(F+x*F.diff(x)-F**2-(t-x*t.diff(x))/(1+t)**2)==0
print("All dipole checks passed")
