"""Independent symbolic audit of the acceleration calibration. Run with assertions."""
from sympy import (Matrix, Rational, Symbol, diag, diff, eye, factor,
                   simplify, sqrt, symbols, zeros)
from port import D, SB, U, local_series

if not __debug__:
    raise RuntimeError("Enable Python assertions")

g, g0, length, gain, t = symbols("g a0 ell c t", positive=True)
x = g/g0
# Accelerations enter only here. Sample an affine potential on an
# equilateral triple of side length ell in a plane.
positions = length*Matrix([[1,0],[0,0],[Rational(1,2),sqrt(3)/2]])
gradient_to_waves = Matrix.vstack(SB[0,:],eye(6)[0,:])*D*positions
H = gradient_to_waves/length
assert H == Matrix([[Rational(1,2),sqrt(3)/2],[1,0]])
assert H.det() != 0
print("gradient to incident/outgoing, up to common factor",H)

def odds(v):
    a,b = H*v
    return factor(a**2/b**2)

u,v = symbols("u v",real=True)
assert simplify(odds(g*Matrix([u,v])) - odds(Matrix([u,v]))) == 0
for direction,expected in [(Matrix([1,0]),Rational(1,4)),
                            (Matrix([Rational(1,2),sqrt(3)/2]),4),
                            (Matrix([sqrt(3)/2,Rational(-1,2)]),0)]:
    assert direction.dot(direction)==1 and odds(g*direction)==expected
    print("fixed g, unit direction",list(direction),"power ratio",expected)
assert (H*Matrix([0,1]))[1]==0 and (H*Matrix([0,1]))[0]!=0
# Any prescribed finite positive odds at any g, by changing direction alone.
d = H.inv()*Matrix([sqrt(t),1])
grad = g*d/sqrt(d.dot(d))
assert simplify(grad.dot(grad)-g**2)==0 and simplify(odds(grad)-t)==0
print("Arbitrary positive ratio at fixed gradient magnitude verified")

# No detector can rely on a net full-cycle flux for these prepared states.
for j in range(6):
    T = eye(6)[j,:]
    def integrated(L):
        return sum((Z.T*Z for Z in [L*U**n*D for n in range(3)]),zeros(3))
    incoming, outgoing = integrated(T*SB), integrated(T)
    assert incoming==outgoing==D.T*D/2
print("Cycle energies equal at all six sites, each Gram matrix is D.T D / 2")
assert local_series(samples=3)==[(0,-1),(-1,1),(1,0)]
# At fixed phase a family of preparations implements arbitrary odds functions.
for n in (1,2):
    y = D*Matrix([1,0,x**Rational(n,2)])
    ratio = simplify((SB*y)[0]**2/y[0]**2)
    assert ratio==x**n and ratio.subs(g,g0)==1
    mu = ratio/(1+ratio)
    assert simplify(mu + mu.subs(g,g0**2/g) - 1)==0
    print("n",n,"share at twice a0",mu.subs(g,2*g0),
          "d(mu) / d(log g) at balance", simplify(g*diff(mu,g)).subs(g,g0))

# Independent, additive, zero-mean signal increments, one fixed reference.
# K_in and K_ref are the boundary covariance shapes of the two ideal drives.
va = D*Matrix([0,0,1])
vb = D*Matrix([1,0,0])
K_in, K_ref = va*va.T, vb*vb.T
R = Matrix.vstack(SB[0,:],eye(6)[0,:])
assert R*K_in*R.T==diag(1,0) and R*K_ref*R.T==diag(0,1)
V0 = Symbol('V0',positive=True)
star = V0/gain
C = gain*g*K_in + V0*K_ref
for n in range(3):
    power = (R*U**n*C*(U**n).T*R.T).diagonal()
    ratio = factor(power[0]/power[1])
    assert simplify(ratio-[g/star,1,star/g][n])==0
    print("Conditional ensemble, step",n,"ratio",ratio,
          "signed response",factor(13+8*power[0]/sum(power)))
# A fixed gate that leaks power from both arms yields fractional-linear odds.
a,b,c,d = symbols("a b c d",nonnegative=True)
coeffs = ((a*t+b)-t*(c*t+d)).as_poly(t).all_coeffs()
assert coeffs==[-c,a-d,b]
print("Required coefficients for linear odds",coeffs)
print("Acceleration audit passed")
