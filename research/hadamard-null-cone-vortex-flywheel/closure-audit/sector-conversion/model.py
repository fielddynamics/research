"""Inherited cells and projectors. All Hamiltonians use dimensionless units."""
from pathlib import Path
import sys
import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import stage_vii as sv

# Use the exact same graph constructor as verify_optical_ports.py.
src = HERE.parents[1]/"verify_coupled_origins.py"
prefix, sep, _ = src.read_text().partition("ck('33 original geometric positions;")
assert sep
ns = {"__file__": str(src)}
exec(compile(prefix, str(src), "exec"), ns)
H, idx, base, O = (ns[k] for k in ("H", "idx", "base", "O"))
pairs = [(i, j) for i in range(4) for j in range(4) if i != j]
R = sp.Matrix(4, 12, lambda i, k: int(i == pairs[k][0]))
L = sp.Matrix(4, 12, lambda j, k: int(j == pairs[k][1]))
swap = sp.Matrix(12, 12, lambda i, j: int(pairs[i] == pairs[j][::-1]))
D = sp.Matrix.hstack(*R.col_join(L).nullspace())
PD = D*(D.T*D).inv()*D.T
PE, PT = (sp.eye(12)+swap)*PD/2, (sp.eye(12)-swap)*PD/2
PY = sp.eye(12)-R.T*R/3-PD

def maps(n):
    ports = []
    for s in range(2):
        for i in range(4):
            if n == 33:
                ids = [sv.outer[s, i, j] for j in range(4) if j != i]+[sv.inner[s, i]]
            else:
                f = 4*s+i
                ids = [idx[f, 4*s+j] for j in range(4) if j != i]+[base[f]]
            ports.append(np.eye(n, dtype=int)[:, ids])
    return ports, [np.column_stack([p[:, :3] for p in ports[i:i+4]]) for i in (0, 4)]

ports, B = maps(36)
W = np.array([[0, 2, 2, 1], [2, 0, 2, 1], [2, 2, 0, 1], [1, 1, 1, 6]])/9
wc = np.array([1, 1, 1, 6])
WC = np.outer(wc, wc)/54
# Cross terms between the two groups of registered ports. Shared O stays local.
A_side = np.column_stack(ports[:4])
B_side = np.column_stack(ports[4:])
cross = A_side@A_side.T@H@B_side@B_side.T
V = cross+cross.T

def four_parts(n):
    p, _ = maps(n)
    link = sv.V if n == 33 else V
    f = [p[i]@p[i].T+p[4+i]@p[4+i].T for i in range(4)]
    return np.array([(a@link+link@a)/2 for a in f])

parts = four_parts(36)
def power(v):
    return float(np.vdot(v, v).real)

def winding(q):
    v = np.array([q[i]+3*q[j] for i,j in pairs], complex)
    assert abs(sum(q)) < 1e-12
    return v/np.linalg.norm(v)

w = (-1+1j*np.sqrt(3))/2
wave = winding([0,1,w,w.conjugate()])
axis = winding(sv.S@sv.Z)
standing = winding([3,-1,-1,-1])
projections = np.array([np.array(p, float) for p in (PE, PT)])
def hidden(x, n=36):
    inj = B if n == 36 else maps(33)[1]
    return np.array([[power(g@b.T@x) for g in projections] for b in inj])

def cost(u):
    return 4*(abs(u)-sv.CHI*np.log1p(abs(u)/sv.CHI))

def gradient(p, matrices, mode):
    # u_i = (1/2) p^dagger V_i p. Derivative of F is twice the scalar gain.
    z = matrices@p
    ui = .5*(z@p.conj()).real
    u = ui.sum()
    global_force = sv.gain(u)*z.sum(axis=0)
    if mode == "global":
        return cost(u), global_force
    split_force = sv.gain(4*ui)@z
    split_energy = cost(4*ui).mean()
    if mode == "split":
        return split_energy, split_force
    assert mode == "excess"
    return split_energy-cost(u), split_force-global_force
