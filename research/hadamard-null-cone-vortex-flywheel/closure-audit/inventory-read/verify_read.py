"""Stage VII readout. Run with python -B verify_read.py, no input calibration."""
import sys
from pathlib import Path
import numpy as np
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import stage_vii as model


def rational(matrix):
    return sp.Matrix(matrix).applyfunc(lambda v: sp.Rational(str(v)))


def slots(side):
    return ([model.outer[side,i,j] for i in range(4) for j in range(4) if i != j]
            + [model.inner[side,i] for i in range(4)])


A, B = slots(0), slots(1)
H, V = rational(model.H0), rational(model.V)
C = V.extract(A,B)
assert C.det() == -sp.Rational(3,4096)
assert V.extract(A,A+[model.O]).is_zero_matrix
assert V.extract(B,B+[model.O]).is_zero_matrix

# Four outgoing sums and four inner responses give four sums over the
# other three inner amplitudes. The twelve outer amplitudes follow.
edges = [(i,j) for i in range(4) for j in range(4) if i != j]
rows = sp.Matrix([[int(i == k) for i,j in edges] for k in range(4)])
read = sp.eye(16)
sums = read[12:,:] - 2*rows*read[:12,:]
inner = (sp.ones(4)/3 - sp.eye(4))*sums
outer = sp.Matrix.vstack(*[-2*(read[edges.index((j,i)),:] + inner[i,:])
                            for i,j in edges])
inverse = outer.col_join(inner)
assert inverse*C == sp.eye(16)
print('Direct cross block: rank', C.rank(), 'determinant', C.det())

# Project V onto exact equal-frequency blocks of the FULL H0, including
# the shared centre. ad_H has eigenvalues equal to frequency differences.
x, t = sp.symbols('x t')
p = H.charpoly(x).as_poly().sqf_part()
assert p.degree() == 6
f = p.as_expr()
q = sp.Poly(sp.cancel(sp.resultant(f, f.subs(x,x+t), x)/t**p.degree()), t)
assert q.degree() == 30 and q.eval(0) != 0
Y = sp.zeros(H.rows)
for coefficient in q.all_coeffs():
    Y = H*Y - Y*H + coefficient*V
Y /= q.eval(0)
assert H*Y == Y*H and Y.T == Y
assert (Y*(V-Y)).trace() == 0
resonant = Y.extract(A,B)
assert resonant.rank() == 16
assert Y.extract(A,A).rank() == 2  # Averaging induces local terms as well.
print('Equal-frequency cross block: rank', resonant.rank())

# The eight zero-row-sum outer patterns at eigenfrequency 1.
P = sp.diag(sp.eye(12) - rows.T*rows/3, sp.zeros(4))
assert P*P == P and P.rank() == 8
assert H[:,B]*P == sp.eye(33)[:,B]*P
assert H[:,A]*P == sp.eye(33)[:,A]*P
assert (H-sp.eye(33)).rank() == 17
assert resonant*P == P*C*P
assert (P*C*P).rank() == 8 and (P*C*P)[12:,:].is_zero_matrix
assert resonant[12:,:].rank() == C[12:,:].rank() == 4
print('Frequency 1: rank 8, inner rows alone: rank 0 on this band')

# Independent check from eigenvectors, grouping repeated frequencies.
eig, U = np.linalg.eigh(model.H0)
same = np.abs(eig[:,None]-eig[None,:]) < 1e-9
projection = U @ ((U.T @ model.V @ U)*same) @ U.T
np.testing.assert_allclose(projection, np.array(Y,float), atol=3e-13, rtol=0)

# Recover B from a, known shared centre and local complex derivative.
def response(state, tau):
    return (1j*model.rhs(state,tau)-model.H0@state)[A]


def recover(a, r, tau):
    w = np.vdot(a,r).real
    if w <= 0:
        raise ValueError("Zero read has no unique inverse")
    v = (w + np.sqrt(w*w+4*(1+tau)*tau*model.CHI*w))/(2*(1+tau))
    return np.array(inverse,float) @ r / model.gain(v,tau)


rng = np.random.default_rng(81026)
for tau in (0.25,1,4):
    for _ in range(100):
        state = rng.normal(size=33) + 1j*rng.normal(size=33)
        state /= np.linalg.norm(state)
        a, b = state[A], state[B]
        r = response(state,tau)
        u = np.vdot(a,np.array(C,float)@b).real
        np.testing.assert_allclose(recover(a,r,tau), np.sign(u)*b, atol=2e-10, rtol=0)
        state[B] *= -1
        np.testing.assert_allclose(response(state,tau),r,atol=1e-14)
print('300 native derivative inversions and sign checks passed')

# Four inner readings, scalar overlap and flux agree, yet patterns differ.
state = np.zeros(33,complex)
state[A[0]] = 1

def edge(i,j):
    return np.eye(16)[edges.index((i,j))]


def example(b):
    state[B] = b
    return response(state,1)


b = edge(1,0)
other = b + edge(2,0) - edge(3,0)
r0, r1 = example(b), example(other)
assert np.allclose(r0[12:],r1[12:]) and np.allclose(r0[0],r1[0])
assert not np.allclose(r0,r1)
assert b@b == 1 and other@other == 3
print('Same overlap and inner responses, B squared norms:', b@b, other@other)
for k in (0,1,2):
    np.testing.assert_allclose(example(1j*k*b),0,atol=1e-14)
print('Zero-gain ambiguity confirmed')
