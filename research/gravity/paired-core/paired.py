"""Study 08. Exact paired return, with one independent continuous-time check."""
from functools import cache
from itertools import combinations, permutations, product
from pathlib import Path
import csv
import sympy as s

F = range(4)
PAIRS = tuple(product(F, repeat=2))
EDGES = tuple(combinations(F, 2))
TRIPLES = tuple(product(F, repeat=3))
S = s.Matrix([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
AXES = s.eye(3).col_join(-s.eye(3))
I = s.eye(4)
P = s.ones(4)/4
R = 2*P-I
J = s.diag(-1,1,1,1)
H = -J*R*J
W = H.extract([0,1,3,2], F)
MUL = ((0,0,0,0),(0,1,2,3),(0,2,3,1),(0,3,1,2))
X = s.kronecker_product(s.Matrix([[0,1],[1,0]]),s.eye(3))
RETURN = s.diag(1,X,R,R)
TURN = s.diag(1,X,R,R,-s.eye(3))
kron = s.kronecker_product


def perm(labels, f):
    index = {v:i for i,v in enumerate(labels)}
    dest = [index[f(v)] for v in labels]
    if len(set(dest)) != len(labels):
        raise ValueError('non-bijective')
    return s.MutableSparseMatrix(len(labels),len(labels),{(j,i):1 for i,j in enumerate(dest)})


def graph(u,v,w):
    """O, +xyz, -xyz, TetA, TetB. Proof 31 Theorem 1."""
    A = s.diag(*([1]*7+[0]*4+[2]*4))
    for i,q in enumerate([u]*6+[v]*4+[w]*4,1):
        A[0,i] = A[i,0] = q
    for i in range(6):
        for j in range(i):
            if AXES.row(i).dot(AXES.row(j)) == 0:
                A[i+1,j+1] = A[j+1,i+1] = -s.Rational(1,2)
        for j in F:
            col = (7 if AXES.row(i).dot(S.row(j))==1 else 11)+j
            A[i+1,col] = A[col,i+1] = -s.sqrt(3)/2
    return A


def midpoint(a,b):
    return AXES.tolist().index(list((S.row(a)+S.row(b))/2))


# In order AB,AC,AD,BC,BD,CD. Boundary maps oriented edges to corner differences.
B = s.Matrix.hstack(*(I[:,a]-I[:,b] for a,b in EDGES))
# Three orthonormal circulations obtained by taking the Hodge dual of the gradients.
STAR = s.Matrix(6,6,lambda i,j:s.LeviCivita(*EDGES[i],*EDGES[j]))
CYC = STAR*B.T*S/4


def unpack():
    d, plus, minus = s.zeros(4,16),s.zeros(6,16),s.zeros(6,16)
    for a in F:
        d[a,5*a] = 1
    for t,(a,b) in enumerate(EDGES):
        plus[t,4*a+b] = plus[t,4*b+a] = 1/s.sqrt(2)
        minus[t,4*a+b] = 1/s.sqrt(2)
        minus[t,4*b+a] = -1/s.sqrt(2)
    return d,plus,minus


def encoder():
    """18 x 16 isometry. Last three lines hold free cycle coordinates."""
    d, plus, minus = unpack()
    V = s.zeros(18,16)
    for t,(a,b) in enumerate(EDGES):
        V[1+midpoint(a,b),:] = plus[t,:]
    g = B*minus/2
    V[7:11,:] = (d+g)/s.sqrt(2)
    V[11:15,:] = (d-g)/s.sqrt(2)
    V[15:,:] = CYC.T*minus
    return V


def simple_encoder():
    """Alternative with all six differences bypassing the central cell."""
    d, plus, minus = unpack()
    V = s.zeros(21,16)
    for t,(a,b) in enumerate(EDGES):
        V[1+midpoint(a,b),:] = plus[t,:]
    V[7:11,:] = V[11:15,:] = d/s.sqrt(2)
    V[15:,:] = minus
    return V


@cache
def paired_return():
    E = encoder()
    return (E.T*TURN*E).applyfunc(s.expand)


def simultaneous():
    shifts = [perm(F, lambda x:x^h) for h in F]
    return sum((kron(g,g) for g in shifts),s.zeros(16))/4


@cache
def character_sign():
    return kron(W,W)*paired_return()*kron(W,W)


@cache
def add():
    return kron(H,I)*kron(J,J)*character_sign()*kron(H,I)


@cache
def fan():
    bc = kron(I,add())
    ab = perm(TRIPLES,lambda t:(t[1],t[0],t[2]))
    return ab*bc*ab*bc


@cache
def route(k=2):
    rotate = perm(TRIPLES,lambda t:(MUL[k][t[2]],t[0],t[1]))
    return rotate*fan()


def point(t):
    z = next(i for i in t[::-1] if i)
    return tuple(MUL[MUL[z][z]][x] for x in t)


def invariant_partitions():
    """All S4-invariant partitions of ordered pairs into four blocks of four.
    For a block containing AA its distinct images must be disjoint.
    If the diagonal is one block, generate the other orbit from AB.
    """
    G = tuple(permutations(F))
    def orbit(block):
        return frozenset(frozenset((p[i],p[j]) for i,j in block) for p in G)
    def disjoint(parts):
        return len(set().union(*parts)) == 4*len(parts)
    ans = set()
    for rest in combinations(PAIRS[1:],3):
        parts = orbit(((0,0),)+rest)
        if len(parts)==4 and disjoint(parts):
            ans.add(parts)
        elif len(parts)==1:
            unused = sorted(set(PAIRS)-set().union(*parts))
            for ext in combinations(unused[1:],3):
                allparts = parts | orbit((unused[0],)+ext)
                if len(allparts)==4 and disjoint(allparts):
                    ans.add(allparts)
    return ans


def numerical():
    """Independent time propagation, without replacing e^(-itH) by its endpoint."""
    import numpy as np
    from scipy.linalg import expm, block_diag
    a = -3/np.sqrt(2)
    beta,Q = np.linalg.eigh([[ -1,a,a],[a,0,0],[a,0,2]])
    Q *= np.sign(Q[0])
    weights = -np.prod(beta[:,None]-[-4,0,2,4],axis=1)/(3*beta**2-2*beta-11)
    m = Q@([-1,1,1]*np.sqrt(weights))
    links = m/np.array([np.sqrt(6),2,2])
    A = np.array(graph(*map(float,links)),float)
    E = np.array(encoder(),float)
    Y = E@np.array(paired_return(),float)
    outside = np.eye(18)-E@E.T
    records = []
    for n in range(33):
        t = n*np.pi/16
        Z = block_diag(expm(-1j*t*A),np.exp(-1j*t)*np.eye(3))@E
        # Operator norms. Origin maximum and outside maximum may use different inputs.
        records.append((n/16,np.linalg.norm(Z[0])**2,np.linalg.norm(outside@Z,2)**2,
                        np.linalg.norm(Z-Y,2),np.linalg.norm(Z-E,2)))
    return records


if __name__ == '__main__':
    print('Invariant partitions:',len(invariant_partitions()))
    print('Edge pairs and sites:', [(e,midpoint(*e)) for e in EDGES])
    print('Return identity:', TURN*encoder()==encoder()*(2*simultaneous()-s.eye(16)))
    print('Two additions:',fan()==perm(TRIPLES,lambda v:(v[0]^v[2],v[1]^v[2],v[2])))
    rows = numerical()
    with Path(__file__).with_name('clock.csv').open('w',newline='') as out:
        writer = csv.writer(out,lineterminator='\n')
        writer.writerow(('t_over_pi','max_origin_power','max_outside_power','target_error','identity_error'))
        writer.writerows(rows)
    print('t/pi   max origin power   max outside power   target error   identity error')
    for t,p,q,d,r in rows[::4]:
        print(f'{t:4.2f}   {p:16.10f}   {q:17.10f}   {d:12.5g}   {r:14.5g}')
