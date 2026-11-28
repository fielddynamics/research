"""Verify Maxwell's equations as one equation on the cube's eight corners.

The cube's corners s in {+1,-1}^3 carry the basis of Cl(3,0) (research/coupling-algebra):
corner s <-> blade e_S, S = {i : s_i = -1}, so (+,+,+) is the scalar 1. TetA is the parity
class xyz = +1 (the rows of A in the proofs), TetB the class xyz = -1.
Each check prints PASS or FAIL; the script exits non-zero on any failure.
"""
import itertools, sys
import numpy as np
import sympy as sp

checks = []
def check(name, ok):
    checks.append((name, bool(ok))); print(('PASS ' if ok else 'FAIL ') + name)

# --- Cl(3,0) on bitmasks -----------------------------------------------------
def reorder_sign(a, b):
    s, a = 0, a >> 1
    while a:
        s += bin(a & b).count('1'); a >>= 1
    return -1 if s & 1 else 1
def mul(A, B):
    out = {}
    for a, x in A.items():
        for b, y in B.items():
            out[a ^ b] = out.get(a ^ b, 0) + reorder_sign(a, b) * x * y
    return clean(out)
def clean(M):
    return {k: sp.expand(v) for k, v in M.items() if sp.expand(v) != 0}
def add(*Ms):
    out = {}
    for M in Ms:
        for k, v in M.items(): out[k] = out.get(k, 0) + v
    return clean(out)
def scale(M, c): return clean({k: c * v for k, v in M.items()})
grade = lambda k: bin(k).count('1')
I = {7: 1}
NAME = {0: '1', 1: 'e1', 2: 'e2', 4: 'e3', 3: 'e12', 5: 'e13', 6: 'e23', 7: 'I'}

corners = list(itertools.product([1, -1], repeat=3))
def blade_of(s, scalar_corner=(1, 1, 1)):
    return sum(1 << i for i in range(3) if s[i] != scalar_corner[i])
chamber = lambda s: 'TetA' if s[0] * s[1] * s[2] == 1 else 'TetB'

# 1. The corners carry the algebra; grade is distance from the scalar corner; Walsh grades 1,3,3,1
blades = [blade_of(s) for s in corners]
check('1a the eight corners carry the eight blades of Cl(3,0), once each', sorted(blades) == list(range(8)))
check('1b a blade\'s grade is its corner\'s distance from the scalar corner', all(grade(blade_of(s)) == sum(si == -1 for si in s) for s in corners))
check('1c grades split the corners 1 + 3 + 3 + 1', [sum(grade(b) == g for b in blades) for g in range(4)] == [1, 3, 3, 1])
check('1d e_i e_i = 1 and e_i e_j = -e_j e_i: the algebra is Cl(3,0)',
      all(mul({1 << i: 1}, {1 << i: 1}) == {0: 1} for i in range(3)) and
      all(add(mul({1 << i: 1}, {1 << j: 1}), mul({1 << j: 1}, {1 << i: 1})) == {} for i in range(3) for j in range(3) if i != j))
check('1e I = e1e2e3 squares to -1 and commutes with everything', mul(I, I) == {0: -1} and all(mul(I, {k: 1}) == mul({k: 1}, I) for k in range(8)))

# 2. TetA holds the even blades, TetB the odd ones (convention: (+,+,+) is 1)
check('2a TetA corners carry 1, e12, e13, e23 (even); TetB carry e1, e2, e3, I (odd)',
      all((grade(blade_of(s)) % 2 == 0) == (chamber(s) == 'TetA') for s in corners))
other = (-1, -1, -1)
check('2b with (-,-,-) as 1 the labels swap: TetA odd, TetB even (coupling-algebra section 5)',
      all((grade(blade_of(s, other)) % 2 == 1) == (chamber(s) == 'TetA') for s in corners))

# 3. Maxwell's equations as one equation, split by grade
t, x, y, z = sp.symbols('t x y z'); X = (x, y, z)
f = lambda n: sp.Function(n)(t, x, y, z)
E = [f('E_x'), f('E_y'), f('E_z')]; B = [f('B_x'), f('B_y'), f('B_z')]
rho = f('rho'); Jv = [f('J_x'), f('J_y'), f('J_z')]
vec = lambda v: clean({1: v[0], 2: v[1], 4: v[2]})
F = add(vec(E), mul(I, vec(B)))                                  # F = E + I B
J = add({0: rho}, scale(vec(Jv), -1))                            # J = rho - J
d = lambda M, v: clean({k: sp.diff(c, v) for k, c in M.items()})
nabla = lambda M: add(*[mul({1 << i: 1}, d(M, X[i])) for i in range(3)])
R = add(d(F, t), nabla(F), scale(J, -1))                         # (d_t + nabla) F - J
part = lambda M, g: {k: v for k, v in M.items() if grade(k) == g}
divE = sum(sp.diff(E[i], X[i]) for i in range(3)); divB = sum(sp.diff(B[i], X[i]) for i in range(3))
curl = lambda v: [sp.diff(v[2], y) - sp.diff(v[1], z), sp.diff(v[0], z) - sp.diff(v[2], x), sp.diff(v[1], x) - sp.diff(v[0], y)]
check('3a F = E + I B sits on grades 1 and 2: six corners, three per tetrahedron', sorted({grade(k) for k in F}) == [1, 2])
check('3b grade 0 (1 corner) is Gauss\'s law: div E = rho', part(R, 0) == clean({0: divE - rho}))
amp = [-(curl(B)[i] - sp.diff(E[i], t) - Jv[i]) for i in range(3)]
check('3c grade 1 (3 corners) is Ampere-Maxwell: curl B - d_t E = J', part(R, 1) == vec(amp))
far = mul(I, vec([curl(E)[i] + sp.diff(B[i], t) for i in range(3)]))
check('3d grade 2 (3 corners) is Faraday: curl E + d_t B = 0', part(R, 2) == far)
check('3e grade 3 (1 corner) is the absence of magnetic charge: div B = 0', part(R, 3) == clean({7: divB}))

# 4. The derivative steps along cube edges, and every cube edge joins TetA to TetB
edge_ok = all(chamber(s) != chamber(tuple(-si if j == i else si for j, si in enumerate(s)))
              for s in corners for i in range(3))
check('4a a cube edge (one sign flipped) always joins a TetA corner to a TetB corner', edge_ok)
check('4b multiplying by e_i moves a blade to the corner one edge away', all(
    list(mul({1 << i: 1}, {blade_of(s): 1}).keys())[0] == blade_of(tuple(-si if j == i else si for j, si in enumerate(s)))
    for s in corners for i in range(3)))

# 5. The antipodal map: spatial parity, the exchange of TetA and TetB, the pseudoscalar, EM duality
check('5a the antipodal map s -> -s exchanges TetA and TetB (three is odd)', all(chamber(s) != chamber(tuple(-si for si in s)) for s in corners))
check('5b on the blades it is multiplication by I, up to sign: grade k -> 3 - k (Hodge dual)',
      all(set(mul(I, {blade_of(s): 1})) == {blade_of(tuple(-si for si in s))} for s in corners))
IF = mul(I, F)
check('5c duality F -> I F sends E to the B corners and B to the E corners: E -> I E, B -> -E',
      IF == add(mul(I, vec(E)), scale(vec(B), -1)))
Fvac = F
dual_ok = mul(I, add(d(Fvac, t), nabla(Fvac))) == add(d(IF, t), nabla(IF))
check('5d the source-free equation is unchanged by duality (I commutes with d_t + nabla)', dual_ok)
Jdual = mul(I, J)
check('5e duality sends the electric sources (grades 0, 1) to magnetic ones (grades 3, 2)',
      sorted({grade(k) for k in Jdual}) == [2, 3])

# 6. The invariants sit on the scalar corner and its antipode
F2 = mul(F, F)
EE = sum(e * e for e in E); BB = sum(b * b for b in B); EB = sum(E[i] * B[i] for i in range(3))
check('6a F^2 = (E^2 - B^2) + 2 I (E.B): only the 1 corner and the I corner', F2 == clean({0: EE - BB, 7: 2 * EB}))

# 7. Light: a plane wave is null, F^2 = 0, and solves the source-free equation
k = sp.symbols('k', positive=True)
phase = sp.cos(k * (z - t))
Fw = add(vec([phase, 0, 0]), mul(I, vec([0, phase, 0])))       # E along x, B along y, moving along z
check('7a a plane wave along z with E along x, B along y solves (d_t + nabla) F = 0', add(d(Fw, t), nabla(Fw)) == {})
check('7b the plane wave is null: F^2 = 0 (E^2 = B^2 and E.B = 0)', mul(Fw, Fw) == {})

bad = [n for n, ok in checks if not ok]
print(f'\n{len(checks) - len(bad)}/{len(checks)} checks pass')
sys.exit(1 if bad else 0)
