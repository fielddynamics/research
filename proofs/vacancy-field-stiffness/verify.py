"""Run with python3 verify.py. All computations are exact."""
import sympy as s

checks = []


def check(name, ok):
    if not ok:
        raise AssertionError('FAIL ' + name)
    checks.append(name)
    print('PASS', name)


x, y, g, a, r, m, G, t = s.symbols('x y g a r M G t', positive=True)
b = s.symbols('b', real=True)
mu = x/(1+x)
W = -b-s.log(1-b)
H = x*x/2-x*b+W
E = x*x/2-x+s.log(1+x)
F = y-2*s.sqrt(y)+2*s.log(1+s.sqrt(y))
check('cost at zero', W.subs(b,0) == 0)
check('cost slope', s.cancel(W.diff(b)-b/(1-b)) == 0)
check('cost curvature', s.cancel(W.diff(b,2)-(1-b)**-2) == 0)
check('capacity wall', s.limit(W,b,1,dir='-') == s.oo)
check('stationarity', s.simplify(H.diff(b).subs(b,mu)) == 0)
check('minimum', s.simplify(H.subs(b,mu)-E) == 0)
check('normalization', s.simplify(F.subs(y,x*x)-2*E) == 0)
check('flux', s.cancel(E.diff(x)-x*mu) == 0)
check('AQUAL derivative', s.simplify(F.diff(y)-mu.subs(x,s.sqrt(y))) == 0)
check('right derivative', s.limit(F/y,y,0,dir='+') == 0)
check('weak coefficient', s.limit(E/x**3,x,0) == s.Rational(1,3))
check('remainder', s.cancel((x**3/3-E).diff(x)-x**3/(1+x)) == 0)
check('strong coefficient', s.limit(E/x**2,x,s.oo) == s.Rational(1,2))
u = s.Matrix(s.symbols('u:3', real=True))
length = s.sqrt(u.dot(u))
p = u/(1+length)
axis = dict(zip(u,[x,0,0]))
A = p.jacobian(u).subs(axis)
B = (u-p).jacobian(u).subs(axis)
check('internal derivative', (A-s.diag((1+x)**-2,(1+x)**-1,(1+x)**-1)).applyfunc(s.cancel).is_zero_matrix)
check('flux derivative', (B-s.diag(x*(2+x)/(1+x)**2,mu,mu)).applyfunc(s.cancel).is_zero_matrix)
check('complement', A+B == s.eye(3))
check('zero stiffness', B.applyfunc(lambda e:s.limit(e,x,0)).is_zero_matrix)
check('nonaxial Hessian', s.hessian(E.subs(x,length),list(u)).subs(dict(zip(u,[1,2,2]))) == (u-p).jacobian(u).subs(dict(zip(u,[1,2,2]))))
check('scale cancellation', s.simplify(t**3*(x/t)**3-x**3) == 0)
h = G*m/r**2
root = (h+s.sqrt(h**2+4*a*h))/2
check('spherical flux', s.simplify(r**2*root**2/(a+root)-G*m) == 0)
check('finite radius', s.simplify((r*root)**2-G*m*(a+root)) == 0)
check('velocity limit', s.limit((r*root)**2,r,s.oo) == G*m*a)
check('alternative weak slope', s.limit(1/s.sqrt(1+x*x),x,0) == 1)
print(len(checks), 'checks passed')
