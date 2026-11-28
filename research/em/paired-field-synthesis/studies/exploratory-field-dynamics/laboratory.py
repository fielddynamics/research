"""Small experiment utilities; the original native H36 fixture remains authoritative.

No settlement, clock, attenuation, or new physical vertex is inserted here.
The five-cell star is a finite open patch of the inherited four-port graph.
"""
import numpy as np
from scipy.linalg import eigh


def norm2(x, axis=None):
    return np.sum(np.abs(x)**2, axis=axis)


def unit(x):
    return x / np.linalg.norm(x)


def groups(h, tol=1e-8):
    """Numerical spectral projectors, invariant to eigenbasis inside degeneracies."""
    e, v = eigh(h)
    assert np.linalg.norm(h @ v - v * e) < 1e-8
    cuts = np.r_[0, np.flatnonzero(np.diff(e) > tol) + 1, len(e)]
    return [(float(e[a:b].mean()), v[:, a:b]) for a,b in zip(cuts[:-1], cuts[1:])]


def evolve(h, initial, times):
    """Exact (up to eigensolver error) unitary evolution of one or more launches."""
    e, v = eigh(h)
    initial = np.asarray(initial, complex)
    assert initial.ndim == 1
    z = (np.exp(-1j*np.outer(times,e)) * (v.conj().T @ initial)) @ v.T
    np.testing.assert_allclose(norm2(z,1), norm2(initial), atol=2e-10)
    np.testing.assert_allclose(np.einsum('ti,ij,tj->t',z.conj(),h,z).real,
                               np.vdot(initial,h@initial).real, atol=2e-9)
    return z


def interface(native, variant):
    w = native[-1]
    v = np.array([1,1,1,6])
    if variant == 'filtered':
        return np.outer(v,v)/54
    if variant == 'full':
        return w
    raise ValueError(variant)


def star(native, variant='full', strength=1.):
    h, _, _, _, f, _, _, _ = native
    out = np.kron(np.eye(5),h)
    w = interface(native,variant)
    for i in range(4):
        b = -strength * f[i] @ w @ f[i+4].T
        sl = slice(36*(i+1),36*(i+2))
        out[:36,sl],out[sl,:36] = b,b.T
    assert np.allclose(out,out.T)
    return out


def launch(native, amplitudes, tile=(0,0,0,1)):
    z = np.zeros(180,complex)
    for i,a in enumerate(amplitudes):
        z[36*(i+1):36*(i+2)] = a * (native[4][i+4] @ np.asarray(tile))
    return unit(z)


def star_observables(native,z):
    core = z[:,native[1]]
    scalar,vector = core[:,0],core[:,1:]
    return dict(center=norm2(z[:,:36],1), scalar=norm2(scalar),
                scalar_series=np.abs(scalar)**2, vector=norm2(vector,1),
                axial=np.linalg.norm((-1j*np.cross(vector.conj(),vector)).real,axis=1),
                leaves=norm2(z[:,36:].reshape(-1,4,36),2))


def walsh(n):
    return np.array([[(-1)**((a&b).bit_count()) for b in range(n)] for a in range(n)])/np.sqrt(n)


def ledger(native,z,variant='full'):
    """64 half-owned interaction energies, a=face,b=local tile,c=remote tile.
    This is the inherited energy ledger, NOT the geometric 64-subchild dictionary.
    """
    f=native[4]; w=interface(native,variant)
    out=[]
    for i in range(4):
        local=z[:,:36] @ f[i]
        remote=z[:,36*(i+1):36*(i+2)] @ f[i+4]
        out.append(-w[None,:,:]*(local.conj()[:,:,None]*remote[:,None,:]).real)
    result=np.stack(out,axis=1)
    h=star(native,variant)
    interaction=h-np.kron(np.eye(5),native[0])
    energy=np.einsum('ti,ij,tj->t',z.conj(),interaction,z).real
    np.testing.assert_allclose(2*result.sum(axis=(1,2,3)),energy,atol=1e-9)
    return result


def bloch(native,k,variant='full'):
    h,_,a,_,f,_,_,_=native
    w=interface(native,variant)
    b=np.array([f[i]@w@f[i+4].T for i in range(4)])
    x=-np.einsum('i,ijk->jk',np.exp(1j*a@k),b)
    return np.block([[h,x],[x.conj().T,h]])
