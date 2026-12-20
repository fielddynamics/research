"""Ensemble, work law, response and counterexamples. Python 3 + SymPy."""
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")
u,t,x,v=s.symbols("u t x v",positive=True)
b=s.Symbol("b",real=True)
N=s.Symbol("N",integer=True,positive=True)
# A single dipole pair of real samples, each with variance 1.
# Polar coordinates u=r^2/2 give baseline exp(-u) du.
Z=s.integrate(s.exp(-u)*s.exp(-t*u),(u,0,s.oo))
assert s.simplify(Z-1/(1+t))==0
mean=s.factor(-s.diff(s.log(Z),t))
var=s.factor(s.diff(s.log(Z),t,2))
assert mean==1/(1+t) and var==mean**2
load=s.solve(s.Eq(mean,v),t)[0]
rate=s.simplify((-t*v-s.log(Z)).subs(t,load))
assert s.simplify(rate-(v-1-s.log(v)))==0
W=rate.subs(v,1-b)
assert s.simplify(W+b+s.log(1-b))==0
assert W.subs(b,0)==W.diff(b).subs(b,0)==0
assert s.simplify(W.diff(b)-b/(1-b))==0
assert s.simplify(W.diff(b,2)-1/(1-b)**2)==0
assert s.simplify(W.diff(b)/b-1/(1-b))==0
print("Tilt Z, mean, variance:",Z,mean,var)
print("Rate at mean v:",rate)
print("Vacancy cost:",W)
# Inverse check: the mean law uniquely fixes the normalized Laplace transform.
assert s.simplify(s.exp(-s.integrate(1/(1+u),(u,0,t)))-Z)==0
# Fixed total squared radius 2N on N pairs -> uniform energy simplex.
for n in (2,3,4,8,24):
    pdf=s.Rational(n-1,n)*(1-u/n)**(n-2)
    assert s.integrate(pdf,(u,0,n))==s.integrate(u*pdf,(u,0,n))==1
    assert s.integrate((u-1)**2*pdf,(u,0,n))==s.Rational(n-1,n+1)
assert s.limit((N-1)/N*(1-u/N)**(N-2),N,s.oo)==s.exp(-u)
print("Finite reservoir: Var(u)=(N-1)/(N+1), exponential limit verified")
# N=2: uniform [0,2]. Same two doublets, different ensemble.
Z2=s.integrate(s.exp(-t*u)/2,(u,0,2))
b2=s.simplify(1+s.diff(s.log(Z2),t))
assert s.simplify(b2.rewrite(s.exp)-(s.coth(t)-1/t).rewrite(s.exp))==0
assert s.limit(b2/t,t,0)==s.Rational(1,3)
assert s.limit((b2.subs(t,3*t)-t)/t**2,t,0)==0
assert s.limit((t/(1+t)-t)/t**2,t,0)==-1
print("Tilted mean depletion at unit load: bath 0.5, fixed total",b2.subs(t,1).evalf(10))
# A different norm-to-capacity map gives a different force.
assert s.factor(s.diff(W.subs(b,b*b),b))==s.factor(2*b**3/(1-b**2))
# A binary occupancy has another entropy, despite permutation symmetry.
bin_cost=b*s.log(2*b)+(1-b)*s.log(2*(1-b))
assert s.simplify(bin_cost.diff(b)-s.log(2*b)+s.log(2*(1-b)))==0
# Proper work conjugacy, with normalized free energy coefficient.
root=s.solve(s.Eq(W.diff(b),x),b)[0]
assert root==x/(1+x)
energy=s.simplify((x**2/2-x*b+W).subs(b,root))
assert s.simplify(energy-(x**2/2-x+s.log(1+x)))==0
assert s.simplify(energy.diff(x)-x**2/(1+x))==0
assert s.simplify(1-energy.diff(x)/x-1/(1+x))==0
assert s.simplify(1-energy.diff(x,2)-1/(1+x)**2)==0
print("b and minimized energy:",root,energy)
# An equilibrium read of a linear load is different from its minimized energy.
naive=x**2*root/2
assert s.factor(naive.diff(x)-energy.diff(x))==x**2/(2*(1+x)**2)
print("Naive minimized quadratic load extra derivative:",s.factor(naive.diff(x)-energy.diff(x)))
# Mean bias and normalized field coupling: distinguish b from the residual fraction.
assert s.simplify(root/x-(1-root))==0
assert s.simplify(s.diff(energy,x)-x*root)==0
# The stationary cycle-average statistic has two pairs, gamma(shape 2, rate 2).
Zstat=s.integrate(4*u*s.exp(-(2+t)*u),(u,0,s.oo))
assert s.simplify(Zstat-4/(2+t)**2)==0
assert s.simplify((-t*v-s.log(Zstat)).subs(t,2*load)-2*rate)==0
print("Stationary full active cost: twice the cost per pair")
# Leave the free-energy prefactor independent of the linear work scale.
k=s.symbols('kappa',positive=True)
bk=x/(k+x)
Ek=x**2/2-x+k*s.log(1+x/k)
assert s.simplify(k*W.diff(b).subs(b,bk)-x)==0
assert s.simplify((x*x/2-x*b+k*W).subs(b,bk)-Ek)==0
assert s.simplify(Ek.diff(x)-(x-bk))==0
assert s.limit(Ek.diff(x)/x,x,0).equals(1-1/k)
assert s.simplify(energy.diff(x,2)/(energy.diff(x)/x)-(2-root))==0
print("Small-field linear coefficient:",s.factor(s.limit(Ek.diff(x)/x,x,0)))
print("All statistical and energy checks passed")
