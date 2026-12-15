"""Study 16. Trigram pairs, the common mode and the two orientations of each line."""
from pathlib import Path
from itertools import product
import csv
import sys
import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'origin-controls'))
import control as c

# GF(8) = GF(2)[b]/(b^3+b^2+1). GF(64) = GF(8)[w]/(w^2+w+1).
# A field element is encoded by the two polynomial-basis coefficients A + w*B.
def mul8(a,b):
    z = 0
    for _ in range(3):
        if b&1:
            z ^= a
        b >>= 1
        a = (a<<1) ^ (13 if a&4 else 0)
    return z


def mul(x,y):
    a,b = x&7,x>>3
    d,e = y&7,y>>3
    be = mul8(b,e)
    return (mul8(a,d)^be) | ((mul8(a,e)^mul8(b,d)^be)<<3)


def power(x,n):
    ans = 1
    while n:
        if n&1:
            ans = mul(ans,x)
        n >>= 1
        x = mul(x,x)
    return ans


def trace(x):
    return x^power(x,2)^power(x,4)


def trigram(k,b=2):
    return (b if k&4 else 0) ^ (power(b,2) if k&2 else 0) ^ (power(b,4) if k&1 else 0)


def field(a,b,seed=2):
    return trigram(a,seed) | (trigram(b,seed)<<3)


def dot(a,b):
    return (a&b).bit_count()%2


def rotate(k):
    # Bit strings are listed bottom to top. Thunder 100 goes to Water 010.
    return (k>>1) | ((k&1)<<2)


def shared(a,b,u=7):
    return bool({a,b,a^b}&{0,u})


def normal(a,b):
    if 0 in (a,b,a^b):
        return None
    n, = [k for k in range(1,8) if dot(k,a)==dot(k,b)==0]
    return n


W = 8
# Match Proof 35's t by its cubic and choose the conjugate with t^27=b.
ROOTS = [t for t in range(64) if power(t,3)^power(t,2)^t^W==0]
T, = [t for t in ROOTS if power(t,27)==2]
LOG = {power(T,i):i for i in range(63)}
PAIRS = list(product(range(8),repeat=2))
TRIG = ['Earth','Mountain','Water','Wind','Thunder','Fire','Lake','Heaven']


def index(a,b,seed=2):
    x = field(a,b,seed)
    return LOG[x]%21 if x else None


def raw_index(a,b):
    # Direct paired-line coordinates, before conversion into the field power basis.
    v = tuple(int(bool(a&k))+2*int(bool(b&k)) for k in (4,2,1))
    return c.prev.LABELS.index(c.prev.o.normalize(v)) if any(v) else None


ORBIT = {i:[(a,b) for a,b in PAIRS if index(a,b)==i] for i in range(21)}
REP = [ORBIT[i][0] for i in range(21)]
NORMAL = [normal(a,b) for a,b in REP]
SWAP = np.arange(21)*8%21
TURN = np.arange(21)*16%21
M = frozenset(c.M)
MATE = frozenset((8*i)%21 for i in M)
# Select one of each exchanged pair. Extend M by the other three i=1 mod 3
# labels missing from M, preserving the line rotation. This extension is a choice.
ARM = M | {i for i in range(1,21,3) if i not in MATE}


def mask(u,arm=ARM):
    return np.array([int(i in arm and dot(u,NORMAL[i])) for i in range(21)],int)


def recipe(word):
    bits = c.DECODE@word%2
    if not np.array_equal(c.ENC@bits%2,word):
        raise ValueError('outside the 17-control code')
    return [c.F[j] for j in np.flatnonzero(bits)]


def operators(u):
    # 22 orthonormal orbit sums. Last coordinate is Earth/Earth.
    I = sp.eye(22)
    f = sp.Matrix([sp.sqrt(3) if n is None else 0 for n in NORMAL]+[3])
    common = f*f.T/30
    v = I[:,21]-f/sp.sqrt(30)
    # Choose coordinates in f-perp without silently deleting the zero record.
    house = I-v*v.T/(1-3/sp.sqrt(30))
    Y = sp.eye(22)
    for i in ARM:
        j = int(SWAP[i])
        # Column i becomes the odd difference, column j the even sum.
        Y[i,i]=Y[i,j]=Y[j,j]=1/sp.sqrt(2)
        Y[j,i]=-1/sp.sqrt(2)
    J = I[:,[int(i) for i in SWAP]+[21]]
    Q = sp.diag(*[int(shared(a,b,u)) for a,b in REP],1)
    S = Q+(I-Q)*J
    P = (I+S)/2
    return house,Y,common,Q,P,S,J


def save():
    print('Cubic roots',ROOTS,'selected t',T,'t^27',power(T,27))
    print('M',sorted(M),'partner',sorted(MATE),'chosen half',sorted(ARM))
    print('Fixed positions under swap', [i for i in range(21) if i==SWAP[i]])
    print('Fixed positions under rotation', [i for i in range(21) if i==TURN[i]])
    print('Raw label exterior',sorted({raw_index(a,b) for a,b in PAIRS if not shared(a,b)}))
    print('Normal basis exterior',sorted(M|MATE))
    with (ROOT/'hexagrams.csv').open('w',newline='') as f:
        out = csv.writer(f,lineterminator='\n')
        out.writerow(['lines_bottom_up','lower','upper','paired_digits','height','direct_position',
                      'field_position','swap_position','normal_bits','shared_111','sector'])
        for a,b in PAIRS:
            i = index(a,b)
            n = normal(a,b)
            digits = ''.join(str(2*int(bool(a&k))+int(bool(b&k))) for k in (4,2,1))
            sector = 'zero' if i is None else 'M' if i in M else '2M' if i in MATE else 'shared'
            out.writerow([f'{a:03b}{b:03b}',TRIG[a],TRIG[b],digits,a|b,raw_index(a,b),i,
                          SWAP[i] if i is not None else None,f'{n:03b}' if n else '',int(shared(a,b)),sector])
    with (ROOT/'orientation.csv').open('w',newline='') as f:
        out = csv.writer(f,lineterminator='\n')
        out.writerow(['axis','bits','normal','odd_slot','even_slot','odd_mask_shifts','partner_mask_shifts'])
        for u in range(1,8):
            z = mask(u)
            a,b = [' '.join(map(str,recipe(v))) for v in (z,z[SWAP])]
            print(TRIG[u],list(map(int,np.flatnonzero(z))),'controls',a,'partner controls',b)
            for i in np.flatnonzero(z):
                out.writerow([TRIG[u],f'{u:03b}',f'{NORMAL[i]:03b}',i,SWAP[i],a,b])


if __name__=='__main__':
    save()
