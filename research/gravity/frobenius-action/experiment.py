"""Exact Stage IX tests. All dynamical calculations use SymPy integers."""
import csv
import sys
from pathlib import Path
from itertools import combinations
import sympy as s
import native_cell as cell

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'frobenius-scale'))
import study as gf   # field arithmetic of the previous experiment

H = s.Matrix(cell.H.tolist())
E = s.eye(36)[:, cell.base]
O = s.eye(36)[:, cell.O]
signs = cell.S.tolist()
vertices = [sum((1 << j) for j in range(3) if v[j]<0) for v in signs]
def parity(a):
    return (-1)**a.bit_count()

W = s.Matrix([[parity(a & k) for k in range(8)] for a in vertices])
W4 = [0,1,2,4]
modes = E*W
x = s.Symbol('x')
LABELS = []
for i,j in gf.PAIRS:
    d,k = gf.channel(i)
    LABELS.append((gf.bits(d), gf.bits(k), gf.F8_STAR.index(gf.norm(i))))
incidence = s.zeros(7)
for d,k,g in LABELS:
    incidence[g,k-1] += 1


def poly(k):
    """Minimal polynomial on one cyclic subspace, with Krylov certificate."""
    v = modes[:,k]
    K = v
    for n in range(1,37):
        v = H*v
        K = K.row_join(v)
        null = K.nullspace()
        if null:
            return s.Poly(sum(t*x**i for i,t in enumerate(null[0])),x)
    raise ArithmeticError


def core(coeff):
    return W*s.Matrix([coeff.get(k,0) for k in range(8)])


def skew(z):
    # i X_d Z_k in the actual native order of the core vertices
    return s.Matrix([s.expand(s.I*sum(parity(k&a)*z[vertices.index(a^d)].conjugate()*z[j]
                             for j,a in enumerate(vertices))) for d,k,g in LABELS])


def weights(z):
    r = skew(z)
    if r.dot(r) == 0:
        raise ValueError('no skew signal')
    return r.applyfunc(lambda y:s.cancel(y*y/r.dot(r)))


def loads(w):
    return s.Matrix([sum(w[j] for j,(_,_,h) in enumerate(LABELS) if h==g)
                     for g in range(7)])


def subpowers(w):
    return s.Matrix([sum(w[j] for j,(_,h,_) in enumerate(LABELS) if h==k)
                     for k in range(1,8)])


def currents(z):
    B = E.T*H*E
    return {(vertices[i],vertices[j]): -2*s.im(z[i].conjugate()*B[i,j]*z[j])
            for i,j in combinations(range(8),2) if B[i,j]}


def slopes(z):
    # At zero with all non-core amplitudes initially zero.
    dz = -s.I*E.T*H*E*z
    r = skew(z)
    dr = skew(z+dz)-r-skew(dz)
    return (2*r.multiply_elementwise(dr)/r.dot(r)
            -2*r.dot(dr)*weights(z)/r.dot(r))


def cost(w):
    u = loads(w)
    return w.dot(w), u.dot(u)/4


# Prepared examples, all unnormalized. Readings are normalized only after squaring.
sharp = core({0:1, 1:s.I, 2:(1+s.I)/s.sqrt(2), 4:(-1+s.I)/s.sqrt(2)})
seed = core({0:s.I, 1:1, 2:1, 4:1})
flat = seed+core({7:1+s.I})
mixed = sum((weights(core({a:1,b:s.I})) for a,b in combinations(W4,2)),s.zeros(28,1))/6


def report():
    print('Stationary sectors, one representative per grade')
    for k in (0,1,3,7):
        print(k.bit_count(),poly(k).as_expr())
    print('7-by-7 incidence (columns k=1..7)')
    print(incidence)
    for label,w in [('scalar plus equal polar',weights(seed)),
                   ('sharp four-mode bound',weights(sharp)),
                   ('six incoherent preparations',mixed),
                   ('prepared with parity',weights(flat))]:
        print(label, 'active',sum(y!=0 for y in w),
              'direct / redistributed costs', cost(w))
        print('weights by k', list(subpowers(w)))
        print('weights by norm', list(loads(w)))
    print('Core bond currents for prepared flat state (cube labels)',currents(flat))
    print('Slopes of normalized channel shares, by k',list(subpowers(slopes(flat))))
    print('Caveat: direct costs use normalized skew powers. They are not SST coefficients.')
    with open('channels.csv','w',newline='',encoding='ascii') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['d','k','norm','seed','sharp','mixed','with_parity','slope_with_parity'])
        for (d,k,g),*vals in zip(LABELS,weights(seed),weights(sharp),mixed,weights(flat),slopes(flat)):
            out.writerow([format(d,'03b'),format(k,'03b'),gf.label(gf.F8_STAR[g]),*vals])


if __name__ == '__main__':
    report()
