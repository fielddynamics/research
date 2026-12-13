"""Test the history response as a frequency-resolved detector for the 21 contrasts."""
import csv
from pathlib import Path
import numpy as np
from oscillator_sweeps import response27, save

HERE = Path(__file__).resolve().parent
COORDS = HERE.parent/'graded-inventory'/'coordinates.csv'
if not COORDS.exists():
    COORDS = HERE/'coordinates.csv'


def index(pair):
    # (a,b) labels the symplectic character a.d + b.c. Use ordinary bit order b,a.
    a,b = pair.split('/')
    return int(''.join(i+j for i,j in zip(b,a)),2)


def routes():
    b = response27()[:,1:,1:].reshape(4,4,4,3,3)
    # Ordered histories ijk, jki, kij; keep the original frequency labels.
    ordered = [b, b.transpose(2,0,1,3,4), b.transpose(1,2,0,3,4)]
    with COORDS.open() as f:
        for row in csv.DictReader(f):
            ids = [index(p) for p in row['orbit'].split()]
            ranks = []
            for blocks in ordered:
                matrices = blocks.reshape(64,3,3)[ids]
                gram = matrices.transpose(0,2,1) @ matrices
                score = int(np.trace(gram[0]))
                np.testing.assert_array_equal(gram.sum(axis=0),score*np.eye(3,dtype=int))
                ranks.append(score)
            yield dict(trigram=row['trigram'],phase=int(row['phase']),depth=int(row['depth']),
                       orbit=row['orbit'],ijk=ranks[0],jki=ranks[1],kij=ranks[2])


def detector(orders,axis):
    """Each orbit coefficient multiplies its own three frequencies. No cross-bin pooling."""
    blocks = response27()[:,1:,1:]
    v = np.asarray(axis)
    out = np.zeros((len(orders),64,3,21),dtype=v.dtype)
    for j,row in enumerate(routes()):
        for pair in row['orbit'].split():
            freq = index(pair)
            for t,shift in enumerate(orders):
                fi = (freq << (2*shift) & 63) | (freq >> (6-2*shift))
                out[t,freq,:,j] = blocks[fi] @ v
    return out.reshape(-1,21)


def cyclic_gram():
    """Exact 3x3 probe Gram for each orbit after summing the three orders."""
    # rows are frequency and output coordinate, columns are orbit and probe axis
    y = np.stack([detector((0,1,2),v).reshape(3,-1,21).sum(axis=0)
                  for v in np.eye(3,dtype=int)],axis=-1)
    return np.einsum('rja,rjb->jab',y,y)


def cyclic_read(probe):
    """Coherent mean with full amplitude normalization and unreduced bins."""
    return detector((0,1,2),probe).reshape(3,-1,21).sum(axis=0)/81


def measure(ledger, probe):
    """Linear pre-sign spectral experiment on a length-64 scalar input.

    Coefficients are mean-normalized, so the zero bin is the ledger mean.
    The returned contrasts retain the 64 frequency labels and three polar axes.
    """
    from oscillator_sweeps import H, sweeps, h
    transform = sweeps(H)
    u = transform @ np.asarray(ledger).reshape(64)/64
    z = h.HIST27.reshape(4,4,4,4,4)/27
    average = (z+z.transpose(2,0,1,3,4)+z.transpose(1,2,0,3,4))/3
    response = (transform @ average.reshape(64,16)).reshape(64,4,4)/64
    blocks = (H @ response @ H/4)[:,1:,1:]
    y = np.zeros((64,3),dtype=np.result_type(u,np.asarray(probe)))
    for row in routes():
        ids = [index(pair) for pair in row['orbit'].split()]
        y[ids] = u[ids].mean()*(blocks[ids]@probe)
    return u[0],y


def recover(mean, y, probe):
    """Invert exactly on the invariant sector for a nonzero calibrated probe."""
    from oscillator_sweeps import H64
    m = cyclic_read(probe)
    scale = (abs(m)**2).sum(axis=0)
    if np.any(scale==0):
        raise ValueError('A nonzero polar probe is required')
    coeff = (m.conj().T@np.asarray(y).ravel())/scale
    spectrum = np.zeros(64,dtype=np.result_type(mean,coeff))
    spectrum[0] = mean
    for v,row in zip(coeff,routes()):
        spectrum[[index(pair) for pair in row['orbit'].split()]] = v
    return H64@spectrum


if __name__=='__main__':
    data = list(routes())
    for row,gram in zip(data,cyclic_gram()):
        np.testing.assert_array_equal(gram,gram[0,0]*np.eye(3,dtype=int))
        row['cyclic_weight'] = gram[0,0]
    save('inventory_routes.csv',data)
    print('Coherent cyclic Gram weights',np.unique(cyclic_gram()[:,0,0],return_counts=True))
    for combo in [(0,),(1,),(2,),(0,1),(1,2),(0,2),(0,1,2)]:
        m = detector(combo,[1,0,0])
        gram = m.T@m
        active = np.flatnonzero(np.diag(gram))
        print('Orders',combo,'rank',np.linalg.matrix_rank(m),'by grade',
              np.bincount([data[i]['depth'] for i in active])[1:],
              'Gram diagonal counts',np.unique(np.diag(gram),return_counts=True))
