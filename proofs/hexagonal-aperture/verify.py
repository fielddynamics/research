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
# 3D registration. Derive both faces from parity before centering them.
def add(a, b):
    return tuple(i+j for i, j in zip(a, b))


def scale(k, a):
    return tuple(k*i for i in a)


def centroid(points):
    return tuple(F(sum(axis), len(points)) for axis in zip(*points))


def norm2(a):
    return sum(x*x for x in a)


n = (1, 1, 1)
left = [scale(3, t) for t in corners if t not in tet]
right = [scale(3, t) for t in tet]
a = [t for t in left if sum(t) == max(map(sum, left))]
b = [t for t in right if sum(t) == min(map(sum, right))]
check("supporting triples", len(a) == len(b) == 3)
shift = add(centroid(a), scale(-1, centroid(b)))
check("unique centroid displacement", shift == scale(2, n) and norm2(shift) == 12)
oa, ob = scale(-1, n), n
A3 = [add(oa, t) for t in a]
B3 = [add(ob, t) for t in b]
check("registered origins", centroid(A3) == centroid(B3) == (0, 0, 0))
check("support plane A", sorted(sum(add(oa, t)) for t in left) == [-12, 0, 0, 0])
check("support plane B", sorted(sum(add(ob, t)) for t in right) == [0, 0, 0, 12])
check("opposite faces", set(B3) == {scale(-1, x) for x in A3})
check("equilateral sides", all(norm2(add(x, scale(-1, y))) == 72
                                for tri in (A3, B3) for x, y in combinations(tri, 2)))
check("cube intersection per axis", all((max(x-3, y-3), min(x+3, y+3)) == (-2, 2)
                                          for x, y in zip(oa, ob)))
check("touching cube control", centroid(a) != add(scale(6, n), centroid(b)))
# Relate the figure's cyclic order to the 3D face geometry.
V = [(2, 2, -4), (-4, 2, 2), (2, -4, 2)]
check("figure vertices", set(V) == set(A3))
H3 = [scale(F(1, 3), add(V["pqr".index(i)], scale(-1, V["pqr".index(j)]))) for i, j in order]
check("lift of clipped polygon", H3 == [tuple(sum(u*v for u, v in zip(t, axis))
                                              for axis in zip(*V)) for t in poly])
check("3D aperture sides", all(norm2(add(x, scale(-1, y))) == 8
                                for x, y in zip(H3, H3[1:]+H3[:1])))
print(f"{checks} exact checks passed")
