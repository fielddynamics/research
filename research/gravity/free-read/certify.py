"""Integer Taylor and residual certificate for scalar samples on the real 216-site graph."""
from fractions import Fraction as Q
from functools import cache
from math import factorial
import numpy as np
import ring as r

SCALE = 10**50
DEN = 10**35
DT = 157079632679489661923132169163975144
N = 120
INV_SCALE = 10**16


def atan(q):
    terms = [Q((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(31)]
    return sorted([sum(terms),sum(terms[:-1])])


def bounds():
    a,b = atan(5)
    c,d = atan(239)
    t = Q(DT,DEN)
    assert t < 8*a-2*d < 8*b-2*c < t+Q(1,DEN)
    assert int(abs(r.graph()).sum(axis=1).max()) == 126
    assert 14*t < 22
    # One real or imaginary component rounded down by <1/SCALE in each coordinate.
    # Each error contributes to later terms by at most exp(22) < 3^22.
    rounding = Q(21*N*3**22,SCALE)
    remainder = Q(22**(N+1),factorial(N+1))
    timing = Q(14,DEN)
    # Induct from a unit row; the current approximation always has norm below two.
    row_error = 42*(rounding+2*(remainder+timing))
    assert row_error < 1
    # Use sqrt(12)<4 for the unnormalized input.
    assert 4*row_error < Q(1,10**28)
    return row_error


@cache
def fixed_rows(unit):
    """Rows at j*pi/2 for j=1,...,42. Integer real/imag parts with common denominator."""
    bounds()
    K = r.graph()
    ids, cols = K.nonzero()
    start = np.flatnonzero(np.r_[True, ids[1:]!=ids[:-1]])
    weights = K[ids,cols].astype(object)
    assert len(start) == 216 and np.array_equal(ids[start], np.arange(216))
    re = np.zeros(216,dtype=object)
    im = re.copy()
    re[72*unit] = SCALE
    ar, ai = [], []
    table = (r.LOAD@r.E).astype(object)
    for _ in range(42):
        tr, ti = re.copy(), im.copy()
        for j in range(1,N+1):
            denom = 9*DEN*j
            # Multiply by -i H t / j. H is real symmetric.
            tr, ti = (np.add.reduceat(weights*ti[cols],start)*DT//denom,
                      np.add.reduceat(-weights*tr[cols],start)*DT//denom)
            re += tr
            im += ti
        ar.append(re[:72]@table)
        ai.append(im[:72]@table)
    return np.stack(ar), np.stack(ai)


def certify(unit, stride):
    """Return max row-sum bounds for an approximate inverse and its exact residual."""
    if stride not in (1,2):
        raise ValueError('use half or full pi steps')
    cols = r.echelon(r.jets()[unit]@r.E)
    n = len(cols)
    ar, ai = [a[stride-1::stride][:n,cols] for a in fixed_rows(unit)]
    # Floating point proposes a witness. The integer checks decide acceptance.
    approx = np.linalg.inv((ar.astype(float)+1j*ai.astype(float))/float(SCALE))
    br, bi = [np.rint(part*INV_SCALE).astype(object) for part in (approx.real,approx.imag)]
    br, bi = [np.vectorize(int,otypes=[object])(v) for v in (br,bi)]
    assert all(type(x) is int for x in (br[0,0],bi[0,0],ar[0,0],ai[0,0]))
    rr = np.eye(n,dtype=object)*(INV_SCALE*SCALE)-br@ar+bi@ai
    ri = -br@ai-bi@ar
    residual = Q(max((abs(rr)+abs(ri)).sum(axis=1)),INV_SCALE*SCALE)
    norm = Q(max((abs(br)+abs(bi)).sum(axis=1)),INV_SCALE)
    full = residual+norm*n*Q(1,10**28)
    assert full < Q(1,10**6)
    return n, norm, full


if __name__ == '__main__':
    print('Maximum row error',float(bounds()))
    for j in range(3):
        for stride in (1,2):
            n, norm, err = certify(j,stride)
            print('unit',j,'stride',stride,'minor',n,'inverse norm bound',float(norm),
                  'residual upper bound',float(err))
