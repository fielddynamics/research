"""Quadrature transfer through a standing circulation. See ROTOR27.md."""
import json

import numpy as np
from scipy.linalg import block_diag, expm, svdvals
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import expm_multiply

from reference.gfd64.model import act, chi, T
from singer27 import readout
from vortex17 import carrier, h, pairs, shift, tangent

MU = 10.
IN, OUT = slice(64, 128), slice(132, 196)


def cyclic_carrier(q):
    """Remove floating point leakage from the nontrivial cyclic character."""
    p = (0, 3, 1, 2)
    a = act(p)
    r = T[list(p)].T @ T
    assert not (r % 4).any()
    site = block_diag(a, a, 1, r//4)
    g = block_diag(site, site)
    assert np.array_equal(a @ q, q)
    assert np.array_equal(g @ h, h @ g)
    contacts = {tuple(sorted(pair)) for pair in pairs}
    assert contacts == {tuple(sorted(pair)) for pair in g.argmax(1)[pairs]}
    w = np.exp(2j*np.pi/3)
    raw = carrier(MU)
    z = (raw + w.conj()*(g @ raw) + w*(g @ (g @ raw)))/3
    correction = np.linalg.norm(z-raw)
    residual = np.linalg.norm(h @ z + (shift(z)[1]-MU)*z)
    assert correction < 1e-10 and residual < 1e-11
    assert np.linalg.norm(g @ z - w*z) < 1e-14
    return z, raw, float(correction), float(residual)


def generator(z):
    t = tangent(z, MU)
    return np.vstack((t[264:], -t[:264]))


def analyze(u, q):
    """K acts on real and imaginary inputs. A and B act on x and conjugate x."""
    chamber = u[:264][OUT] + 1j*u[264:][OUT]
    x, y = np.hsplit(chamber, 2)
    a, b = (x-1j*y)/2, (x+1j*y)/2
    m = q.T @ chamber
    k = np.vstack((m.real, m.imag))
    power = svdvals(k)**2
    mean = power.mean()
    log_shape = np.log10(power/mean).sum()/2
    assert power.min() > 1e-12
    assert abs(log_shape - (np.linalg.slogdet(k)[1]-21*np.log(mean))/np.log(10)) < 1e-8
    signed = q.T @ chi / np.sqrt(chi @ chi)
    out = np.column_stack((m[:, :21] @ signed, m[:, 21:] @ signed))
    mixed = np.linalg.norm(out - np.outer(signed, signed @ out))**2/np.linalg.norm(out)**2
    b_fraction = np.linalg.norm(b)**2/(np.linalg.norm(a)**2+np.linalg.norm(b)**2)
    projected_b = np.linalg.norm(q.T @ b)
    assert projected_b < 1e-12
    return dict(mean=mean, smallest=power[-1], largest=power[0], log10_shape=log_shape,
                chamber_conjugate_fraction=b_fraction, projected_conjugate_norm=projected_b,
                signed_power=np.linalg.norm(out)**2/2, signed_mixed_fraction=mixed)


def metadata():
    q, _, _ = readout()
    z, raw, correction, residual = cyclic_carrier(q)
    launch = np.zeros((264, 21))
    launch[IN] = q
    launch = block_diag(launch, launch)
    rows = []
    for name, state in [('vacuum', z*0), ('vortex', z), ('reversed', z.conj())]:
        g = generator(state)
        sign = np.repeat([1., -1.], 264)
        assert np.max(abs(generator(state.conj()) + g*np.outer(sign, sign))) < 1e-13
        for t in (2*np.pi/MU, np.pi/4, 1.):
            u = expm_multiply(csr_matrix(t*g), launch)
            row = analyze(u, q)
            if name == 'vacuum':
                assert row['signed_mixed_fraction'] < 1e-20
            else:
                assert row['signed_mixed_fraction'] > .5 and row['chamber_conjugate_fraction'] > .1
            if t == 1.:
                error = np.linalg.norm(u - expm(t*g) @ launch)
                assert error < 1e-10
                row['dense_error'] = error
                if name == 'vortex':
                    raw_u = expm_multiply(csr_matrix(t*generator(raw)), launch)
                    change = np.linalg.norm(raw_u - u)/np.linalg.norm(u)
                    assert change < 1e-9
                    row['raw_relative_change'] = change
            rows.append(dict(background=name, t=t, **{k:float(v) for k,v in row.items()}))
    return dict(mu=MU, cyclic_correction=correction, residual=residual, rows=rows)


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2, allow_nan=False))
