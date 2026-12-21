"""Proof 47. Run with Python 3 and SymPy. All arithmetic is exact."""
import sympy as sp


def verify():
    count = 0

    def check(label, condition):
        nonlocal count
        if not condition:
            raise AssertionError(label)
        count += 1
        print(f"{count:02d} PASS  {label}")

    K = sp.Matrix([[21, 2, 2, 2], [6, 11, 5, 5],
                   [6, 5, 11, 5], [6, 5, 5, 11]]) / 27
    a = sp.Matrix([3, 1, 1, 1]) / 6
    D = sp.diag(*a)
    e = sp.ones(4, 1)
    r = sp.Matrix([1, -1, -1, -1])
    p = sp.Matrix([0, 1, -1, 0])
    q = sp.Matrix([0, 1, 1, -2])
    U = sp.Matrix.hstack(e, r, p, q)
    check("normalized positive weights", a.dot(e) == 1 and min(a) > 0)
    check("positive stochastic transfer", min(K) > 0 and K*e == e)
    check("stationary angular measure", K.T*a == a)
    check("reciprocity", D*K == K.T*D)
    check("orthogonal basis", U.T*D*U == sp.diag(1, 1, sp.Rational(1, 3), 1))
    check("weighted modes", K*U == U*sp.diag(9, 5, 2, 2)/9)
    check("universal product matrix", D.inv()*a*a.T == e*a.T)
    check("product collapses contrasts", (e*a.T).rank() == 1 and (e*a.T)*U == e*sp.Matrix([[1, 0, 0, 0]]))

    def S(u, v):
        return v.dot(D*K*u)

    def norm2(u):
        return u.dot(D*u)

    u = sp.Matrix(sp.symbols("u0:4"))
    v = sp.Matrix(sp.symbols("v0:4"))
    uc, vc = u - a.dot(u)*e, v - a.dot(v)*e
    check("exchange", sp.expand(S(u, v) - S(v, u)) == 0)
    check("residual decomposition", sp.expand(S(u, v) - a.dot(u)*a.dot(v) - S(uc, vc)) == 0)
    residual = S(u, u) - a.dot(u)**2
    d = u[0] - a.dot(u)
    w = uc - d*r
    check("lateral component", w[0] == 0 and sp.expand(sum(w)) == 0)
    check("lower gap identity", sp.expand(9*residual - 2*norm2(uc) - 3*d**2) == 0)
    check("upper gap identity", sp.expand(5*norm2(uc) - 9*residual - 3*norm2(w)) == 0)
    for mode, gain in [(p, 2), (r, 5)]:
        z = e/2 + mode/4
        check(f"sharpness at {gain}/9", 9*(S(z, z)-a.dot(z)**2) == gain*norm2(mode/4))
    A, B = e/2+r/4, e/2-r/4
    check("same means", a.dot(A) == a.dot(B) == a.dot(e/2))
    check("flat share", 144*S(e/2, e/2) == 36)
    check("aligned share", 144*S(A, A) == 41)
    check("opposed share", 144*S(A, B) == 31)
    x, t = sp.symbols("x t", nonnegative=True)

    def f(z):
        return 1/(1+x*z)

    def vanishes(z):
        return sp.simplify(z) == 0

    root = 2/(1+sp.sqrt(1+4*x))
    g = f(f(t))
    check("fixed point", vanishes(f(root) - root))
    check("second iterate displacement", vanishes(g-t-(1-t-x*t**2)/(1+x+x*t)))
    check("second iterate slope", vanishes(g.diff(t)-x**2/(1+x+x*t)**2))
    check("uniform rate below one", sp.cancel(1-(x/(1+x))**2).is_positive is True)
    check("zero drive", root.subs(x, 0) == 1)
    check("unit drive", vanishes(1-root.subs(x, 1)-(3-sp.sqrt(5))/2))
    check("local scalar slope", vanishes(f(t).diff(t).subs(t, root) + 1-root))

    zeros = sp.zeros(4)
    for name, M in [("port", K), ("identity", sp.eye(4))]:
        P = zeros.row_join(M).col_join(M.row_join(zeros))
        for drive in [0, sp.Rational(1, 10), 1, 100]:
            step = lambda z: 1/(1+drive*z)
            z = sp.Matrix([0, 2, 0, 1, 1, 1, 0, 0])
            lo, hi = min(z), max(z)
            trapped = True
            for _ in range(6):
                lo, hi = step(hi), step(lo)
                z = (P*z).applyfunc(step)
                trapped &= bool(lo <= min(z) <= max(z) <= hi)
            check(f"{name} envelope, x={drive}, 6 steps", trapped)
    full = zeros.row_join(K).col_join(K.row_join(zeros))
    state = u.col_join(v)
    jac = (full*state).applyfunc(f).jacobian(state)
    J = jac.subs(dict.fromkeys(state, t))
    check("uniform Jacobian", J == f(t).diff(t)*full)
    for mode, gain in zip(U.columnspace(), [9, 5, 2, 2]):
        for sign in [1, -1]:
            h = mode.col_join(sign*mode)
            check(f"chamber sign {sign}, mode {list(mode)}", full*h == sign*gain*h/9)

    check("local balance to mean", sp.expand(
        a.dot(e-v-x*sp.diag(*v)*K*u) - (1-a.dot(v)-x*S(u, v))) == 0)
    check("equilibrium residual vanishes", vanishes(S(root*e, root*e)-root**2))
    check("squared vacancy law", vanishes(1-root-x*S(root*e, root*e)))
    print(f"All {count} checks passed.")


if __name__ == "__main__":
    verify()
