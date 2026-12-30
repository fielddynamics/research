"""Predict the lowest band from parent coordinates and the eliminated child response.
Run without arguments to verify the shipped dashboard, or use --write to rebuild it.
"""
import argparse
import json
import subprocess
from spectral import A, ROOT, Lattice, case, check, np
from mass_audit import matrices
from scipy.linalg import block_diag, eigh, hadamard, solve
from scipy.optimize import brentq
from scipy.sparse import csr_matrix

RAY = np.array([1., 2., 3.])/np.sqrt(14)
COUPLINGS = [.25, .5, .75, .95, 1., 1.05, 1.25, 1.5, 2., 3.]
N = 72


def split_basis(lattice):
    """Check every compressed block against a separate five-cell coarse run."""
    w = hadamard(4)/2
    p = block_diag(np.kron(np.eye(32), w[:, :1]), np.eye(4))
    q = np.vstack([np.kron(np.eye(32), w[:, 1:]), np.zeros((4, 96))])
    t = np.column_stack([np.kron(np.eye(2), x) for x in (p, q)])
    check(t.T@t, np.eye(264), 0)
    js = """const {Engine}=require('./engine')
    const {v,j,ptr}=new Engine({mode:'coarse',count:5,kappa:1,omega:0,g:0}).H
    console.log(JSON.stringify([[...v],[...j],[...ptr]]))"""
    data = json.loads(subprocess.check_output(['node', '-e', js], cwd=ROOT))
    star = csr_matrix(tuple(data), shape=(180, 180)).toarray()
    check(t[:, :N].T@lattice.h@t[:, :N], np.kron(np.eye(2), star[:36, :36]))
    check(p.T@lattice.m@p, star[:36, 36:].reshape(36, 4, 36).transpose(1, 0, 2))
    return t


def derivatives(lattice, t, kappa):
    """H, dH/dk and d²H/dk² in the parent and detail basis at Γ."""
    for order in range(3):
        factors = (1j*(A@RAY))**order
        link = kappa*np.einsum('i,ijk->jk', factors, lattice.C)
        h = link + link.conj().T
        if order == 0:
            h += lattice.h
        yield t.T@(h if order == 1 else h.real)@t


def curvature(h, first, second):
    e, v = eigh(h)
    assert e[1]-e[0] > 1e-6
    u = v[:, 0]
    mix = v.conj().T@first@u
    check(mix[0], 0)
    d = .5*np.vdot(u, second@u).real + np.sum(abs(mix[1:])**2/(e[0]-e[1:]))
    assert d > 0
    return d, e[0], u


def predict(h, first, second):
    """Only detail (192) and parent (72) eigensolves enter the prediction."""
    a, b, c = h[:N, :N], h[:N, N:], h[N:, N:]
    parent, _, _ = curvature(a, first[:N, :N], second[:N, :N])
    levels, modes = eigh(c)
    coupling = b@modes

    def schur(energy):
        return a + (coupling/(energy-levels))@coupling.T

    def residual(energy):
        return eigh(schur(energy), eigvals_only=True, subset_by_index=(0, 0))[0]-energy

    low = -np.max(np.abs(h).sum(axis=1))-1
    high = levels[0]-1e-6
    energy = brentq(residual, low, high, xtol=1e-14)
    g = (modes/(energy-levels))@modes.T
    lift = np.vstack([np.eye(N), g@b.T])
    slope = -b@g@g@b.T
    check(np.eye(N)-slope, lift.T@lift)
    delta = 1e-5
    check((schur(energy+delta)-schur(energy-delta))/(2*delta), slope, 1e-8)

    # Momentum derivatives hold E fixed. The second includes motion within Q.
    w = first@lift
    s1 = lift.T@w
    s2 = lift.T@second@lift + 2*w[N:].conj().T@g@w[N:]
    frozen, root, u = curvature(schur(energy), s1, s2)
    check(root, energy)
    z = 1/(1-u@slope@u)
    state = np.sqrt(z)*lift@u
    check(np.linalg.norm(state), 1.)
    check(h@state, energy*state)
    return np.array([parent, frozen, z*frozen]), z, energy, state


def audit(reference, lattice, t, kappa, prediction):
    """Independent finite-displacement calculation from GFD64 and port CSV."""
    d, z, energy, state = prediction
    h = reference(kappa, np.zeros(3)).real
    e, v = eigh(h)
    check(energy, e[0])
    check(abs(v[:, 0]@t@state), 1)
    check(np.linalg.norm(t[:, :N].T@v[:, 0])**2, z)

    def bottoms(step):
        # Directly solve the detail equations with E frozen to the full Γ energy.
        m = reference(kappa, step*RAY)
        ht = t.T@m@t
        a, b, c = ht[:N, :N], ht[:N, N:], ht[N:, N:]
        frozen = a + b@solve(e[0]*np.eye(len(c))-c, b.conj().T, assume_a='her')
        return np.array([eigh(x, eigvals_only=True, subset_by_index=(0, 0))[0]
                         for x in (a, frozen, m)])

    base = bottoms(0)
    check(base[1:], e[0])
    direct = (16*(bottoms(.005)-base)-(bottoms(.01)-base))/(3*.01**2)
    check(direct, d, 5e-9)
    if kappa == 1:
        for k in (np.zeros(3), .37*RAY):
            transformed = t.T@lattice.mat(k)@t
            check(eigh(transformed, eigvals_only=True), eigh(reference(1, k), eigvals_only=True))
    return np.max(abs(direct-d))


def experiment(law):
    lattice = Lattice(law)
    t = split_basis(lattice)
    reference = matrices(law)
    errors, masses = [], []
    for kappa in COUPLINGS:
        prediction = predict(*derivatives(lattice, t, kappa))
        errors.append(audit(reference, lattice, t, kappa, prediction))
        d, z, energy, _ = prediction
        masses.append(.5/d)
        if kappa == 1:
            m = masses[-1]
            print(law, 'at κ = 1, energy', energy, 'Z', z, 'D', d, 'm*', m)
            stats = [['Parent power', f'{100*z:.2f}%'], ['Frozen m*', f'{m[1]:.5f}'],
                     ['Full m*', f'{m[2]:.5f}']]
            finding = (f'At κ = 1, allowing the child response to vary with energy '
                       f'increases the frozen band mass by {100*(1/z-1):.1f}%.')
    print('PASS', law, 'coarse compression, derivative metric, spectrum, max |ΔD|', max(errors))
    return case(lattice.name+' · inertia', COUPLINGS, 'Port coupling κ', 'Band mass m*',
                dict(zip(['Parent only', 'Frozen', 'With memory'], np.array(masses).T)),
                stats, finding,
                'Two periodic cells, g = ω = 0. Keep 72 parent amplitudes and solve for the '
                'response of 192 child contrasts. Freeze that response in energy or retain its derivative.',
                'This measures curvature near Γ in lattice units. It does not establish a particle rest mass.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    result = dict(inertia=[experiment(law) for law in ('resolved', 'uniform')])
    if args.write:
        data = json.dumps(result, ensure_ascii=False, separators=(',', ':'), allow_nan=False)
        (ROOT/'inertia.js').write_text('// Generated by inertia.py --write\nconst Inertia='+data+
                                     "\nif(typeof module!=='undefined')module.exports=Inertia\n")
    js = "console.log(JSON.stringify(require('./inertia')))"
    saved = json.loads(subprocess.check_output(['node', '-e', js], cwd=ROOT))
    for a, b in zip(result['inertia'], saved['inertia'], strict=True):
        for row, old in zip(a['series'], b['series'], strict=True):
            check(row.pop('values'), old.pop('values'), 1e-8)
    assert result == saved
    print('PASS inertia dashboard')


if __name__ == '__main__':
    main()
