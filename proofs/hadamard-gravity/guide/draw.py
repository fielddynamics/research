"""Shared Tetrix geometry and checks for the illustrated guide."""
from itertools import product
from math import dist, factorial, isclose, prod, sqrt

S = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))
H = [(1,) + s for s in S]
# Apex, left, near and right, in an edge-one regular tetrahedron.
vertices = [(0, 0, sqrt(2/3)), (-.5, -sqrt(3)/6, 0),
            (0, sqrt(3)/3, 0), (.5, -sqrt(3)/6, 0)]


def address(word):
    """Translation of the copy scaled by 2**(-len(word))."""
    return tuple(sum(vertices[k][i]/2**j for j, k in enumerate(word, 1))
                 for i in range(3))


def sign(word):
    return (-1)**sum(a >= 2 for a in word)


if __name__ == '__main__':
    assert all(isclose(dist(v, w), 1) for v in vertices for w in vertices if v != w)
    for depth in range(1, 4):
        words = list(product(range(4), repeat=depth))
        assert sum(map(sign, words)) == 0
        assert len(set(map(address, words))) == 4**depth
        assert all(prod(H[1][a] for a in w) == sign(w) for w in words)
    target = (0, 1, 2)
    assert [sign(target[:d]) for d in range(1, 4)] == [1, 1, -1]
    assert tuple(4*S[0][i] + 2*S[1][i] + S[2][i] for i in range(3)) == (5, 3, 1)
    multinomials = {w: factorial(7)//prod(map(factorial, w))
                    for w in product(range(8), repeat=4) if sum(w) == 7}
    assert multinomials[(4, 2, 1, 0)] == 105
    assert {w for w, c in multinomials.items() if c % 2} == {
        tuple(sum(bit for bit, label in zip((4, 2, 1), word) if label == i)
              for i in range(4)) for word in words}
    print('PASS: 4, 16 and 64 distinct cells, balanced Walsh signs, address 012 and Pascal parity.')
