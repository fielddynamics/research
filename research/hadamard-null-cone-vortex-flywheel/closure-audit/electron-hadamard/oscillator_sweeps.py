"""Exact integer certificates for the oscillator, clock, and Walsh sweeps."""
from itertools import product
from fractions import Fraction
import numpy as np

import hierarchy as h
from hadamard_closure import save


def walsh(n):
    return np.array([[(-1)**((i & j).bit_count()) for j in range(n)]
                     for i in range(n)], dtype=np.int64)


I = np.eye(4, dtype=np.int64)
J = np.ones_like(I)
M3 = J-I                    # 3 times the other-three mean
R2 = J-2*I                  # twice the antipodal return
GAUGE = np.diag([-1, 1, 1, 1])
SWAP = I[[0, 2, 1, 3]]
H = walsh(4)
H64 = walsh(64)
X = np.array([[0, 1], [1, 0]])
CUBE = np.kron(X, M3)
# Even-parity vertices (0,a1,a0) with first bit replaced by a1 XOR a0.
CORNERS = np.array([0, 5, 6, 3, 7, 2, 1, 4])
LIFT = I[h.XOR]
WEIGHT = np.count_nonzero(h.DIGITS, axis=1)


def clock_read(return_op):
    """Convert the clock return to the spectral kernel's ordinary bit order."""
    return -SWAP @ GAUGE @ return_op @ GAUGE


def tensor3(a,b,c):
    return np.kron(a,np.kron(b,c))


def sweeps(local, order=(0,1,2)):
    """Column convention. Each factor acts on all 16 parallel four-port lines."""
    if sorted(order) != [0,1,2]:
        raise ValueError('Each digit must be read once')
    total = np.eye(64, dtype=local.dtype)
    for d in order:
        total = tensor3(*(local if i==d else I for i in range(3))) @ total
    return total


def bridge27(signed):
    """27 times the three-digit bridge for the other-three mean or its magnitude."""
    return (-1 if signed else 1)**WEIGHT * 3**(3-WEIGHT)


def spectral_tick(x, bridge):
    z = ((x @ H64)*bridge) @ H64 / 64
    return np.where(z<0,-1,1)


def divide_exact(a,n):
    if np.any(a % n):
        raise ArithmeticError('Non-integral quotient')
    return a//n


def response27():
    """27 times the 64 mean-normalized word coefficients, in port Walsh coordinates."""
    # HIST27 stores 27 A_k A_j A_i. Port change of basis uses H/2 twice.
    z = (sweeps(H) @ h.HIST27.reshape(64,16)).reshape(64,4,4)
    return divide_exact(H @ z @ H,64*4)


def factors3():
    """Four independently predicted single-letter blocks in port coordinates."""
    f = np.zeros((4,4,4), dtype=int)
    f[0,0,0] = 3
    for i,j in product(range(1,4),repeat=2):
        f[i^j,i,j] = 1
    return f


def spectrum_rows():
    for digits,block in zip(h.DIGITS,response27()):
        yield dict(word=''.join(map(str,digits)),dc27=block[0,0],
                   contrast_rank=np.count_nonzero(block[1:,1:]),
                   **{f'axis{i}_out': int(np.argmax(block[:,i])) if block[:,i].any()
                      else '-' for i in (1,2,3)})


def compare_signs():
    """Same equilibrium grid as conserved.py, using the native signed contrast ratio."""
    import conserved as c
    for n in (1,3):
        gain = Fraction(-1,3**n)
        k = h.kernel(gain)
        for g in np.linspace(1.,2.,11):
            rates = []
            residual = 0.
            for imbalance,phase in product(np.linspace(0.,1.,11),np.linspace(0.,np.pi/3,13)):
                x = c.state(g,imbalance,phase)
                residual = max(residual,np.linalg.norm(c.flow(x,k,g)))
                rates.append(c.growth(x,k,g))
            yield dict(contrast=str(gain),coupling=g,total=len(rates),
                       growing=sum(r>1e-7 for r in rates),worst=max(rates),residual=residual)


if __name__=='__main__':
    rows = list(spectrum_rows())
    save('walsh_routes.csv',rows)
    print('Clock read H4:',np.array_equal(clock_read(R2),H))
    print('Three sweeps H64:',np.array_equal(sweeps(H),H64))
    print('Polar rank histogram:',np.bincount([r['contrast_rank'] for r in rows]))
    b = response27()
    print('Sum of coefficient Gram matrices x729:\n',(b.transpose(0,2,1)@b).sum(axis=0))
    print('Active words per input:',np.count_nonzero(b,axis=(0,1)))
    grid = list(compare_signs())
    save('signed_summary.csv',grid)
    for label in ['-1/3','-1/27']:
        subset = [r for r in grid if r['contrast']==label]
        print(label,'growing',sum(r['growing'] for r in subset),'of',sum(r['total'] for r in subset),
              'peak',max(r['worst'] for r in subset),'residual',max(r['residual'] for r in subset))
