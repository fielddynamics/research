"""Exact analysis of projected cube-pair measurements. Python 3 and SymPy."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from itertools import product
import sympy as s

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))
from lattice import words, index, decode, diff, project, length2, T, W, eps

def rotate(w):
    """Cycle the nonzero symbols simultaneously, keeping 0 fixed."""
    return tuple((0,2,3,1)[t] for t in w)

def reverse(w):
    return tuple((0,2,1,3)[t] for t in w)

def orbit(w):
    return min(w,rotate(w),rotate(rotate(w)))

def rank(a):
    return a.to_DM().rank()

I = s.eye(64)
R = I[:,[index(rotate(w)) for w in words]]
J = I[:,[index(reverse(w)) for w in words]]
Q = (I+R+R**2)/3
reps = sorted(set(map(orbit,words)))
O = s.Matrix([[int(orbit(w)==r) for r in reps] for w in words])
contrasts = O[:,1:]-3*O[:,0]*s.ones(1,21)
# A column supported on the two orientations of each nondegenerate binary line.
mirror = [reps.index(orbit(reverse(w))) for w in reps]
odd = s.Matrix.hstack(*(O[:,i]-O[:,j] for i,j in enumerate(mirror) if i<j))
even = s.Matrix.hstack(*(O[:,i]+O[:,j] for i,j in enumerate(mirror) if i<=j))

def view(w,n):
    return project(tuple(d*(-1)**((n>>k)&1) for k,d in enumerate(diff(w))))

locations = sorted(set(view(w,0) for w in words))
def shell(radius_sq):
    return [i for i,p in enumerate(locations) if length2(p)==radius_sq]

@lru_cache(None)
def bins(n=0,mask=0):
    """n is a reflection of axes. mask chooses a source Walsh character."""
    values = [(-1)**sum(bit*((mask>>i)&1) for i,bit in enumerate(decode(w)[0])) for w in words]
    pts = [view(w,n) for w in words]
    return s.Matrix([[v if p==target else 0 for p,v in zip(pts,values)] for target in locations])

# The complete displacement measurement and its symmetric hidden partner to T.
displacements = sorted(set(map(diff,words)))
A = s.Matrix([[int(diff(w)==d) for w in words] for d in displacements])
mixed = s.Matrix([int(0 not in w and len(set(w))>1) for w in words])
S = W*mixed
hidden = S.row_join(T)

P = bins()
D = bins(mask=7)
# Keep all sites except one alternating inner triangle. Add six other measurements.
keep = [i for i,u in enumerate(locations) if u not in [(-1,-1),(0,1),(1,0)]]
extra = [locations.index(u) for u in [(0,0),(-1,0),(0,-1),(1,1),(1,2),(2,1)]]
# In phase 2 omit two rows that are redundant for the chamber-split construction.
selected = [i for i in range(66) if i not in (58,63)]

@lru_cache(None)
def two_site_decoder():
    """Map displacement sums and two source differences to an invariant vector."""
    rows = list((A*O).T.rref()[1])
    constraints = A[rows,:].col_join(hidden.T)
    # The solution orthogonal to S,T with the observed displacements.
    visible = O*(constraints*O).inv()*s.eye(22)[:,:20]*s.eye(27)[rows,:]
    pair = D[extra[-2:],:]
    unmix = s.Matrix([[-1,-1],[-1,1]])/2
    from_pair = hidden*unmix
    return (I-from_pair*pair)*visible, from_pair

def read(kind='split'):
    """For split, replace sum and signed difference by the two separate sums."""
    if kind not in ('split','parity','walsh'):
        raise ValueError(kind)
    second = P*W if kind=='walsh' else D
    h = P[keep,:].col_join(second[extra,:])
    if kind=='split':
        for j,i in enumerate(extra):
            h[keep.index(i),:] = (P[i,:]+D[i,:])/2
            h[16+j,:] = (P[i,:]-D[i,:])/2
    return h

def phases(h):
    return s.Matrix.vstack(h,h*R,h*R**2)

def decoder_matrix(pin=False):
    a = phases(read())[selected,:]
    if pin:
        # The centre even-source sum in phase 0 becomes the single address 000.
        a[8,:] = I[0,:]
    return a

@lru_cache(None)
def inverse(pin=False):
    return decoder_matrix(pin).inv(method='DM')

def source_map():
    cube = list(product((0,1),repeat=3))
    c = s.Matrix([[int(a==decode(w)[0]) for a in cube] for w in words])
    return P*s.diag(*T)*c

def isolate():
    z = source_map()
    return [u for u in product((-1,1),repeat=8)
            if (z[shell(1),:]*s.Matrix(u)).is_zero_matrix
            and not (z[shell(3),:]*s.Matrix(u)).is_zero_matrix]

def stats(a):
    return dict(rows=a.rows,raw=rank(a),invariant=rank(a*O),contrast=rank(a*contrasts),
                even=rank(a*even),odd=rank(a*odd),
                observable=rank(a)+22-rank(a.col_join(O.T)))

def experiments():
    yield 'ordinary',P
    yield 'all four diagonals',s.Matrix.vstack(*(bins(n) for n in range(4)))
    yield 'full 3D displacements',A
    yield 'full 3D plus two differences',A.col_join(D[extra[-2:],:])
    yield 'ordinary plus source parity',P.col_join(D)
    yield 'ordinary plus transformed',P.col_join(P*W)
    yield 'ordinary three phases',phases(P)
    for t in ['split','parity','walsh']:
        h=read(t)
        yield t+' once',h
        yield t+' twice',h.col_join(h*R)
        yield t+' three phases',phases(h)
    yield '64 selected',decoder_matrix()
    yield '64 with pinned origin',decoder_matrix(True)

def save_matrix(name,a):
    with (ROOT/name).open('w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows(a.tolist())

def write_outputs():
    with (ROOT/'ranks.csv').open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=['measurement',*stats(P)],lineterminator='\n')
        out.writeheader()
        for label,a in experiments():
            out.writerow(dict(measurement=label,**stats(a)))
    with (ROOT/'schedule.csv').open('w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['row_0_based','phase','site_u','site_v','source','keep_in_64','pinned_variant'])
        for k in range(66):
            j=k%22
            p=(keep+extra)[j]
            label='all' if p not in extra else ('even' if j<16 else 'odd')
            out.writerow([k,k//22,*locations[p],label,int(k in selected),'000 only' if k==8 else 'same'])
    save_matrix('read64.csv',decoder_matrix())
    save_matrix('inverse64.csv',inverse())
    save_matrix('pinned64.csv',decoder_matrix(True))
    save_matrix('pinned_inverse64.csv',inverse(True))
    print('Bins',locations)
    print('Ordinary sites',keep,'extra sites',extra)
    print('Valid binary sign masks',len(isolate()),'of 256')
    print('Single pass, determinants on orbit columns:')
    for t in ['split','parity','walsh']:
        print(t,(read(t)*O).det(method='domain-ge'))
    print('Orbit differences, Walsh matrix times two:')
    print(odd.T*W*odd/3)
    for pin in [False,True]:
        a=decoder_matrix(pin)
        b=inverse(pin)
        print('Pinned',pin,'det',a.det(method='domain-ge'),
              'inverse denominator',s.ilcm(*(v.q for v in b)),
              'inverse maximum absolute row sum',max(sum(abs(v) for v in row) for row in b.tolist()))
    print('Source mask, invariant rank, three-phase rank')
    for mask in range(8):
        both=P.col_join(bins(0,mask))
        print(mask,rank(both*O),rank(phases(both)))

if __name__=='__main__':
    write_outputs()
