"""Run with python3 verify.py. All computations are exact."""
import sympy as s

checks = []


def check(name, ok):
    if not ok:
        raise AssertionError('FAIL ' + name)
    checks.append(name)
    print('PASS', name)


x = s.symbols('x', positive=True)
b = s.symbols('b', real=True)
v = 1-b
S = s.sqrt(1+4*x)
open_cost = -b-s.log(v)
bound_cost = b/v+s.log(v)
bound = 4*x/(1+S)**2
for m, z, W in [(1,x/(1+x),open_cost),(2,bound,bound_cost)]:
    tag = str(m) + ' '
    f = b/v**m
    check(tag+'balance', s.simplify(z-x*(1-z)**m) == 0)
    check(tag+'zero', z.subs(x,0) == 0)
    check(tag+'half', s.simplify(z.subs(x,2**(m-1))) == s.S.Half)
    check(tag+'cost normalization', W.subs(b,0) == 0)
    check(tag+'conjugacy', s.simplify(W.diff(b)-f) == 0)
    check(tag+'curvature', s.simplify(W.diff(b,2)-(1+(m-1)*b)/v**(m+1)) == 0)
    check(tag+'wall', s.limit(W,b,1,dir='-') == s.oo)
    check(tag+'inverse slope', s.simplify(z.diff(x)*f.diff(b).subs(b,z)-1) == 0)
    check(tag+'log slope', s.simplify(f/f.diff(b)-b*v/(1+(m-1)*b)) == 0)
    check(tag+'weak', z.series(x,0,3).removeO().expand() == x-m*x*x)
    check(tag+'strong', s.limit(x**s.Rational(1,m)*(1-z),x,s.oo) == 1)
    B = x*v**m
    check(tag+'update slope', s.simplify(B.diff(b).subs(x,f)+m*b/v) == 0)
    check(tag+'threshold', f.subs(b,s.Rational(1,m+1)) == s.Rational((m+1)**(m-1),m**m))
check('root equivalence', s.simplify(bound-(2*x+1-S)/(2*x)) == 0)
check('unit response', s.simplify(bound.subs(x,1)-((3-s.sqrt(5))/2)) == 0)
check('cost difference', s.simplify((bound_cost-open_cost).diff(b)-b*b/v**2) == 0)
alt = open_cost-x*(b-b*b/2)
check('alternative equilibrium', s.simplify(alt.diff(b).subs(x,b/v**2)) == 0)
check('different marginal work', s.simplify(alt.diff(x)+b-b*b/2) == 0)
D = x*v/(1+x*v)
check('alternative iteration', s.simplify(D.subs(x,b/v**2)-b) == 0)
check('alternative slope', s.simplify(D.diff(b).subs(x,b/v**2)+b) == 0)
q = s.symbols('q', nonnegative=True)
K = q**2/2+q**3/3
check('B1 cost slope', K.diff(q) == q+q**2)
check('B1 inverse', s.simplify((b/v**2).subs(b,q/(1+q))-K.diff(q)) == 0)
check('B1 flux', s.expand(K.diff(q)-q) == q**2)
check('flux difference', s.simplify(b/v-b-b**2/v) == 0)


def zero(expr):
    return s.simplify(expr) == 0


# Proof 44. Parametrise by the odds, avoiding any square-root branch choice.
q = s.symbols('q', positive=True)
b = q/(1+q)
drive = q*(1+q)
W = q-s.log(1+q)
K = q**2/2+q**3/3
A = drive**2/2-drive*b+W
B = drive**2/2-drive*q+K
def slope(expr):
    return s.cancel(expr.diff(q)/drive.diff(q))

check("occupancy work flux", zero(slope(A)-(drive-b)))
check("correction work flux", zero(slope(B)-drive*b))
check("relative flux bias", zero(slope(A)/slope(B)-(1+1/(1+q))))
check("different weak coefficients", [s.limit(slope(f)/drive**2,q,0) for f in [A,B]]==[2,1])
# A drive-only term can reverse the claimed ordering of absolute minima.
check("drive-only offset at x=2", s.simplify((2-1-s.log(2)-2)-(2-2+s.log(3))) < 0)
t = s.symbols('t', real=True)
update = lambda z: 1/(1+x*z)
check("global two-step derivative",zero(s.diff(update(update(t)),t)-x**2/(1+x+x*t)**2))
e = s.symbols('e', real=True)
Bcrit = lambda z:s.Rational(3,4)*(1-z)**2
third=s.Rational(1,3)
check("neutral slope, attracting second iterate",zero(Bcrit(Bcrit(third+e))-third-e+9*e**3/8-27*e**4/64))

# Recover the selected work variable from the prescribed conjugate flux.
check("work selector", zero(drive-drive*b-q))
check("unique correction primitive", zero(K.diff(q)-drive))
check("half occupancy slopes", [slope(f).subs(q,1) for f in [A,B]] == [s.Rational(3,2),1])
check("two-step bound below one", zero(1-x**2/(1+x)**2-(1+2*x)/(1+x)**2))
vstar = 1/(1+q)
err = lambda z: (z-vstar)/(1+q*z)
def recover(e):
    return (vstar+e)/(1-q*e)
check("exact error multiplier", zero(err(update(t).subs(x,drive))+b*err(t)))
check("inverse error map", zero(recover(err(t))-t))
check("zero drive", update(t).subs(x,0) == 1)
check("unit vacancy orbit", [s.simplify(update(z).subs(x,1)) for z in
    [1,s.S.Half,s.Rational(2,3),s.Rational(3,5)]] ==
    [s.S.Half,s.Rational(2,3),s.Rational(3,5),s.Rational(5,8)])
print(len(checks), 'checks passed')
