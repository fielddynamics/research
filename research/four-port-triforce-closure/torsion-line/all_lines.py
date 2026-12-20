"""Classify every signed cyclic (21,5,1) support up to translation."""
from collections import Counter
from itertools import combinations
import sympy as s

x = s.symbols('x')
supports = set()
for rest in combinations(range(1, 21), 4):
    points = (0,) + rest
    differences = {(a-b) % 21 for a in points for b in points if a != b}
    if len(differences) == 20:
        supports.add(min(tuple(sorted((p-q) % 21 for p in points)) for q in points))

print('Translation representatives:', sorted(supports))
counts = Counter()
for points in sorted(supports):
    for plus in combinations(points, 2):
        f = sum((1 if j in plus else -1)*x**j for j in points)
        # Product over the 21 roots of unity, the determinant of f(C).
        det = int(s.resultant(x**21-1, f, x))
        assert det != 0
        counts[det] += 1
print('Signed basis determinants and multiplicities:', sorted(counts.items()))
print('Total including translations:', 21*sum(counts.values()))
assert len(supports) == 2
assert counts == {-524288: 2, -260096: 12, -88064: 6}
