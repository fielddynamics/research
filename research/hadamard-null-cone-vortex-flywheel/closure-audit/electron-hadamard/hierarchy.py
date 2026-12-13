"""Exact four-port reads on 64 words and every nonempty closed support."""
from fractions import Fraction as Q
from itertools import combinations, product
import numpy as np

import reciprocal as r
from hadamard_closure import save

DIGITS = np.array(list(product(range(4),repeat=3)))
XOR = np.bitwise_xor.reduce(DIGITS,axis=1)
TURN = np.array([0,2,3,1])
T = np.array([p^TURN[p^np.arange(4)] for p in range(4)])
P = np.eye(4,dtype=int)[T]
# Integer matrices with the common denominators kept outside each calculation.
A3 = np.eye(4,dtype=int)+P+P@P
F12 = A3.sum(axis=0)
ACTIONS = T[:,DIGITS] @ np.array([16,4,1])
PERMS = np.eye(64,dtype=int)[ACTIONS]
COMMON12 = (np.eye(64,dtype=int)+PERMS+PERMS@PERMS).sum(axis=0)
INDEP1728 = np.kron(np.kron(F12,F12),F12)
HIST27 = A3[DIGITS[:,2]]@A3[DIGITS[:,1]]@A3[DIGITS[:,0]]
ONES = np.ones((4,4),int)
EYE = np.eye(4,dtype=int)


def fibers():
    """Find the orbits from the inherited common-pole turns."""
    seen = set()
    groups = []
    for i in range(64):
        if i in seen:
            continue
        g = {i}
        while True:
            h = g | set(ACTIONS[:,list(g)].flatten())
            if h==g:
                break
            g = h
        groups.append(sorted(map(int,g)))
        seen |= g
    return groups


GROUPS = fibers()


def history(indices):
    """Read a word as three successive pole choices on the same four ports."""
    ids = list(indices)
    if not ids:
        raise ValueError('The empty set cannot define a normalized history law')
    return HIST27[ids].sum(axis=0), 27*len(ids)


def exact_gain(x, denom):
    """Verify isotropy before using one contrast eigenvalue."""
    gain = Q(int(np.trace(x))-denom,3*denom)
    if not np.array_equal(4*gain.denominator*x,denom*(
            gain.denominator*ONES+gain.numerator*(4*EYE-ONES))):
        raise ValueError('Anisotropic input')
    return gain


def compressed(labels, independent):
    """Lift a port vector, perform the full read and average over each fiber."""
    lift = EYE[labels]
    if not np.array_equal(lift.T@lift,16*EYE):
        raise ValueError('Need four equally sized fibers')
    op,denom = (INDEP1728,1728) if independent else (COMMON12,12)
    return lift.T@op@lift, 16*denom


def history_rows():
    for n in range(1,7):
        for choice in combinations(range(6),n):
            ids = [i for j in choice for i in GROUPS[j]]
            counts = np.bincount([len(set(DIGITS[i])) for i in ids],minlength=4)
            l,m,d = counts[1:]
            gain = exact_gain(*history(ids))
            if gain != Q(int(27*l+3*m-d),81*len(ids)):
                raise ArithmeticError('Word and matrix counts disagree')
            yield dict(orbits=' '.join(''.join(map(str,DIGITS[GROUPS[j][0]])) for j in choice),
                       size=len(ids), equal=l, two_symbols=m, distinct=d,
                       gain=str(gain), matches_full=(gain==Q(1,27)))


def four_port(gain):
    return r.MEAN + float(gain)*(np.eye(4)-r.MEAN)


def kernel(gain):
    return r.D@np.kron(np.eye(2),four_port(gain))@r.R


if __name__=='__main__':
    rows = list(history_rows())
    save('history_supports.csv',rows)
    for name,labels in [('first',DIGITS[:,0]),('xor',XOR)]:
        for independent in [False,True]:
            print(name, 'independent' if independent else 'shared',
                  exact_gain(*compressed(labels,independent)))
    print('three-pole histories', exact_gain(*history(range(64))))
    print('closed supports matching the full gain',sum(t['matches_full'] for t in rows),'of',len(rows))
