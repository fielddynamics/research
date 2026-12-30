"""A signed suffix lift and its energy concentrations in Study 19."""
from itertools import permutations, product
import numpy as np
from child_depth import mesh
from reference.gfd64.model import D, T, parity, chi, index
from folded import C, G, I, J, K


def tile(word):
    """Transport original affine corner labels. Integer coordinates in units 1/(2n)."""
    a,*digits = word
    corner = {j:(2**len(digits))*T[j] for j in D if j!=a}
    for x in digits:
        if x==a:
            corner = {j:sum(q for h,q in corner.items() if h!=j)//2 for j in corner}
        else:
            corner = {j:(q+corner[x])//2 for j,q in corner.items()}
    return tuple(sorted(tuple(pt) for pt in corner.values()))


def lift(depth, geometry):
    """D with unnormalized integer columns in the physical mesh order."""
    n = 2**depth
    assign = {tri:i for i,tri in enumerate(geometry[:16*n*n])}
    assert len(assign)==16*n*n
    out = np.zeros((32*n*n+4,4),int)
    used = set()
    for word in product(D,repeat=depth+2):
        face,c,*_,u,last = word
        i = assign[tile(word)]
        assert i//(n*n)==4*face+c and i not in used
        used.add(i)
        out[i,c] = chi[index[face,u,last]]
    out[16*n*n:-4] = out[:16*n*n]
    return out


def covariance(D2, geom):
    lookup = {tri:i for i,tri in enumerate(geom)}
    for p in permutations(D):
        rot = T[list(p)].T@T
        dest = [lookup[tuple(sorted(tuple(rot@pt//4) for pt in tri))] for tri in geom]
        assert np.array_equal(D2[dest]@(parity(p)*I[:,p]), D2[:-4])


def check(depth):
    Hn,geom = mesh(depth)
    n = 2**depth
    A = lift(depth,geom)
    norm2 = 3*n*n
    def gram(Z, factor):
        assert np.array_equal(Z.T@Z, factor*I)
    gram(A,norm2)
    assert not np.any(A[:-4].reshape(-1,4,4).sum(1))
    if depth==2:
        covariance(A,geom)
        assert np.array_equal(Hn@A,24*A)
        assert np.array_equal(Hn@A - n*A@K, n*A@(I+J))
        print('PASS depth 2 signed four-face action, all 24 tip permutations and scalar energy 6')
    outer = Hn.diagonal()==2*n
    B = A*outer[:,None]
    Y = A-B
    gram(B,12*n)
    gram(Y,3*n*(n-4))
    assert np.array_equal(Hn@A, n*((n+2)*B+4*Y))
    assert np.array_equal(A.T@(Hn@A), norm2*(8*n-8)*I)
    gram(Hn@A-(8*n-8)*A, norm2*4*(n-4)*(n-2)**2)
    # One-step projection of the time derivative, clearing the factor 2n.
    projected = (Hn@A)[:-4].reshape(-1,4,4).sum(1)
    assert not np.any((Hn@A)[-4:])
    gram(projected,12*n*n*(n-2)**2*(n-4))
    Rn = Hn@Y-4*n*Y
    gram(Rn, 12*n*n*(n-4))
    assert not np.any(A.T@Rn)
    assert np.array_equal(Hn@B - n*(n+2)*B, -Rn)
    if depth>2:
        print(f'PASS depth {depth}, outer fraction {4/n:g}, mean {8-8/n:g}, '
              f'first parent power {(n-2)**2*(n-4)/n**2:g}, '
              f'interior RMS energy width {2/np.sqrt(n):.9f}')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    assert np.array_equal(C.T@G,24*I)
    for depth in (2,3,4):
        check(depth)
