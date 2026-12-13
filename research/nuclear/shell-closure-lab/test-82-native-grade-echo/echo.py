"""Exact-frequency echo on the unmodified Stage VII graph. No mass inputs."""
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import null_space

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path.insert(0, str(LAB.parents[1] / 'hadamard-null-cone-vortex-flywheel/closure-audit'))
sys.path.insert(0, str(LAB / 'test-81-graded-pair-response'))
import stage_vii as sv
from core import orbit_rows

# Positive roots of the resonance polynomials in README.
G_FAST = 276/(209 + np.sqrt(49201))
G_ECHO = 30912/(12340 + np.sqrt(12340**2 + 4*1715*15456))
W, DEPTH, _ = orbit_rows()
Z = W.sum(axis=2)/np.sqrt(192)
MID = np.flatnonzero(DEPTH == 2)
REST = np.flatnonzero(DEPTH != 2)


def dark_spaces():
    """Zero-diagonal outer arrays with zero row and column sums."""
    pairs = [(i, j) for i in range(4) for j in range(4) if i != j]
    constraints = np.array([[int(slot == pair[side]) for pair in pairs]
                            for side in range(2) for slot in range(4)])
    basis = null_space(constraints)
    modes = []
    for sign in (1, -1):
        m = np.zeros((33, 5))
        for (i, j), row in zip(pairs, basis):
            m[sv.outer[0, i, j]] = row/np.sqrt(2)
            m[sv.outer[1, j, i]] = -sign*row/np.sqrt(2)
        modes.append(m)
    return modes


PLUS, MINUS = dark_spaces()


class Echo:
    def __init__(self, g=G_ECHO, loops=4):
        self.g = g
        self.loops = loops
        self.time = 2*np.pi*loops/g
        info = sv.branch(g)
        self.n, self.h, self.omega = info['n'], info['h'], info['omega']
        self.w = 0.5 + 2*self.h
        if not 0 <= self.w <= 1 or not self.n > 0:
            raise ValueError("Branch does not admit this fixed-norm reference")
        self.bright = np.column_stack([sv.embed(z) @ info['x'] for z in np.eye(3)]).real
        self.dark = np.sqrt(self.w)*PLUS + np.sqrt(1-self.w)*MINUS
        self.code = np.column_stack([self.bright, self.dark])
        self.delta = self.n*(self.omega-1-2*g*self.h)

    def analytic(self, z, t):
        phase = lambda e: np.exp(-1j*e*t)
        ref = (np.sqrt(self.w)*phase(1+self.g/2)*PLUS
               + np.sqrt(1-self.w)*phase(1-self.g/2)*MINUS)
        return np.sqrt(self.n)*(phase(self.omega)*self.bright@z[:3] + ref@z[3:])

    def evolve(self, initial, **options):
        sol = solve_ivp(lambda t, y: sv.rhs(y), (0, self.time),
                        np.asarray(initial, complex), method='DOP853',
                        rtol=2e-11, atol=1e-13, **options)
        if not sol.success:
            raise RuntimeError(sol.message)
        return sol

    def pack(self, x):
        """Five normalized preparations. One unused reference per cell absorbs slack."""
        if x.shape != (21,) or not np.isclose(np.linalg.norm(x), 1, atol=1e-12, rtol=0):
            raise ValueError('Need a unit vector of 21 complex coefficients')
        z = np.zeros((5, 8), complex)
        z[:4, 0] = x[MID]
        for j, k in enumerate(REST):
            z[j//4, 3+j%4] = x[k]
        z[:, 7] = np.sqrt(np.maximum(0, 1-np.sum(abs(z)**2, axis=1)))
        return z

    def decode(self, states):
        y = states @ self.code * np.exp(1j*self.time)*(-1)**self.loops/np.sqrt(self.n)
        x = np.zeros(21, complex)
        x[MID] = y[:4, 0]
        x[REST] = [y[j//4, 3+j%4] for j in range(len(REST))]
        return x

    def generator(self, z):
        # Co-rotate the entire graph at omega, with separate frames for the
        # two exact joint eigenspaces. The resulting preparation is stationary.
        phase = (self.omega*np.eye(33)
                 + (1+self.g/2-self.omega)*PLUS@PLUS.T
                 + (1-self.g/2-self.omega)*MINUS@MINUS.T)
        y = self.analytic(z, 0)
        d = sv.H0+self.g*sv.V-phase
        v = sv.V@y
        u = np.vdot(y, v).real/2
        zero = np.zeros_like(d)
        return (np.block([[zero,d],[-d,zero]])
                + sv.curvature(u)/2*np.outer(np.r_[v.imag,-v.real], np.r_[v.real,v.imag]))
