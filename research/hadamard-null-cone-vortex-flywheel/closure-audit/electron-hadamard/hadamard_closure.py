"""Static and harmonic central-tile response of the archived Stage IX cell.

Run with Python, NumPy and SymPy. No particle data enter the cell operator.
"""
import csv
import json
import math
from pathlib import Path

import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent.parent.parent/'nuclear'/'shell-closure-lab'/'data'/'cell-operators.json'
if not SOURCE.exists():
    SOURCE = HERE/'cell-operators.json'


def stage_ix():
    h = np.zeros((36, 36), dtype=int)
    for i, j, w in json.loads(SOURCE.read_text())['IX']:
        if i >= j or w not in (-1, 1) or h[i,j]:
            raise ValueError('Expected a unique signed bond')
        h[i,j] = h[j,i] = int(w)
    return h


H = stage_ix()
A = np.arange(0, 16, 5)
B = A + 16
C = np.r_[A, B]
O = np.arange(32, 36)
L = np.setdiff1d(np.arange(32), C)
T = -H[np.ix_(C, O)]
U = T[:4]/2
V = T[4:]/2
UNIT = np.eye(36, dtype=int)
Z = sp.Symbol('z')


def exact_green():
    """Invert only on the range. The origin and central tiles lie in it."""
    h = sp.Matrix(-H)
    n = sp.Matrix.hstack(*h.nullspace())
    p = n*(n.T*n).inv()*n.T
    return (h+p).inv()-p


def response(h=H, z=0):
    """Boundary response. Only use pinv at removable singularities."""
    g = np.linalg.pinv(z*np.eye(36)-h, rcond=1e-12)
    return g[np.ix_(O, A)]


def exact_channels():
    """Compute, rather than assume, the transfer functions of all four inputs."""
    h = sp.Matrix(H)
    columns = []
    for j in range(4):
        # Use the unnormalized sign column, then divide the output by two.
        start = sp.Matrix(UNIT[:, A] @ T[:4,j])
        span = [start]
        while True:
            k = sp.Matrix.hstack(*span)
            v = h*span[-1]
            if k.row_join(v).rank() == k.cols:
                break
            span.append(v)
        reduced = (k.T*k).inv()*k.T*h*k
        if h*k != k*reduced:
            raise ArithmeticError('Non-invariant Krylov space')
        out = k[32:, :]*(Z*sp.eye(k.cols)-reduced).inv()[:,0]/2
        columns.append(out.applyfunc(sp.factor))
    return sp.Matrix.hstack(*columns)


def gains(z):
    """Scalar and polar transfer in Hadamard coordinates."""
    s = -2*(z+3)/(z**3+6*z**2-11*z-24)
    p = -2*(z**2+z-4)/(z**4+2*z**3-19*z**2-4*z+32)
    return s, p


def perturbed(lateral=1., direct=1., origin=1., imbalance=0.):
    """Uniform parameters preserve chamber exchange except for imbalance."""
    h = H.astype(float)
    h[np.ix_(L,L)] *= lateral
    for a, b in [(A,B), (B,A)]:
        h[np.ix_(a,b)] *= direct
    h[np.ix_(C,O)] *= origin
    h[np.ix_(O,C)] *= origin
    h[np.ix_(A,A)] += imbalance*np.eye(4)
    return h


def vortex(epsilon, t):
    """Original unit-norm exchange cycle. Each of four rings has three sites."""
    a = np.zeros(36, complex)
    for i in range(4):
        for j in range(4):
            if i != j:
                a[4*j+i] = np.exp(2j*math.pi*((i^j)-1)/3)/np.sqrt(12)
    b = np.roll(a, 16)
    return ((a+b)+epsilon*np.exp(-2j*t)*(a-b))/np.sqrt(2*(1+epsilon**2))


def density_source(v):
    """Exploratory quadratic drive. One scalar source per ring on its own side."""
    f = np.zeros(36)
    for offset, sites in [(0,A), (16,B)]:
        for i, site in enumerate(sites):
            f[site] = sum(abs(v[offset+4*j+i])**2 for j in range(4) if j != i)
    return f


# Same constants as verify_electron_closure.py. Reference mass for scoring only.
ALPHA = 1/137.035999177
HBAR = 1.054571817e-34
LIGHT = 299792458.
GRAVITY = 6.67430e-11
REFERENCE = 9.1093837139e-31
EV = 1.602176634e-19


def closure(a0, beta, route='fixed_G'):
    """Hypothesis g_sat = beta * a0, and R = alpha*hbar/(m*c)."""
    if a0 <= 0 or beta <= 0:
        raise ValueError('Positive scale and response required')
    if route == 'fixed_G':
        g = GRAVITY
        m = (beta*a0*(ALPHA*HBAR/LIGHT)**2/g)**(1/3)
    elif route in ('tree', 'loop'):
        gamma = 17/13*ALPHA**21
        if route == 'loop':
            gamma *= 1+ALPHA/(2*math.pi)
        m = beta*a0*ALPHA**2*HBAR/(gamma*LIGHT**3)
        g = gamma*HBAR*LIGHT/m**2
    else:
        raise ValueError(route)
    return m, ALPHA*HBAR/(m*LIGHT), g


def mass_rows():
    x = exact_green().extract(O.tolist(), A.tolist())
    beta = float(sp.trace(x.T*x)/4)
    for a0 in (1.20e-10, 1.22e-10, 1.225e-10):
        for route in ('fixed_G', 'tree', 'loop'):
            m, radius, g = closure(a0, beta, route)
            yield dict(route=route, a0=a0, beta=beta, kg=m, keV=m*LIGHT**2/(1e3*EV),
                       radius_fm=radius*1e15, G=g, mass_error_pct=100*(m/REFERENCE-1),
                       G_error_pct=100*(g/GRAVITY-1))


def stress_rows():
    for name, opts in [('native', {}), ('lateral_0.7', {'lateral':.7}),
                       ('direct_1.5', {'direct':1.5}), ('origin_0.99', {'origin':.99}),
                       ('origin_1.01', {'origin':1.01}), ('A_shift', {'imbalance':.1})]:
        h = perturbed(**opts)
        q = response(h) @ U
        yield dict(case=name, scalar_gain=q[0,0], polar_gain=q[1,1],
                   scalar_power=q[0,0]**2, polar_power=q[1,1]**2,
                   deviation=np.linalg.norm(q.T@q-np.eye(4)/16, ord=2))


def save(name, rows):
    rows = list(rows)
    with (HERE/name).open('w', newline='') as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        out.writeheader()
        out.writerows(rows)


if __name__ == '__main__':
    g = exact_green()
    print('Static response from A to O')
    print(g.extract(O.tolist(), A.tolist()))
    print('Frequency response in the sign basis')
    print(exact_channels())
    save('mass.csv', mass_rows())
    save('stress.csv', stress_rows())
