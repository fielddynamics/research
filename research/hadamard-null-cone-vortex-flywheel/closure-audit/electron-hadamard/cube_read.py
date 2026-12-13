"""Autonomous, reciprocal cube extension. Time is in inverse unit couplings.

The direct solver uses only the pole rotations, cube edges and address XOR.
No Walsh character, orbit table or time-dependent switch enters its Hamiltonian.
"""
from itertools import product
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import expm
import oscillator_sweeps as base
from inventory_routes import COORDS, index
import csv

WORDS = base.h.DIGITS
SWEEP = base.sweeps(base.H)/8
POLES = base.h.A3/3
START = np.eye(4)[0]
COMMON = np.ones(4)/2
POLAR = np.array([3,-1,-1,-1])/np.sqrt(12)
RETURN = 3*np.pi/2
SHIFTS = (4,2,0)


def generators(registration=1., weights=(1.,1.,1.)):
    """Yield sparse directed entries. Each XOR/flip is its own inverse.

    Registration 0 replaces the matched pole with the same mean on every shift.
    """
    avg = POLES.mean(axis=0)
    rows = np.arange(512)
    for d,shift in enumerate(SHIFTS):
        for p in range(4):
            dest = rows ^ (1 << (8-d)) ^ (p << shift)
            perm = sparse.csr_matrix((np.ones(512),(dest,rows)),shape=(512,512))
            kernel = avg+registration*(POLES[p]-avg)
            yield sparse.kron(perm,weights[d]*kernel/4,format='csr')


def hamiltonian(registration=1., weights=(1.,1.,1.)):
    return sum(generators(registration,weights))


def propagate(H, x, time=RETURN, source=START):
    """Propagate one or several raw length-64 address inputs into all ports."""
    x = np.asarray(x).reshape(64,-1)
    initial = np.zeros((8,64,4,x.shape[1]),dtype=np.result_type(x,source,float))
    initial[0] = x[:,None,:]*source[None,:,None]
    final = expm_multiply(-1j*time*H,initial.reshape(2048,-1),traceA=0.)
    return final.reshape(initial.shape)


def read(H, x, time=RETURN, source=START, receiver=START):
    """Remove the known common factor i without discarding complex inputs."""
    end = propagate(H,x,time,source)[7]
    return -1j*np.einsum('p,apn->an',receiver.conj(),end)


def sector(q,weights=(1.,1.,1.)):
    """Independent 32-coordinate Fourier block in the original port basis."""
    out = np.zeros((32,32))
    for d,a in enumerate(q):
        flip = np.eye(8)[np.arange(8)^(4>>d)]
        local = np.tensordot(base.H[a],POLES,axes=1)/4
        out += weights[d]*np.kron(flip,local)
    return out


def endpoint(q,time=RETURN,weights=(1.,1.,1.)):
    return -1j*expm(-1j*time*sector(q,weights))[-4:,:4]


def kind(q):
    n = len(set(q)-{0})
    if n==0:
        return 'uniform'
    if n==1:
        return 'one type'
    if n==2:
        return 'two and zero' if 0 in q else 'two with repeat'
    return 'all distinct'


def gains(time=RETURN, polar=False):
    """Closed-form coherent transfer for physical port zero or its polar part."""
    a = time/3
    u = np.sin(a)
    values = {'uniform':u**3, 'one type':2*u**3/3,
              'two and zero':u*(1-np.cos(np.sqrt(2)*a))/3,
              'two with repeat':(u-np.sin(np.sqrt(5)*a)/np.sqrt(5))/3,
              'all distinct':(2*u-np.sin(2*a))/3}
    y = np.array([values[kind(q)] for q in WORDS])
    if polar:
        return y
    y = 0.75*y
    y[0] += 0.25*np.sin(time)**3
    return y


def decode(output,time=RETURN,polar=False):
    """Recover the address vector from the opposite-corner, phase-sensitive read."""
    b = gains(time,polar)
    if np.min(abs(b))<1.e-12:
        raise ValueError('Singular or ill-conditioned sampling time')
    return SWEEP.T@((SWEEP@output)/b.reshape((64,)+(1,)*(np.ndim(output)-1)))


def ledger():
    """Independent comparison only. No orbit grouping in propagation or inverse."""
    with COORDS.open() as f:
        rows = list(csv.DictReader(f))
    label = np.zeros((21,64))
    for j,row in enumerate(rows):
        label[j,[index(p) for p in row['orbit'].split()]]=1
    return rows,label


def experiment():
    H = hamiltonian()
    direct = read(H,np.eye(64))
    spec = SWEEP@direct@SWEEP.T
    b = gains()
    err = np.max(np.abs(spec-np.diag(b)))
    inverse = decode(direct)
    print('Direct Hamiltonian dimension, nonzeros',H.shape[0],H.nnz)
    print('Worst spectral discrepancy',err)
    print('Raw transfer rank',np.linalg.matrix_rank(direct),'condition',np.linalg.cond(direct))
    print('Worst inverse error on all 64 inputs',np.max(abs(inverse-np.eye(64))))
    rows,L = ledger()
    print('Invariant contrast rank',np.linalg.matrix_rank(L@SWEEP@direct))
    print('Uniform return error',np.max(abs(endpoint((0,0,0))+base.R2/2)))
    print('Unregistered rank',np.linalg.matrix_rank(read(hamiltonian(0.),np.eye(64)),tol=1e-10))
    print('Fully pooled receiver rank',np.linalg.matrix_rank(direct.sum(axis=0,keepdims=True)))
    print('Common port direction rank',np.linalg.matrix_rank(read(H,np.eye(64),source=COMMON,receiver=COMMON),tol=1e-10))
    bins = [endpoint(q) for q in WORDS]
    print('Four fixed port ranks',[(np.abs(np.array(bins)[:,p,p])>1.e-10).sum().item() for p in range(4)])
    print('Port zero predicted amplitude range',min(b),max(b))
    print('Recovered old blind pair')
    for r,v in zip(rows,L):
        ids = np.flatnonzero(v)
        r['class'] = kind(WORDS[ids[0]])
        r['predicted'] = b[ids[0]]
        r['measured'] = float(spec[ids[0],ids[0]].real)
        if r['trigram']=='100' and r['phase']!='0':
            print(r['trigram'],r['phase'],r['measured'])
    base.save('cube_inventory.csv',rows)
    base.save('cube_bins.csv',[dict(word=''.join(map(str,q)),pattern=kind(q),
             predicted=b[j],direct=float(spec[j,j].real),polar=gains(polar=True)[j],
             **{f'port{p}':float(bins[j][p,p].real) for p in range(4)})
             for j,q in enumerate(WORDS)])
    rng = np.random.default_rng(33)
    xs = rng.normal(size=(64,128))+1j*rng.normal(size=(64,128))
    y = propagate(H,xs)
    print('Norm drift, 128 complex columns',float(abs(np.linalg.norm(y.reshape(2048,-1),axis=0)/
              np.linalg.norm(xs,axis=0)-1).max()))
    print('Worst complex reconstruction',np.max(abs(decode(-1j*y[7,:,0,:])-xs)))
    stress = []
    for delta in (0.,0.001,0.01,0.05,0.1):
        for what in ('time','edge strengths','registration'):
            t = RETURN*(1+delta) if what=='time' else RETURN
            w = (1+delta,1.,1-delta) if what=='edge strengths' else (1.,)*3
            a = 1-delta if what=='registration' else 1.
            u = read(hamiltonian(a,w),np.eye(64),time=t)
            stress.append(dict(change=what,delta=delta,minimum=np.linalg.svd(u,compute_uv=False)[-1],
                               condition=np.linalg.cond(u),fixed_inverse_worst=np.linalg.norm(decode(u)-np.eye(64),2)))
    base.save('cube_stress.csv',stress)
    if max(err,np.max(abs(inverse-np.eye(64))))>1e-11:
        raise ArithmeticError('Propagation and exact formula disagree')


if __name__=='__main__':
    experiment()
