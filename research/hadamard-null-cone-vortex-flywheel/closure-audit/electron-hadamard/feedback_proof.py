"""Exact linear stability certificate for reciprocal.py.

Use rational arithmetic, including polynomial signs over two rectangles.
No scan over phases or gains is used to decide the theorem.
"""
from functools import lru_cache
from math import comb
import sympy as s
from reciprocal import H, frame

x, r, w, a, b, v = s.symbols('x r w a b v')
Q = s.Rational
# x = -v^2 where v is a growth exponent, r = cos(local phase),
# w = effective vertex gain / sqrt(6).
P = (x**4-(42-4*r*w)*x**3+(441-84*r*w+(2+4*r**2)*w**2)*x**2
     -(1232-144*r*w+(-18+4*r**2)*w**2)*x+1024)
F = (x**4-(18-4*r*w)*x**3+(105-44*r*w-4*(1-r**2)*w**2)*x**2
     -(200-104*r*w+(-40+20*r**2)*w**2)*x+16+32*r*w+(-48+16*r**2)*w**2)
P_POINTS = (0,Q(187,100),3,14,34)
F_POINTS = (0,1,5,7,10)
LOW = Q(4535,100000)
HIGH = Q(82,100)
SMALL = Q(31,1000)


def real_block(k):
    """sqrt(3) times the block in coordinates dq + i sqrt(3) dp.

    a = w cos(phi), b = w sin(phi)/sqrt(3). Multiplying the rate by
    sqrt(3) eliminates all irrational entries before taking the polynomial.
    """
    u = frame(k)
    h = s.Matrix(u.T@H@u)/4
    re, im = s.zeros(9), s.zeros(9)
    for j in (0,4):
        for i,(c,d) in enumerate([(1,0),(-Q(1,2),Q(1,2)),(-Q(1,2),-Q(1,2))],1):
            re[j,j+i] = a*c-3*b*d
            im[j,j+i] = b*c+a*d  # imaginary part divided by sqrt(3)
    return (3*im.T).row_join(3*h).col_join((-h-re-re.T).row_join(-3*im))


@lru_cache(None)
def recovered(k):
    poly = real_block(k).charpoly(v).as_expr()
    return s.expand(poly.subs(v,s.sqrt(3)*v)/3**9)


def expected(k):
    w2 = a**2+3*b**2
    if k == 0:
        return (v**4*(v**2+1)*(v**2+4)*(v**4+13*v**2+36-18*w2)
                *(v**6+58*v**4+409*v**2+576))
    # r*w receives the real component of the appropriate spoke.
    t = [None,a,(-a-3*b)/2,(-a+3*b)/2][k]
    def local(poly):
        return s.cancel(poly.subs({x:-v**2, r:t/w})).subs(w**2,w2)
    return v**2*local(P)*local(F)


def positive_rectangle(poly, wrange, rrange):
    """Positive coefficients after mapping each closed interval to [0,infinity].

    Denominators cleared. Requiring every coefficient strictly positive
    handles both endpoints as well as the interior.
    """
    f = s.Poly(poly,w,r)
    n,m = f.degree_list()
    def transform(deg, bounds):
        lo,hi = bounds
        # Column i contains coeffs of (lo+hi*z)^i (1+z)^(deg-i).
        return s.Matrix(deg+1,deg+1,lambda j,i:
            sum(comb(i,k)*lo**(i-k)*hi**k*comb(deg-i,j-k)
                for k in range(max(0,j-deg+i),min(i,j)+1)))
    coeff = s.zeros(n+1,m+1)
    for ij,value in f.terms():
        coeff[ij] = value
    mapped = transform(n,wrange)*coeff*transform(m,rrange).T
    return all(val>0 for val in mapped)


def certify():
    for k in range(4):
        yield f'Walsh sector {k}, exact characteristic polynomial', s.expand(recovered(k)-expected(k))==0
        yield f'Walsh sector {k}, generic rank bound', real_block(k).to_DM().rank()==(14 if k==0 else 16)
    yield 'large interval contains all n=0,1,2', (6*(9*LOW)**2<1 and 6*HIGH**2>4)
    yield 'small interval contains all n>=3', 6*(27*SMALL)**2>4
    yield 'unstable quartic has negative discriminant', positive_rectangle(
        -s.discriminant(P,x), (LOW,HIGH), (Q(1,2),1))
    for f,points,name in [(P,P_POINTS,'P'),(F,F_POINTS,'F')]:
        for i,t in enumerate(points):
            yield f'{name} sign at {t}', positive_rectangle(
                (-1)**i*f.subs(x,t), (0,SMALL), (-1,1))
    for f,t,sign in [(P,1,1),(P,10,1),(F,3,-1)]:
        yield f'separate quartic roots at {t}', positive_rectangle(
            sign*f.subs(x,t), (0,SMALL), (-1,1))
    cubic = s.Poly(x**3-58*x**2+409*x-576,x)
    for lo,hi in ((1,2),(5,7),(49,51)):
        yield f'scalar cubic root in ({lo},{hi})', cubic.count_roots(lo,hi)==1
    for t, sign, lam in [(2,1,2),(4,-1,1),(9,-1,1),(11,1,2)]:
        yield f'scalar quadratic sign at {t}', sign*(t*t-13*t+36-3*lam**2)>0


if __name__ == '__main__':
    for label, test in certify():
        if not test:
            raise ArithmeticError(label)
        print('PASS',label)
