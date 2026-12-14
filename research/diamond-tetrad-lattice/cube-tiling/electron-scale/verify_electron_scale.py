"""Electron-scale cube: exact checks for README.md in this folder (research, not a proof).

Mathematical cube {±1}^3, centre the Field Origin. TetA = vertices with xyz = +1, TetB = xyz = -1.
Lengths are checked exactly as squared lengths (Fractions); the physical values use CODATA 2018.
Definition checked here (a premise, not derived): r_e is the Field-Origin-to-vertex distance, so the
scale factor is lambda = r_e / sqrt(3).
Run: python3 verify_electron_scale.py
"""
import itertools
import math
from fractions import Fraction as Fr

ok = []
def check(m, c):
    ok.append(bool(c))
    print(("PASS " if c else "FAIL ") + m)

def d2(a, b):
    return sum((Fr(x) - Fr(y)) ** 2 for x, y in zip(a, b))

O = (0, 0, 0)
corners = list(itertools.product((1, -1), repeat=3))
TetA = [v for v in corners if v[0] * v[1] * v[2] == 1]
TetB = [v for v in corners if v[0] * v[1] * v[2] == -1]

# 1. the two tetrahedra
check("1a. TetA and TetB are parity images of each other",
      sorted(tuple(-x for x in v) for v in TetA) == sorted(TetB))
check("1b. tetrahedron edge^2 = 8 (edge 2*sqrt2), every pair, both tetrahedra",
      all(d2(a, b) == 8 for T in (TetA, TetB) for a, b in itertools.combinations(T, 2)))
check("1c. Field-Origin-to-vertex distance^2 = 3 (sqrt3), all 8 corners",
      all(d2(v, O) == 3 for v in corners))
check("1d. cube edge^2 = 4 (edge 2)",
      d2((1, 1, 1), (1, 1, -1)) == 4)

# 2. faces of the tetrahedra and of the Field Origin (core octahedron |x|+|y|+|z| <= 1)
def plane_dist2(p, q, r):
    u = [q[i] - p[i] for i in range(3)]; w = [r[i] - p[i] for i in range(3)]
    n = (u[1]*w[2] - u[2]*w[1], u[2]*w[0] - u[0]*w[2], u[0]*w[1] - u[1]*w[0])
    dot = sum(n[i] * p[i] for i in range(3))
    return Fr(dot * dot, sum(x * x for x in n))

faces_A = list(itertools.combinations(TetA, 3))
check("2a. every TetA face plane lies at distance^2 = 1/3 from the Field Origin",
      all(plane_dist2(*f) == Fr(1, 3) for f in faces_A))
core = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
core_faces = [(a, b, c) for a in core[0:2] for b in core[2:4] for c in core[4:6]]
check("2b. every face of the Field Origin lies at distance^2 = 1/3 (the same planes as the tetrahedra's faces)",
      len(core_faces) == 8 and all(plane_dist2(*f) == Fr(1, 3) for f in core_faces))
check("2c. Field Origin vertex distance^2 = 1",
      all(d2(v, O) == 1 for v in core))
check("2d. face distance / vertex distance = 1/3 (squared ratio 1/9, from the measured values)",
      plane_dist2(*faces_A[0]) / d2(TetA[0], O) == Fr(1, 9))

# 3. the shared octahedron around the cube edge x = y = 1
#    cubes centred at (0,0,0), (2,0,0), (0,2,0), (2,2,0); the edge runs from (1,1,-1) to (1,1,1)
S = [(0, 1, 0), (2, 1, 0), (1, 0, 0), (1, 2, 0), (1, 1, 1), (1, 1, -1)]
c = (1, 1, 0)
check("3a. shared octahedron circumradius^2 = 1",
      all(d2(v, c) == 1 for v in S))
pairs = [d2(a, b) for a, b in itertools.combinations(S, 2)]
check("3b. shared octahedron: 12 edges of length^2 2 (edge sqrt2) and 3 diagonals of length^2 4",
      pairs.count(2) == 12 and pairs.count(4) == 3)
check("3c. edge^2 / circumradius^2 = 2, so an edge of 2*sqrt2 (edge^2 8) with circumradius 1 is impossible",
      min(pairs) / d2(S[0], c) == 2 and Fr(8) / d2(S[0], c) != 2)
def is_face_centre(v):
    # corners have three odd coordinates, cube centres none, face centres exactly one
    return sum(1 for x in v if x % 2 == 1) == 1
check("3d. four vertices are face centres, two are cube corners (the edge's endpoints)",
      sum(is_face_centre(v) for v in S) == 4 and {v for v in S if all(x % 2 == 1 for x in v)} == {(1, 1, 1), (1, 1, -1)})
faces_on_edge = [v for v in S if is_face_centre(v)]
def cubes_sharing(v):
    cs = [(0, 0, 0), (2, 0, 0), (0, 2, 0), (2, 2, 0)]
    return [cc for cc in cs if all(abs(v[i] - cc[i]) <= 1 for i in range(3))]
check("3e. each of those face centres is the centre of a face that contains the edge, shared by two cubes",
      all(len(cubes_sharing(v)) == 2 for v in faces_on_edge)
      and all(v[0] == 1 or v[1] == 1 for v in faces_on_edge))
check("3f. the shared octahedron is congruent to the cube's Field Origin (same squared edge and circumradius)",
      sorted(d2(a, b) for a, b in itertools.combinations(core, 2)) == sorted(pairs))

# 4. the scale factor selects nothing
c_light = 299792458.0
h = 6.62607015e-34
m_e = 9.1093837015e-31
r_e = 2.8179403262e-15
alpha = 7.2973525693e-3
G = 6.67430e-11
K = 4
cands = {"cube edge": Fr(4), "tetrahedron edge": Fr(8), "vertex distance": Fr(3)}  # squared lengths
check("4a. for every candidate L, lambda = r_e/L maps L to exactly r_e (squared: L^2 * r_e^2/L^2 = r_e^2)",
      all(L2 * Fr(1) / L2 == 1 for L2 in cands.values()))
lam_C = h / (m_e * c_light)
ratio = lam_C / r_e
check("4b. lambda_C / r_e = 2*pi/alpha (identity of the definitions), for every L",
      abs(ratio - 2 * math.pi / alpha) / ratio < 1e-9)
check("4c. lambda_C / r_e = 861.02... is not an integer",
      abs(ratio - round(ratio)) > 0.01)
a0 = K ** 2 * G * m_e / r_e ** 2
check("4d. a0 = K^2 G m_e / r_e^2 = 1.225e-10 m/s^2 contains no L",
      abs(a0 - 1.2250e-10) < 5e-14)

# 5. physical lengths under the definition lambda = r_e/sqrt3
lam = r_e / math.sqrt(3)
fm = 1e15
vals = {
    "cube edge 2 r_e/sqrt3": (2 * lam * fm, 3.254),
    "tetrahedron edge 2 sqrt2 r_e/sqrt3": (2 * math.sqrt(2) * lam * fm, 4.602),
    "shared-octahedron and Field Origin circumradius r_e/sqrt3": (lam * fm, 1.627),
    "shared-octahedron edge sqrt2 r_e/sqrt3": (math.sqrt(2) * lam * fm, 2.301),
    "Field Origin face distance r_e/3": ((1 / math.sqrt(3)) * lam * fm, 0.939),
}
for name, (v, quoted) in vals.items():
    check(f"5. {name} = {v:.4f} fm (quoted {quoted})", round(v, 3) == quoted)
check("5f. Field Origin face distance equals r_e/3 exactly",
      abs((1 / math.sqrt(3)) * lam - r_e / 3) < 1e-30)

print(f"\n{sum(ok)}/{len(ok)} checks passed")
raise SystemExit(0 if all(ok) else 1)
