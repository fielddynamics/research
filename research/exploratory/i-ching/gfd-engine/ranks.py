"""Certify minimum linear initial-state dimensions for the finite linear engine.
See RANKS.md for the observable families and proof of the dimension criterion.
"""
import json
from memory_audit import js, E, F
from reference.gfd64.model import full, chi, contacts
from interface_audit import addresses, sections, overlap, W9
import numpy as np
import sympy as sp
from sympy.polys.matrices import DomainMatrix as DM
from scipy.sparse import csr_matrix

PRIME = 1_000_003
SCALE = 36
LOOP = np.array([4, 6, 3, 9, 8, 11, 1, 14, 12, 13, 2, 7])


def integer_matrix(a):
    assert np.issubdtype(a.dtype, np.integer)
    data = {}
    for i, j in zip(*np.nonzero(a)):
        data.setdefault(int(i), {})[int(j)] = int(a[i, j])
    return DM.from_dod(data, a.shape, sp.ZZ)


def lower_bound(m):
    """Any nonzero minor mod p is nonzero over Q. Products stay below p²."""
    a = np.zeros(m.shape, dtype=np.int64)
    for i, row in m.to_dod().items():
        for j, v in row.items():
            a[i, j] = int(v) % PRIME
    r = 0
    for j in range(a.shape[1]):
        rows = np.flatnonzero(a[r:, j])+r
        if not len(rows):
            continue
        i = rows[0]
        a[[r, i]] = a[[i, r]]
        pivot = (a[r, j:]*pow(int(a[r, j]), -1, PRIME)) % PRIME
        below = rows[1:]
        a[below, j:] = (a[below, j:] - a[below, j, None]*pivot) % PRIME
        r += 1
    return r


def kernel(m):
    """Find integer kernel columns and certify both sides of rank-nullity."""
    basis = m.nullspace().primitive()[1].transpose()
    assert (m*basis).is_zero_matrix
    assert lower_bound(basis) == basis.shape[1]
    assert lower_bound(m) + basis.shape[1] == m.shape[1]
    return basis


def krylov(h, read):
    """Intersect ker(read H^j) with the preceding kernel at each step."""
    n = h.shape[0]
    dark = DM.eye(n, sp.ZZ)
    power = read
    ranks = []
    while True:
        old = dark.shape[1]
        dark = (dark*kernel(power*dark)).primitive()[1]
        assert (power*dark).is_zero_matrix
        ranks.append(n-dark.shape[1])
        if dark.shape[1] in (0, old):
            return ranks, dark
        power = power*h


def operators(law):
    """Rebuild integer Hamiltonian, parent map and currents from cell and area counts."""
    count = 1 if law == 'cell' else 2
    h = np.kron(np.eye(count, dtype=int), (SCALE*full()).astype(int))
    if count == 2:
        weights = (4*overlap(sections(0)) if law == 'resolved'
                   else np.kron(W9, np.ones((4, 4), int)))
        i, j = addresses(0, 0), 132+addresses(0, 1)
        h[np.ix_(i, j)] = -weights
        h[np.ix_(j, i)] = -weights.T
    read = (2*(E if count == 1 else F).T).astype(int)
    # Match the engine's sparse Hamiltonian and the actual directed loop calls.
    cfg = dict(count=count, port=0, kappa=1, omega=0, g=0, mode='fine',
               interface=law if count == 2 else 'resolved')
    v, col, ptr, edges = js("""
    const {Engine}=require('./engine')
    const e=new Engine("""+json.dumps(cfg)+""")
    const {v,j,ptr}=e.H, edges=[]
    e.current=(a,b)=>{edges.push([a,b]);return 0}
    for(let c=0;c<e.config.count;c++)for(let s=0;s<2;s++)for(let f=0;f<4;f++)e.ring(c,s,f)
    console.log(JSON.stringify([[...v],[...j],[...ptr],edges]))
    """)
    np.testing.assert_array_equal(csr_matrix((v, col, ptr), shape=h.shape).toarray(), h/SCALE)
    loops = []
    used = set()
    for t in range(8*count):
        site, face = divmod(t, 8)
        side, f = divmod(face, 4)
        i = 132*site+64*side+(LOOP ^ (21*f))
        j = np.roll(i, -1)
        np.testing.assert_array_equal(edges[12*t:12*t+12], np.column_stack([i, j]))
        assert len(set(i)) == 12 and not used.intersection(i)
        used.update(i)
        r = np.zeros_like(h)
        r[i, j] = -2*h[i, j]
        loops.append(integer_matrix(r-r.T))
    return integer_matrix(h), integer_matrix(read), loops


def row_stack(blocks):
    return blocks[0].vstack(*blocks[1:])


def certify(law):
    h, read, loops = operators(law)
    n = h.shape[0]
    parents, dark = krylov(h, read)
    # Disjoint supports: rows of this sum reproduce all nonzero rows of all loops.
    joint = read.vstack(sum(loops[1:], loops[0]))
    transients, _ = krylov(h, joint)
    mean_extra = 0
    energies = []
    for energy in (1, 5):
        shift = h-DM.eye(n, sp.ZZ)*(SCALE*energy)
        v = dark*kernel(shift*dark)
        dim = v.shape[1]
        # No other eigenvectors at these energies, including parent-visible partners.
        assert (shift*v).is_zero_matrix and (read*v).is_zero_matrix
        assert lower_bound(shift) == n-dim
        energies.append(dim)
        if dim == 0:
            continue
        forms = row_stack([v.transpose()*r*v for r in loops])
        blind = kernel(forms).shape[1]
        mean_extra += dim-blind
        if law == 'resolved':
            assert blind == 0
        else:
            # The signed states span the common radical in each eigenspace.
            b = np.r_[chi, (1 if energy == 1 else -1)*chi, np.zeros(4, int)]
            signed = integer_matrix(np.kron(np.eye(n//132, dtype=int), b[:, None]))
            assert lower_bound(signed) == blind and (shift*signed).is_zero_matrix
            assert all((v.transpose()*r*signed).is_zero_matrix for r in loops)
    assert sum(energies) == dark.shape[1]
    # Launches from range(E) plus arbitrary parent-invisible amplitudes.
    mixed = row_stack([read*r*dark for r in loops])
    assert lower_bound(mixed) == dark.shape[1]
    launch = read.shape[0]+dark.shape[1]
    # Nonlinear launch equivalence: only invariant parent-dark modes
    # that vanish on every contact can be dropped from the parent solver.
    sites=np.concatenate([contacts.ravel()+i+j for i in range(0,n,132) for j in (0,64)])
    sample=integer_matrix(np.eye(n,dtype=int)[sites])
    blind=dark*kernel(sample*dark)
    assert (sample*blind).is_zero_matrix
    assert h*blind == blind*(5*SCALE)
    assert n-blind.shape[1] == {'cell':130,'uniform':260,'resolved':264}[law]
    print('PASS',law,'nonlinear parent minimum',n-blind.shape[1])
    result = parents, energies, parents[-1]+mean_extra, transients, launch
    print('PASS', law, 'parent ranks', parents, 'hidden dimensions at 1 and 5', energies,
          'with means', result[2], 'with transients', transients, 'mixed launch', launch)
    return result


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run this certificate with Python assertions enabled')
    assert sp.isprime(PRIME) and PRIME**2 < 2**63
    assert certify('cell') == ([36, 68, 98, 114, 122, 125, 125], [1, 6], 130, [116, 131, 132], 43)
    assert certify('uniform') == ([72, 136, 196, 228, 244, 250, 250], [2, 12], 260, [232, 262, 264], 86)
    assert certify('resolved') == ([72, 136, 198, 232, 252, 256, 258, 258], [0, 6], 264, [232, 264], 78)
