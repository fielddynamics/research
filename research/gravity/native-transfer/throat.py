"""One Field Origin. Separate occupation exchange from directional outflow.

The 36-coordinate uniform cell, Stage VIII outlet, and aperture gain are
combined here as an explicit conditional experiment. The scalar and polar
origin coordinates vanish on both trajectories tested below.
"""
import sympy as s
import native as m

I, R = s.I, s.Rational
H = s.Matrix(m.H)
A, B = map(s.Matrix, (m.A, m.B))
Y, Z = (s.Matrix(m.E[group].T) for group in (m.cell.base[:4], m.cell.base[4:]))
LA, LB = A.row_join(Y), B.row_join(Z)
C = LA.T*H*LB
V = LA*C*LB.T + LB*C.T*LA.T
H0 = H-V
row, col, rev = map(s.Matrix, (m.ROW,m.COL,m.REV))
read = s.eye(12).row_join(row.T)
v, w = map(s.Matrix, (m.v,m.w))
central = Y*Y.T+Z*Z.T
polar = s.eye(4)-s.ones(4)/4
P = Y*polar*Y.T+Z*polar*Z.T
gamma = R(1,2)


def inner(x,y):
    return s.expand((x.H*y)[0])


def overlap(x):
    return inner(x,V*x)/2


def outlet(x):
    return 2*gamma*inner(x,P*x)


# The Stage VIII equal-drive solution. Dividing by sqrt(norm) makes
# the drive unit length. q is written without its common 1/sqrt(2).
q = s.Matrix(m.cell.A)*s.Matrix([1,I,0])
force = (A+B)*(row.T/3+col.T)*q
norm = inner(force,force)
u, b, c = -R(19,60)-I/5,-R(17,60)-3*I/5,R(8,5)+4*I/5
state = (A+B)*(u*row.T+b*col.T)*q + c*(Y+Z)*q
c0 = R(59,308)
# Choose the drive intensity so the inherited t-scale=1 gain is unity.
# This is an operating-point construction, not a predicted drive.
drive_squared = s.cancel(c0*norm/overlap(state))


def gain(x):
    return 2*x/(c0+abs(x))


def ring_inflows():
    for a in (A,B):
        for j in range(4):
            mask = a*s.diag(*list(row[j,:]))*a.T
            yield s.simplify(2*s.im(inner(central*state,H*mask*state))/norm)


def core_moment():
    # Use the eight actual central tile centroids, in reference order.
    moment = s.zeros(3,1)
    for i,j in m.permutations(range(8),2):
        if i>=j:
            continue
        a,b = m.cell.base[i],m.cell.base[j]
        j_ab = 2*H[a,b]*s.im(s.conjugate(state[a])*state[b])/norm
        moment += j_ab*s.Matrix(m.cell.S[i]).cross(s.Matrix(m.cell.S[j]))/9
    return moment


def report():
    print('Uniform cross kernel (nonzero entries, rank)',sum(x!=0 for x in C),C.rank())
    print('Pure signed start, exchange gain without background',gain(overlap(v)))
    print('Unit drive, flux into core by ring',list(ring_inflows()))
    print('Unit drive, directional outlet flux',outlet(state)/norm)
    print('Unit drive, core angular moment norm',core_moment().norm())
    print('Unit drive, registered overlap',overlap(state)/norm)
    print('Matched drive squared',drive_squared)
    print('Matched outlet flux with or without contrast',drive_squared*outlet(state)/norm)


if __name__=='__main__':
    report()
