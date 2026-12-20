"""Run with Python 3 and NumPy. No external data required."""
import numpy as np
from itertools import product
from math import sqrt, pi, fsum

W = np.array([[0,2,2,1],[2,0,2,1],[2,2,0,1],[1,1,1,6]])/9
d = np.array([-1,-1,-1,3])
assert np.allclose(W@d, np.ones(4)/3+4*d/9)
assert np.allclose(np.linalg.eigvalsh(W), np.array([-2,-2,3,7])/9)
# Trial extension only. Each prefix ab uses centre a and the other three laterals.
I = np.eye(4)
J = np.ones((4,4))/4
kron = np.kron
R = I[:,[0,2,3,1]]
turn = kron(kron(R,R),R)
S = (np.eye(64)+turn+turn@turn)/3
low = kron(np.eye(16),J)
fine = np.eye(64)-low
P = np.zeros((64,64))
for a,b in product(range(4),repeat=2):
    order = [16*a+4*b+c for c in range(4) if c!=a]+[16*a+4*b+a]
    P[np.ix_(order,order)] = W
assert np.allclose(P@S,S@P)
for name,M,expected in [
    ("All invariant readings",S,22),("Invariant fine contrasts",S@fine,16),
    ("Fine to coarser leakage",low@P@fine@S,6),
    ("Invariant contrast to global mean",np.ones((1,64))@P@(S-1/64),1)]:
    rank = np.linalg.matrix_rank(M,tol=1e-10)
    assert rank==expected
    print(name,rank)
# Phantom current, units ge. Axis and port orientations. Midpoint integration.
x=1.5
for e in [3.7e-4,1.]:
    def j(t):
        return (e-t)/(1+x*sqrt((1-e)**2+2*e*(1-t)))
    n=400000
    sphere=fsum(j((2*i+1)/n-1) for i in range(n))/n
    A=(j(1)+3*j(-1/3))/4
    B=(j(-1)+3*j(1/3))/4
    axis=(j(1/sqrt(3))+j(-1/sqrt(3)))/2
    print("epsilon, sphere/gs, odd[111], dual[111], dual[100]",e,sphere/e,
          (A-B)/(2*e),((A+B)/2-sphere)/e,(axis-sphere)/e)
    if e<.01:
        assert abs((A-B)/(2*e)+(1+3*x)*x*e/(9*(1+x)**3))<1e-10
        assert abs((axis-sphere)/e-2*x*(1+4*x+5*x*x)*e**2/(45*(1+x)**4))<1e-11
alpha=1/137.035999177
G=17/13*alpha**21*6.62607015e-34*299792458/(2*pi*(9.1093837139e-31)**2)
print("G tree, G trial", G,G*(1+alpha/(2*pi)))
