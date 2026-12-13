"""Grade and sweep coordinates of the invariant ledger. Run with python -B."""
from pathlib import Path
import csv
import sys
import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'inventory-read'))
import verify_read as native  # rebuild the exact Stage VII resonance projector


# GF(8), polynomial x^3 + x^2 + 1, then GF(64) = GF(8)[w]/(w^2+w+1).
def product(a, b):
    v = 0
    while b:
        if b & 1:
            v ^= a
        a <<= 1
        if a & 8:
            a ^= 13
        b >>= 1
    return v


def mul(x, y):
    a, b = x
    c, d = y
    return product(a,c)^product(b,d), product(a,d)^product(b,c)^product(b,d)


def power(x, n):
    v = (1,0)
    for _ in range(n):
        v = mul(v,x)
    return v


basis = [power((2,0),n)[0] for n in (1,2,4)]
normal = [int(np.bitwise_xor.reduce([d for i,d in enumerate(basis)
                                     if k & (4>>i)], initial=0, dtype=int))
          for k in range(8)]
assert len(set(normal)) == 8 and normal[7] == 1
phases = [(1,0),(0,1),(1,1)]


def label(a, b):
    x = normal[a],normal[b]
    n, phase = power(x,9),power(x,21)
    assert n[1] == 0
    return normal.index(n[0]), phases.index(phase)


def rotate(a, b):
    return b, a^b


def depth(a, b):
    return 4 - ((a|b) & -(a|b)).bit_length()


words = [(a,b) for a in range(8) for b in range(8)]
groups = {}
for a,b in words[1:]:
    i,j = label(a,b)
    assert label(b,a) == (i,(-j)%3)
    groups.setdefault((i,j),[]).append((a,b))
keys = [(i,j) for i in range(1,8) for j in range(3)]
assert sorted(groups) == keys
for group in groups.values():
    assert len(group) == 3 and set(group) == {rotate(*u) for u in group}
    assert len({depth(*u) for u in group}) == 1
grades = [depth(*groups[key][0]) for key in keys]
assert [grades.count(k) for k in (1,2,3)] == [1,4,16]

# Coefficient per orbit = sum of the three unnormalized Walsh coefficients.
H = sp.Matrix([[(-1)**((a&d).bit_count()+(b&c).bit_count())
                for c,d in words] for a,b in words])
U = sp.Matrix([[int(w in groups[key]) for w in words] for key in keys])
W = U*H
ledger = sp.ones(1,64).col_join(W)
R = sp.eye(64)[:,[words.index(rotate(*w)) for w in words]]
D = sp.diag(64,*([192]*21))
assert ledger*ledger.T == D
assert ledger.T*D.inv()*ledger == (sp.eye(64)+R+R.T)/3
assert ledger*(sp.eye(64)[:,1]-sp.eye(64)[:,words.index(rotate(*words[1]))]) == sp.zeros(22,1)

# Three possible signatures on the original 21 contrasts.
def grade(s):
    return sp.diag(*[s if d == 2 else 1 for d in grades])


turn = sp.eye(21)[:,[keys.index((i,(j+1)%3)) for i,j in keys]]
assert turn**3 == sp.eye(21)
for s in [1,0,-1]:
    A = grade(s)
    traces = [sum(A[k,k] for k in range(j,21,3)) for j in range(3)]
    print('signature',s,'phase traces',traces,'total',A.trace(),'rank',A.rank())
    assert A.trace() == 17+4*s and A.rank() == (17 if s==0 else 21)
assert (turn*grade(0)-grade(0)*turn).rank() == 6
assert grade(-1)**2 == sp.eye(21)
assert grade(0) == (grade(1)+grade(-1))/2

# Take a snapshot with the same origin filter after each phase shift of a
# fixed input. For comparison, inspect repeated filtering of one evolving copy.
reads = [grade(0)*turn**k for k in range(3)]
stack = sp.Matrix.vstack(*reads)
ranks = [stack[:21*k,:].rank() for k in (1,2,3)]
print('independent snapshots',ranks,'serial survival',((grade(0)*turn)**3).rank())
assert ranks == [17,20,21]
assert sp.Matrix.vstack(grade(0),grade(0)*grade(-1)).rank() == 17
decoder = (stack.T*stack).inv()*stack.T
assert decoder*stack == sp.eye(21)
assert (stack.T*stack).is_diagonal()
assert (stack.T*stack).diagonal().tolist()[0].count(1) == 3

# Distinct 16-cell binary inventories that lose their only contrast.
hidden = []
for k,d in enumerate(grades):
    if d != 2:
        continue
    b = (W[k,:].T+sp.ones(64,1))/4
    assert set(b) == {0,1} and sum(b) == 16
    assert W*b == 48*sp.eye(21)[:,k] and (grade(0)*W*b).is_zero_matrix
    hidden.append(b)
assert sp.Matrix.hstack(*hidden).rank() == 4
print('16-cell collisions at origin:',[keys[k] for k,d in enumerate(grades) if d==2])

# Explicit conditional code. Physical rotation cycles corners 1,2,3.
# Real/imaginary coordinates are in a fixed shared phase convention.
edges = native.edges
def rot(i):
    return 0 if i == 0 else i%3+1


perm = [edges.index((rot(i),rot(j))) for i,j in edges]+[12+rot(i) for i in range(4)]
P = sp.eye(16)[:,perm]
assert P*native.C == native.C*P and P*native.resonant == native.resonant*P
starts = [(0,1),(1,0),(1,2),(2,1)]
orbits = [[edges.index(e) for e in starts]]
for _ in range(2):
    orbits.append([perm[i] for i in orbits[-1]])
assert len(set(sum(orbits,[]))) == 12
# Seven distinct three-cycles from four in-phase and three quadrature triples.
code = sp.zeros(32,22)
code[12,0] = 1  # independent total in the fixed inner slot
slots = []
for k,(n,j) in enumerate(keys):
    component = orbits[j][(n-1)%4] + 16*int(n>4)
    slots.append(component)
    code[component,k+1] = 1
assert code.T*code == sp.eye(22)
assert sp.diag(P,P)*code == code*sp.diag(1,turn)
for X in (native.C,native.resonant):
    received = sp.diag(X,X)*code
    assert received.rank() == 22
    assert code.T*sp.diag(X.inv(),X.inv())*received == sp.eye(22)
only_one = sp.diag(native.P,native.P)*code
assert only_one.rank() == 16
print('coded real ranks: full and resonant 22, frequency-1 projection',only_one.rank())

# Realize the shift by finite-field multiplication, then lift its dual to
# the address side. The multiplier is unique up to a scalar in GF(4)*.
t0,t1 = groups[7,1][0]
eta = (normal[t0],normal[t1])
assert power(eta,9) == (1,0) and power(eta,21) == (0,1)
def advance(a,b):
    x,y = mul(eta,(normal[a],normal[b]))
    return normal.index(x),normal.index(y)


T = sp.eye(64)[:,[words.index(advance(*w)) for w in words]]
assert T**3 == R
address = H*T*H/64
assert set(address)=={0,1} and address.T*address==sp.eye(64)
assert ledger*address == sp.diag(1,turn)*ledger
assert ((grade(0)*turn)**3).rank() == 12

# Optional fixed probe chosen by solving C.T*a = e_12.
# Its overlap is exactly the independent total, including after filtering.
probe = native.inverse.T[:,12]
assert probe.T*native.C == sp.eye(16)[12,:]
assert P*probe == probe
state = np.zeros(33,complex)
state[native.A] = np.array(probe,float).ravel()
L = np.array(ledger,float)
encoder = np.array(code,float)
origin = np.array(grade(0),float)
shift = np.array(turn,float)
rng = np.random.default_rng(2107)
samples = [np.array(b,float).ravel() for b in hidden]
samples.extend([np.ones(64), *np.eye(64)])
samples.extend(rng.integers(0,2,(128,64)))
for b in samples:
    total,*coeff = L@b
    assert total > 0
    snapshots = []
    for k in range(3):
        inp = np.r_[total,origin@np.linalg.matrix_power(shift,k)@coeff]
        vec = encoder@inp
        state[native.B] = vec[:16]+1j*vec[16:]
        r = native.response(state,1)
        recovered = native.recover(state[native.A],r,1)
        out = encoder.T@np.r_[recovered.real,recovered.imag]
        np.testing.assert_allclose(out,inp,atol=2e-10,rtol=0)
        snapshots.extend(out[1:])
    np.testing.assert_allclose(np.array(decoder,float)@snapshots,coeff,
                               atol=2e-10,rtol=0)
print('Designed probe: recovered all 22 records for',len(samples),'inputs')

if __name__ == '__main__':
    with (HERE/'coordinates.csv').open('w',newline='') as f:
        out = csv.writer(f,lineterminator='\n')
        out.writerow(['trigram','phase','depth','origin_kept','orbit','example_slot'])
        for k,(n,j) in enumerate(keys):
            i,l = edges[slots[k]%16]
            out.writerow([f'{n:03b}',j,grades[k],int(grades[k]!=2),
                          ' '.join(f'{a:03b}/{b:03b}' for a,b in groups[n,j]),
                          ('Re' if slots[k]<16 else 'Im')+f'({i},{l})'])
