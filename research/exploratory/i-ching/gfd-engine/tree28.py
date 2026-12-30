"""Grade registration, a loss-of-information test and coherent reconstruction."""
import json
from pathlib import Path

import numpy as np

from reference.gfd64.model import act, chi
from transmission27_data import GRADE, Q, propagator


def prefixes():
    """Verify exact physical grade projectors in the Singer basis."""
    cycle = act((0, 3, 1, 2)).astype(int)
    fixed = np.eye(64, dtype=int) + cycle + cycle@cycle
    f = np.rint(Q*np.sqrt(192)).astype(int)
    prev = np.ones((64, 64), dtype=int)
    for grade, count in enumerate([4, 16, 64], 1):
        width = 64//count
        p = count*np.kron(np.eye(count, dtype=int), np.ones((width, width), int))
        fg = f[:, GRADE == grade]
        np.testing.assert_array_equal((p-prev)@fixed, fg@fg.T)
        prev = p


def registration(z):
    """Group the received 64 amplitudes recursively along the physical tree."""
    out = []
    while z.shape[0] > 1:
        z = z.reshape(-1, 4, z.shape[1]).sum(axis=1)/2
        out.append(z)
    return out


def witness(a):
    """At a fixed read time build two unit probes with equal receiver records."""
    k = Q.T@a@Q
    swap = act((0, 2, 1, 3))
    r = (Q[:, 5]-Q[:, 17])/np.sqrt(2)
    np.testing.assert_allclose(swap@r, -r, atol=1e-14)
    assert abs(chi@r) < 1e-14 and GRADE[5] == GRADE[17] == 3
    signed = Q.T@chi/np.sqrt(24)
    x = signed/(signed@k@signed)
    y = np.linalg.solve(k, Q.T@r)
    y -= signed*(signed@y)  # remove numerical leakage into the signed sector
    x /= np.linalg.norm(x)
    y /= np.linalg.norm(y)
    pair = np.column_stack([x+1j*y, x-1j*y])/np.sqrt(2)
    unitary = np.linalg.qr(pair, mode='complete')[0]
    unitary[:, :2] = pair
    np.testing.assert_allclose(unitary.conj().T@unitary, np.eye(21), atol=1e-13)
    z = a@Q@pair
    errors = dict(conjugacy=abs(z[:, 0]-z[:, 1].conj()).max(),
                  sitePower=abs(abs(z[:, 0])**2-abs(z[:, 1])**2).max(),
                  parentAmplitude=max(abs(level).max() for level in registration(z)))
    assert max(errors.values()) < 1e-12
    full = k@unitary
    duplicate = full.copy()
    duplicate[:, 1] = duplicate[:, 0]
    ratio = abs(np.linalg.det(duplicate)/np.linalg.det(full))**2
    np.testing.assert_allclose(abs(np.linalg.det(full)/np.linalg.det(k)), 1, atol=1e-10, rtol=0)
    assert ratio < 1e-20
    return dict(errors=errors, power=np.sum(abs(z[:, 0])**2),
                differencePower=np.linalg.norm(z[:, 0]-z[:, 1])**2,
                duplicateRatio=ratio)


def polarized(a, q):
    """Read projected total power for individual and paired unit inputs."""
    i, j = np.triu_indices(21, 1)
    e = np.eye(21)
    trials = np.column_stack([e, (e[:, i]+e[:, j])/np.sqrt(2),
                              (e[:, i]+1j*e[:, j])/np.sqrt(2)])
    z = q.T@(a@(q@trials))
    powers = (abs(z)**2).sum(axis=0)
    single = powers[:21]
    summed, shifted = np.split(powers[21:], 2)
    avg = (single[i]+single[j])/2
    gram = np.diag(single.astype(complex))
    gram[i, j] = summed-avg-1j*(shifted-avg)
    gram[j, i] = gram[i, j].conj()
    return gram


def trial(a, t):
    q = Q[:, np.argsort(GRADE, kind='stable')]
    raw = a@q
    k = q.T@raw
    gram = polarized(a, q)
    np.testing.assert_allclose(gram, k.conj().T@k, atol=1e-14, rtol=0)
    # Receiver grade powers from three successive four-child sums.
    sizes = [np.sum(abs(v)**2) for v in registration(q@k)]
    received = np.diff([*reversed(sizes), np.sum(abs(q@k)**2)])
    rows = []
    for i, j in [(0, 1), (1, 5), (5, 21)]:
        g = gram[i:j, i:j]
        s = g.copy()
        if i:
            s -= gram[i:j, :i]@np.linalg.solve(gram[:i, :i], gram[:i, i:j])
        assert np.linalg.eigvalsh(s).min() > 0
        rows.append(dict(size=j-i, power=g.trace().real,
                         logSeparate=np.linalg.slogdet(g)[1]/np.log(10),
                         logConditional=np.linalg.slogdet(s)[1]/np.log(10)))
    np.testing.assert_allclose(received, [row['power'] for row in rows], atol=1e-12, rtol=0)
    volume = 2*np.log10(np.linalg.svd(k, compute_uv=False)).sum()
    joint = sum(row['logConditional'] for row in rows)
    separate = sum(row['logSeparate'] for row in rows)
    columns = np.log10(np.diag(gram).real).sum()
    assert abs(joint-volume) < 1e-6 and volume < separate < columns
    return dict(t=t, grades=rows, logColumns=columns, logSeparate=separate,
                logConditional=joint, logVolume=volume)


def metadata():
    prefixes()
    block = propagator()
    return dict(witness=witness(block(1)), probes=21**2,
                rows=[trial(block(t), t) for t in (.75, 1., 1.25, 1.5, 2.)])


if __name__ == '__main__':
    data = json.dumps(metadata(), indent=2, allow_nan=False)
    path = Path(__file__).resolve().parent.parent/'scratch/det28/tree28.json'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data+'\n')
    print(data)
