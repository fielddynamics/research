"""Proof 40. Standard library only. Coordinates are (b_p, b_q)."""
from fractions import Fraction as F
from itertools import combinations, permutations, product

checks = 0


def check(label, result):
    global checks
    if not result:
        raise AssertionError(label)
    checks += 1
    print(f"PASS {checks:02d}  {label}")


corners = list(product((-1, 1), repeat=3))
tet = [(x, y, z) for x, y, z in corners if x*y*z == 1]
check("dual normal sets cover the cube", set(tet + [tuple(-u for u in t) for t in tet]) == set(corners))
check("support planes through opposite triples",
      all(sum(a*b for a, b in zip(s, t)) == -1 for s, t in combinations(tet, 2)))

# All inequalities have form ax+by <= c.
face = [(-1, 0, 0), (0, -1, 0), (1, 1, 1)]
reverse = [(1, 0, F(2, 3)), (0, 1, F(2, 3)), (-1, -1, F(-1, 3))]


def vertices(bounds):
    out = set()
    for (a, b, c), (d, e, f) in combinations(bounds, 2):
        det = a*e-b*d
        if det:
            x, y = (c*e-b*f)/F(det), (a*f-c*d)/F(det)
            if all(i*x+j*y <= k for i, j, k in bounds):
                out.add((x, y, 1-x-y))
    return out


def area(poly):
    # Double coordinate area equals area relative to one face.
    return abs(sum(x*v-y*u for (x, y, _), (u, v, _) in zip(poly, poly[1:]+poly[:1])))


def metric(a, b):
    x, y = a[0]-b[0], a[1]-b[1]
    return x*x+x*y+y*y


h = vertices(face+reverse)
check("aligned control is triangular", len(vertices(face+face)) == 3)
check("all feasible intersections", h == set(permutations([F(2, 3), F(1, 3), 0])))
order = ["pq", "rq", "rp", "qp", "qr", "pr"]
poly = [next(v for v in h if v["pqr".index(i)] == F(2, 3) and v["pqr".index(j)] == 0)
        for i, j in order]
check("ordered boundary", len(set(poly)) == 6)
check("six equal sides", all(metric(a, b) == F(1, 9) for a, b in zip(poly, poly[1:]+poly[:1])))
check("common circumradius", all(metric(a, [F(1, 3)]*3) == F(1, 9) for a in poly))
check("opposite vertices exchange faces", all(tuple(F(2, 3)-x for x in v) == poly[(i+3)%6]
                                              for i, v in enumerate(poly)))
check("shoelace aperture", area(poly) == F(2, 3))
for i, (a, b, c) in enumerate(reverse):
    tip = list(vertices(face+[(-a, -b, -c)]))
    tile = list(vertices(face+[(-a, -b, -c+F(1, 6))]))
    check(f"tip {i} contained in lateral tile", all(v[i] >= F(1, 2) for v in tip))
    check(f"tip {i} area", area(tip) == F(1, 9))
    check(f"tile {i} exposed fraction", area(tip)/area(tile) == F(4, 9))
print(f"{checks} exact checks passed")
