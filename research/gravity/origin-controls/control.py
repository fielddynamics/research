"""Study 15. Two roles for the 17 positions retained by Proof 35's E."""
from pathlib import Path
import csv
import sys
from itertools import permutations, product
from collections import Counter

import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'sign-averaging'))
import signs as prev
from ring import rank

N = 21
I = np.eye(N,dtype=np.int64)
M = tuple(prev.MIDDLE)
LINE = (0,*M)
F = tuple(i for i in range(N) if i not in M)
G = F[1:]
REV = (-np.arange(N))%N
R = I[REV]
C = np.roll(I,1,axis=0)
E = I[:,F]
# B[k,i] = 1 when scan k sees direction i. T sends chosen shifts to sign bits.
B = np.stack([(1-prev.pattern(w))//2 for w in prev.FLIPS])
T = B.T
H = np.array([[(8|prev.label(i))>>j&1 for i in range(N)] for j in (3,2,1,0)],dtype=np.int64)
HREV = H@R
ENC = T@E
SAME = E.T@ENC
BACK = E.T@R@ENC


def inverse(A):
    """Invert in GF(2), returning an integer array with entries 0 and 1."""
    return np.array(sp.Matrix(A).inv_mod(2),dtype=np.int64)


# Solve the four parity checks on the omitted, reflected positions.
FILL = (R@E+R@I[:,M]@inverse(HREV[:,M])@H@R@E)%2
# On the code T^2 undoes T. Add a kernel vector to zero all four forbidden shifts.
LIFT = (I+HREV.T@inverse(HREV[:,M].T)@I[:,M].T)%2
DECODE = E.T@LIFT@T@T%2
FEEDBACK = DECODE@C@ENC%2


def cyclic(mask):
    return sum(np.roll(I,k,axis=0) for k in mask)


def charts():
    """Rebase every candidate flag on the same line by moving its marked point to 0."""
    for d in LINE:
        mask = sorted((i-d)%N for i in LINE if i!=d)
        J = I[:,[i for i in range(N) if i not in mask]]
        A = cyclic(mask)
        yield (d, ' '.join(map(str,mask)),int(sorted(4*i%N for i in mask)==mask),
               rank(A,2),rank(A@J,2),rank(J.T@A@J,2),rank(J.T@R@A@J,2),
               int(sp.Matrix(J.T@R@A@J).det()))


def pack_columns(A):
    return (1<<np.arange(A.shape[0]))@A


def best_tagging():
    """Minimize peak then sum for Study 14's fixed Paley tags and 17 allowed controls."""
    choices = np.array(list(product(range(6),repeat=7)),np.int8)
    codes = np.zeros((len(choices),24),np.int32)
    bit = pack_columns(DECODE).astype(np.int32)
    negatives = (1-prev.H)//2
    for j,group in enumerate(prev.GROUPS):
        orders = np.array(list(permutations(group)))
        contribution = np.zeros((6,24),np.int32)
        for k in range(3):
            contribution ^= (negatives[:,orders[:,k]].T*bit[j+7*k]).astype(np.int32)
        codes ^= contribution[choices[:,j]]
    # Reorient rows of odd weight. This commutes with permutation of each triple.
    codes ^= (negatives[:,prev.TAGS!=0].sum(axis=1)%2*int(np.bitwise_xor.reduce(bit))).astype(np.int32)
    weights = np.array([i.bit_count() for i in range(1<<17)],dtype=np.uint8)[codes]
    peak,total = weights.max(axis=1),weights.sum(axis=1)
    i = np.lexsort((total,peak))[0]
    return tuple(map(int,choices[i])),int(peak[i]),int(total[i]),int(sum(peak==peak[i]))


def control_rows(choice):
    return ((1-prev.schedule(choice))//2)@DECODE.T%2


def cycles():
    """Enumerate every orbit on 17-bit control words, independently of the rank formula."""
    states = np.arange(1<<17)
    successor = np.zeros(len(states),dtype=np.int64)
    for j,image in enumerate(pack_columns(FEEDBACK)):
        successor ^= ((states>>j)&1)*image
    seen = np.zeros(len(states),bool)
    lengths = Counter()
    for start in states:
        if seen[start]:
            continue
        k,n = start,0
        while not seen[k]:
            seen[k] = True
            k = successor[k]
            n += 1
        if start!=k:
            raise ArithmeticError('failed to return to the same word')
        lengths[n] += 1
    return dict(sorted(lengths.items()))


def steps():
    """Trace of the intersection and number of direct advances at every stride."""
    P = E@E.T
    for k in range(N):
        J = np.roll(I,k,axis=0)
        advance = DECODE@J@ENC%2
        counts = advance.sum(axis=0)
        active = I.copy()
        sizes = [N]
        for _ in range(N):
            active = P@J@active
            sizes.append(int(active.sum()))
        yield (k,len(set(M)&{(a+k)%N for a in M}),int(sum(counts==1)),
               int(sum(counts==8)),int(sum(counts==11)),*sizes)


def save():
    print('Middle',M,'retained',F,'reflected omissions',sorted(map(int,REV[list(M)])))
    print('Check labels on M, forward and reversed')
    print(H[:,M])
    print(HREV[:,M])
    for name,A in [('control',T),('retained inputs',ENC),('same read',SAME),('reverse read',BACK)]:
        extra = ('integer determinant',int(sp.Matrix(A).det())) if A.shape[0]==A.shape[1] else ()
        print(name,'binary rank',rank(A,2),*extra)
    print('Orbit lengths and counts',cycles())
    with (ROOT/'steps.csv').open('w',newline='') as f:
        out = csv.writer(f,lineterminator='\n')
        out.writerow(['stride','overlap','direct','weight8','weight11',*[f'after{i}' for i in range(22)]])
        out.writerows(steps())
    with (ROOT/'anchors.csv').open('w',newline='') as f:
        out = csv.writer(f,lineterminator='\n')
        out.writerow(['anchor','middle','fixed_by_fourth_power','all_controls','retained_controls','same_read','reverse_read','reverse_det'])
        out.writerows(charts())
    with (ROOT/'feedback.csv').open('w',newline='') as f:
        out = csv.writer(f,lineterminator='\n')
        out.writerow(['shift','successor','equivalent_retained_shifts'])
        for i,k in enumerate(F):
            out.writerow([k,(k+1)%N,' '.join(str(F[j]) for j in np.flatnonzero(FEEDBACK[:,i]))])
    choice,peak,total,n = best_tagging()
    print('Fixed Study 14 schedule, peak and sum',control_rows(prev.CHOICE).sum(axis=1).max(),control_rows(prev.CHOICE).sum())
    print('Retagged within triples, peak and sum',choice,peak,total,'assignments attaining peak',n)
    with (ROOT/'controls.csv').open('w',newline='') as f:
        out = csv.writer(f,lineterminator='\n')
        out.writerow(['setting','count','shift_indices',*[f's{j}' for j in range(N)]])
        for i,(bits,signs) in enumerate(zip(control_rows(choice),prev.schedule(choice))):
            out.writerow([i,bits.sum(),' '.join(str(F[j]) for j in np.flatnonzero(bits)),*signs])


if __name__=='__main__':
    save()
