"""Exact transfer functions and a seven-receiver observability certificate."""
from itertools import product
from functools import lru_cache
import numpy as np
import sympy as s
import cube_read as c

Z = s.symbols('z')
TYPES = ['one type','two and zero','two with repeat','all distinct']
SAMPLES = (3,7,11)  # units of pi/2. First common return, then every 2*pi.


@lru_cache(None)
def resolvent(q):
    """Opposite-corner resolvent of the scaled polar graph, time theta=t/3."""
    m = [s.Matrix(c.base.factors3()[p,1:,1:]) for p in q]
    v = s.ones(3,1)
    value = 0
    for signs in product([-1,1],repeat=3):
        g = sum((a*b for a,b in zip(signs,m)),s.zeros(3))
        value += s.prod(signs)*(v.T*(Z*s.eye(3)-g).inv()*v)[0]/24
    return s.factor(value)


def reference():
    z = Z
    f = 1/((z*z-1)*(z*z-9))
    return {'uniform':6*f, TYPES[0]:4*f,
            TYPES[1]:2*(3*z*z-1)/(3*(z*z-1)*(z**4-6*z*z+1)),
            TYPES[2]:4/(3*(z*z-1)*(z*z-5)),
            TYPES[3]:2/((z*z-1)*(z*z-4))}


@lru_cache(None)
def derivatives():
    # Imaginary part of exp(-i theta G). Laurent coefficients give G^n.
    x = s.symbols('x')
    return s.Matrix([[3*(-1)**((n+1)//2)*
                      s.series(reference()[k].subs(Z,1/x),x,0,9).coeff(x,n+1)
                      for k in TYPES] for n in (3,5,7)])


def coordinates(phase):
    """Use the same symplectic bit packing for the receiver triples as the ledger."""
    rows,L = c.ledger()
    ids = L.argmax(axis=1)
    reps = ids[phase::3]
    b = (c.base.H64[reps]@L.T).astype(int)
    return b,ids,L[phase::3].astype(int)


def moments(phase):
    b,ids,_ = coordinates(phase)
    idx = [TYPES.index(c.kind(c.WORDS[i])) for i in ids]
    d = np.array(derivatives()).astype(int)
    return s.Matrix(np.vstack([b*row[idx] for row in d]))


def matrix(phase=1,ticks=SAMPLES):
    b,ids,_ = coordinates(phase)
    return np.vstack([b*c.gains(t*np.pi/2)[ids] for t in ticks])


def pooled_observations(outputs,phase=1,ticks=SAMPLES):
    """Each output is the raw opposite-corner address field with common i removed."""
    _,_,pools = coordinates(phase)
    mean = outputs[0].mean(axis=0)/c.gains(ticks[0]*np.pi/2)[0]
    y = np.vstack([pools@out/3-c.gains(t*np.pi/2)[0]*mean
                   for t,out in zip(ticks,outputs)])
    return mean,np.linalg.solve(matrix(phase,ticks),y)


def reconstruct(mean,coeff):
    _,L = c.ledger()
    return mean+c.base.H64@L.T@coeff


def certify():
    # All label permutations act by conjugating axis permutations. All positions
    # are equivalent by cube-axis symmetry. Seven representatives exhaust 64 bins.
    for q in [(0,0,0),(0,0,1),(0,1,1),(1,1,1),(0,1,2),(1,1,2),(1,2,3)]:
        r = resolvent(q)
        if s.cancel(r-reference()[c.kind(q)])!=0:
            raise ArithmeticError(q)
        print('Polar resolvent',q,r)
    print('Three times polar derivatives at orders 3,5,7',derivatives())
    for phase in (0,1,2):
        z = moments(phase)
        det = z.det()
        print('Phase',phase,'exact rank',z.rank(),'determinant',det,
              'factorization',s.factorint(det) if det else '-')
        if det != [0,1,-1][phase]*(2**95*3**11*5**2*7):
            raise ArithmeticError('Moment determinant')
        b,ids,_ = coordinates(phase)
        # Degenerate temporal responses only allow the spatial rank in each class.
        rank_limits = [s.Matrix(b[:,[c.kind(c.WORDS[i])==k for i in ids]]).rank()
                       for k in TYPES]
        print('All-time per-class rank bounds',rank_limits,'total',sum(rank_limits))
    for ticks in [(1,3,5),(3,9,15),SAMPLES]:
        a = matrix(1,ticks)
        print('Tick indices',ticks,'rank',np.linalg.matrix_rank(a),'condition',np.linalg.cond(a))


if __name__=='__main__':
    certify()
