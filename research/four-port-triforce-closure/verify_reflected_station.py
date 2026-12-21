"""Exact face-relative one-level test for the Chapter 6 station example."""
from itertools import product

D = range(4)
X = list(product(D, repeat=3))
# Digits 0, 1, w, w^2 in the polynomial basis over F_2.
table = ((0,0,0,0), (0,1,2,3), (0,2,3,1), (0,3,1,2))
def pattern(a, b, c):
    return [3 if table[a][i] ^ table[b][j] ^ table[c][k] == 0 else -1
            for i, j, k in X]


a, b, c = 1, 0, 0
h = []
for _ in range(21):
    h.append(pattern(a, b, c))
    a, b, c = table[2][c], a ^ c, b ^ c
assert (a, b, c) == (2, 0, 0)
assert all(sum(x*y for x, y in zip(u,v)) == 192*(i == j)
           for i,u in enumerate(h) for j,v in enumerate(h))
nine_F = ((6,1,1,1), (1,4,2,2), (1,2,4,2), (1,2,2,4))
def transmit(signal):
    out = [0]*64
    for i, j in product(D, repeat=2):
        group = [16*i+4*j+(k ^ i) for k in D]  # k=0 puts c=a first
        for index,row in zip(group, nine_F):
            out[index] = sum(weight*signal[t] for weight,t in zip(row,group))
    return out


assert transmit([1]*64) == [9]*64
out = transmit(h[9])
assert out == [3*x+y+z for x,y,z in zip(h[9],h[15],h[18])]
assert transmit(h[14]) == [9*v for v in h[14]]
assert transmit(h[7]) == [5*v for v in h[7]]
print("All 64 addresses agree. 9B h9 = 3h9 + h15 + h18. 9B h14 = 9h14. 9B h7 = 5h7.")
