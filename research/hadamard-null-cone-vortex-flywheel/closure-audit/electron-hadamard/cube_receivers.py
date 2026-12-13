"""Validate the reduced readout on all 64 raw basis inputs in one preparation per input."""
import numpy as np
from scipy.sparse.linalg import expm_multiply
import cube_read as c
import cube_proof as p


def three_snapshots():
    initial = np.zeros((8,64,4,64))
    initial[0,:,0,:] = np.eye(64)
    evolution = expm_multiply(-1j*c.hamiltonian(),initial.reshape(2048,64),
                              start=3*np.pi/2,stop=11*np.pi/2,num=3,traceA=0.)
    return -1j*evolution.reshape(3,8,64,4,64)[:,7,:,0,:]


def verify(y):
    turn = c.base.h.PERMS[0]
    expected = (np.eye(64)+turn+turn.T)/3
    rows,L = c.ledger()
    raw = L@c.base.H64/192
    for phase in (1,2):
        total,coeff = p.pooled_observations(y,phase)
        out = p.reconstruct(total,coeff)
        print('Phase',phase,'max mean, coefficient and projection errors',
              np.max(abs(total-1/64)),np.max(abs(coeff-raw)),np.max(abs(out-expected)))
        np.testing.assert_allclose(out,expected,atol=1.e-12,rtol=0.)
        np.testing.assert_allclose(coeff,raw,atol=1.e-12,rtol=0.)
        for count in (1,2,3):
            a = p.matrix(phase)[:7*count]
            print('Measurements',7*count,'rank',np.linalg.matrix_rank(a))
    rng = np.random.default_rng(84)
    vectors = np.column_stack([rng.permutation(np.arange(64)<i) for i in range(65)])
    total,coeff = p.pooled_observations(y@vectors)
    print('Max error on 65 occupancy examples',np.max(abs(p.reconstruct(total,coeff)-expected@vectors)))
    print('Phase 1 sampled address groups in decimal', [np.flatnonzero(row).tolist()
          for row in p.coordinates(1)[2]])
    print('Assumes phase-sensitive samples, three addresses averaged per receiver, and a separate total.')


if __name__=='__main__':
    verify(three_snapshots())
