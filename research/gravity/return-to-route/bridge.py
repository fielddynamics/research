"""Exact, equal-weight construction in Proof 35's frequency coordinates."""
import csv
from functools import cache
from collections import Counter
from itertools import product
from pathlib import Path

import sympy as sp

F = range(4)
M = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))
I = sp.eye(4)
P = sp.ones(4)/4
J = sp.diag(-1, 1, 1, 1)
R = 2*P-I
H = -J*R*J
# The trace convention in Proof 35 exchanges rows 2,3 of H (zero based).
W = sp.Matrix(4, 4, lambda a,b: (-1)**(M[a][b] >> 1))/2
V = tuple(product(F, repeat=3))


def kron(*xs):
    return sp.kronecker_product(*xs)


def permutation(labels, f):
    idx = {v:i for i,v in enumerate(labels)}
    cols = [idx[f(v)] for v in labels]
    if len(set(cols)) != len(idx):
        raise ValueError('not a permutation')
    return sp.MutableSparseMatrix(len(idx),len(idx),{(j,i):1 for i,j in enumerate(cols)})


def shift(r):
    return permutation(F, lambda v:v^r)


def turn(k):
    return permutation(F, lambda v:M[k][v])


def wire():
    # Proof 31 section 5 on two active slots, in address coordinates.
    return kron(I,I-P) + kron(R,P)


@cache
def anchored(r):
    # Active slots in order (target, control). Move the zero reference jointly.
    q = kron(shift(r),shift(r))*kron(W,W)
    return q*wire()*q.T


@cache
def phase():
    B = kron(J,J)
    for r in F:
        B = B*anchored(r)
    return B


@cache
def add_pair():
    h = kron(H,I)
    return h*phase()*h


@cache
def fan():
    add_bc = kron(I,add_pair())
    swap = permutation(V, lambda v:(v[1],v[0],v[2]))
    add_ac = swap*add_bc*swap.T
    return add_ac*add_bc


@cache
def circuit(k):
    # Reroute output ports only after the two additions are finished.
    rotate = permutation(V, lambda v:(v[2],v[0],v[1]))
    return kron(turn(k),I,I)*rotate*fan()


def step(v, k=2, i=1, j=1):
    a,b,c = v
    return M[k][c], a^M[i][c], b^M[j][c]


def point(v):
    last = next(x for x in v[::-1] if x)
    return tuple(M[M[last][last]][x] for x in v)


POINTS = tuple(v for v in V[1:] if point(v)==v)


def cycles(f):
    seen, out = set(), []
    for start in ((1,0,0),)+POINTS:
        if start in seen:
            continue
        cur, path = start, []
        while cur not in seen:
            seen.add(cur)
            path.append(cur)
            cur = point(f(cur))
        if cur != start:
            raise ValueError('not a permutation of directions')
        out.append(path)
    return out


def schedules():
    for i,j,k in product((1,2,3),repeat=3):
        paths = cycles(lambda v:step(v,k,i,j))
        periods = tuple(sorted(map(len,paths)))
        mask = tuple(n for n,(_,b,c) in enumerate(paths[0]) if b and not c)
        yield i,j,k,periods,mask if periods==(21,) else ()


def overlaps(i,j,k,n=5,reverse=False):
    base = {v for v in POINTS if v[1] and not v[2]}
    current = base
    out = []
    for _ in range(n):
        if reverse:
            current = {tuple(M[x][x] for x in v) for v in current}
        current = {point(step(v,k,i,j)) for v in current}
        out.append(len(current & base))
    return tuple(out)


def report():
    counts = Counter()
    with Path(__file__).with_name('schedules.csv').open('w',newline='') as f:
        out = csv.writer(f,lineterminator='\n')
        out.writerow(['i','j','k','cycle_lengths','middle_positions_for_single_cycle', 'overlap_1_to_5'])
        for i,j,k,periods,mask in schedules():
            counts[periods,mask,overlaps(i,j,k)] += 1
            out.writerow([i,j,k,'+'.join(map(str,periods)), ' '.join(map(str,mask)), ' '.join(map(str,overlaps(i,j,k)))])
    for (periods,mask,history),n in sorted(counts.items()):
        print(f'{n:2d} schedules   lengths {periods}   overlaps {history}   middle {mask or "-"}')
    with Path(__file__).with_name('diagnostic.csv').open('w',newline='') as f:
        out = csv.writer(f,lineterminator='\n')
        out.writerow(['reverse','i','j','k','lower_equal_3','overlap_4','overlap_5','passes'])
        signatures = Counter()
        for rev in (False,True):
            for i,j,k,_,_ in schedules():
                m,n = overlaps(i,j,k,reverse=rev)[3:]
                signature = (int(i==j),int(m==0),int(n==0))
                signatures[signature] += 1
                out.writerow([int(rev),i,j,k,int(i==j),m,n,int(all(signature))])
    print('Three binary observations (equality, zero at four, zero at five)')
    for signature,n in sorted(signatures.items()):
        print(signature,n)
    for k in (1,2,3):
        A = circuit(k)
        expected = permutation(V,lambda v:step(v,k))
        if A != expected:
            raise ArithmeticError('construction mismatch')
        print(f'k={k}  exact agreement on all 64 inputs, projective periods',
              sorted(map(len,cycles(lambda v:step(v,k)))))


if __name__ == '__main__':
    report()
