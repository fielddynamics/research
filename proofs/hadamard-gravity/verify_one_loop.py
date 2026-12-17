"""Check Proof 35, section 7. No physical loop coefficient is inferred."""
from math import pi
from sympy import diff, symbols

a, b, d = symbols("a b d")
strength = (1 + a*d)**2 / (1 + b*d)
assert diff(strength, d).subs(d, 0) == 2*a - b
assert strength.subs({a: 1, b: 0}).expand().coeff(d) == 2

# 2022 CODATA central values in SI. The measured G enters only the comparison.
alpha = 1 / 137.035999177
mass = 9.1093837139e-31
hbar = 6.62607015e-34 / (2*pi)
tree = (17/13) * alpha**21 * hbar * 299792458 / mass**2
delta = alpha / (2*pi)
trial = tree * (1 + delta)
measured, uncertainty = 6.67430e-11, 0.00015e-11
assert round(tree * 1e11, 8) == 6.66647654
assert round(measured / tree - 1, 8) == 0.00117355
assert round(delta, 8) == 0.00116141
assert round(trial * 1e11, 8) == 6.67421905
assert round((1 - trial / measured) * 1e6, 2) == 12.13
assert round((measured - trial) / uncertainty, 2) == 0.54
print("Section 7 checked. A unit coefficient is an additional hypothesis.")
