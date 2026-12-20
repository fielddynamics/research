"""Exact algebra for a conditional EM port and two comparison models."""
import sympy as s
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"flux"))
from port import SA, SB, seed, spring, response

if not __debug__:
    raise RuntimeError("Enable assertions")
x,y1,y2,k,a=s.symbols('x Y1 Y2 k a',positive=True)
r=(y1-y2)/(y1+y2)
R=r**2
T=y2/y1*(1+r)**2
assert s.simplify(R+T)==1
assert R.subs({y1:s.Rational(1,2),y2:1})==s.Rational(1,9)
for sign in (-1,1):
    eta=(s.sqrt(1+x)+sign)**2/x
    assert s.simplify((T/R).subs({y1:1,y2:eta})-x)==0
print("Sharp interface R+T=1, required admittance ratios for T/R=x verified")

# E=exp(a*z) u with u''+(k^2-a^2)u=0. Strip exp(a*d) from transfer.
C,S=s.symbols("C S",real=True)
M=s.Matrix([[C-a*S,S],[-k*k*S,C+a*S]])
assert s.expand(M.det()-C*C-(k*k-a*a)*S*S)==0
rho=s.symbols("rho")
v=M*s.Matrix([1+rho,s.I*k*(1-rho)])
reflection=s.factor(s.solve(v[1]-s.I*k*v[0],rho)[0])
assert s.simplify(reflection-a*S/(C-s.I*k*S))==0
power=s.simplify(reflection*s.conjugate(reflection))
assert s.simplify(power-a*a*S*S/(M.det()+a*a*S*S))==0
assert s.simplify(v[0].subs(rho,reflection)-M.det()/(C-s.I*k*S))==0
print("Ramp amplitude",reflection,"R with unit determinant",a*a*S*S/(1+a*a*S*S))
b=s.Symbol("b",positive=True)
low=s.sinh(b)**2/(1+s.sinh(b)**2)
assert s.trigsimp(low-s.tanh(b)**2)==0
print("Low-frequency R series",s.series(s.tanh(b)**2,b,0,6))

# Tetrahedral port normals and static AQUAL Jacobian.
N=s.Matrix([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/s.sqrt(3)
mu=x/(1+x)
A=mu*s.eye(3)+x*s.diff(mu,x)*N[0,:].T*N[0,:]
vals=[s.factor((n*A*n.T)[0]) for n in [N[i,:] for i in range(4)]]
assert vals[0]==s.factor(mu*(2-mu))
assert vals[1:]==[s.factor(mu*(1+(1-mu)/9))]*3
assert s.simplify(sum(vals)-4*mu*(1+(1-mu)/3))==0
print("Normal stiffness for [111] host at x=1",[j.subs(x,1) for j in vals])
# Any opposite hexagon vertices give identical even quadratic weights.
from port import D
assert D[3:,:]==-D[:3,:]

# Outgoing site zero, h=omega Z/(2 kappa); compare step 3 to step 0.
h=s.Symbol("h",real=True)
B=spring(SB,h)
U=B*spring(SA,h)
def read(z):
    return response(s.factor((B.H*z)[0]),s.factor(z[0]))
f0=read(seed)
f3=read((U**3*seed).applyfunc(s.factor))
print("Step 0",s.series(f0,h,0,6),"step 3",s.series(f3,h,0,6))
diff=s.factor(f3-f0)
print("Return minus launch",diff)
assert s.limit(diff/h**4,h,0)==32
assert s.factor((1-mu)/(1-mu)**2-1)==x
assert s.simplify((1-mu-x*s.diff(mu,x))-(1-mu)**2)==0
print("Kinetic anisotropy identity verified for the simple mu law")
print("All checks passed")
