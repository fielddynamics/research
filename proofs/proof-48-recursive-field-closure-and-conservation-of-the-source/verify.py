"""Exact checks for Proof 48. No numerical discretization of the PDE is assumed."""
from itertools import product
import sympy as s

count = 0


def check(label, condition):
    global count
    if not condition:
        raise AssertionError(label)
    count += 1
    print(f"{count:02d}  PASS  {label}")


def same(label, left, right=0):
    check(label, s.simplify(left - right) == 0)


def E(x):
    return x**2 / 2 - x + s.log(1+x)


def constitutive():
    s0, x, y, a, g = s.symbols("s x y a G", positive=True)
    mu = x/(1+x)
    same("radial law", E(x).diff(x), x*mu)
    same("longitudinal stiffness", E(x).diff(x, 2), 1-1/(1+x)**2)
    same("transverse stiffness", E(x).diff(x)/x, mu)
    same("square lower bound", E(x)-x**2/4+1, (x-2)**2/4+s.log(1+x))
    same("upper bound remainder", x**2/2-E(x), x-s.log(1+x))
    same("strict increase factor", x**2/(1+x)-y**2/(1+y),
         (x-y)*(x+y+x*y)/((1+x)*(1+y)))
    same("weak field limit", s.limit(E(x)/x**3, x, 0), s.Rational(1, 3))
    same("large gradient limit", s.limit(E(x)/x**2, x, s.oo), s.Rational(1, 2))
    psi = a**2/(4*s.pi*g)*E(s0/a)
    same("dimensional work derivative", psi.diff(s0), s0**2/(a+s0)/(4*s.pi*g))


def continuum():
    # Box [0,3] x [0,1]^2. Set a0 = 4 pi G = 1, prescribe the full trace.
    x = s.Symbol("x", nonnegative=True)
    c = s.Symbol("c", real=True)
    phi = x + x**2/2
    p = phi.diff(x)
    J = p**2/(1+p)
    rho = 1 - 1/(2+x)**2
    same("Euler-Lagrange sign", J.diff(x), rho)
    same("translated gradient", (phi+c).diff(x), p)
    z = x*(3-x)
    same("zero endpoint test in one dimension",
         s.integrate(J*z.diff(x)+rho*z, (x, 0, 3)))
    work = J*phi.diff(x)+rho*phi
    same("boundary work on the three-dimensional box",
         s.integrate(work, (x, 0, 3)), (J*phi).subs(x, 3)-(J*phi).subs(x, 0))
    masses, energies = [], []
    for i in range(3):
        m = s.integrate(rho, (x, i, i+1))
        same(f"slab {i} signed outward flux", J.subs(x, i+1)-J.subs(x, i), m)
        masses.append(m)
        energies.append(s.integrate(E(p)+rho*phi, (x, i, i+1)))
    same("total box source", sum(masses), s.Rational(27, 10))
    same("glued energies", sum(energies), s.integrate(E(p)+rho*phi, (x, 0, 3)))
    same("shift by an arbitrary constant",
         s.integrate(E(p)+rho*(phi+c), (x, 0, 3))-sum(energies), c*sum(masses))
    check("double ownership would change the source", sum(masses)+masses[1] != sum(masses))


def constrained_example():
    # Finite witness of compatible traces. The relation intentionally omits
    # some pairs, including the unconstrained optimum. External data translate
    # together with BOTH internal trace coordinates.
    grid = tuple(s.Integer(i) for i in range(-3, 4))
    pairs = [(x,y) for x,y in product(grid, repeat=2) if abs(x-y) == 1 and abs(x) <= 2]
    def cost(x, y, c):
        return (x-c)**2 + (x-y)**2 + (y-c)**2 + x - y + 3*c
    def minimize(c):
        values = {(x+c, y+c): cost(x+c, y+c, c) for x,y in pairs}
        hs = {h for h,j in values}
        js = {j for h,j in values}
        left = min(min(v for (h,j),v in values.items() if h == k) for k in hs)
        right = min(min(v for (h,j),v in values.items() if j == k) for k in js)
        joint = min(values.values())
        check(f"two orders at shift {c}", left == joint == right)
        return joint
    base = minimize(0)
    same("compatible minimum", base, 1)
    check("dropping compatibility changes the result",
          min(cost(x,y,0) for x,y in product(grid, repeat=2)) < base)
    for c in (s.Rational(1, 3), -2, 10):
        same(f"translated minimum at shift {c}", minimize(c) - base, 3*c)


if __name__ == "__main__":
    constitutive()
    continuum()
    constrained_example()
    print(f"All {count} checks passed.")
