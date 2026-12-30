"""Study 28. Static mechanical derivatives after constraining the carrier."""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import eigh, eigvalsh, solve, qr
from acoustic import H, zero, pairs
from singer27 import readout

q, _, _ = readout()
X, Y = np.zeros((2, 264, 21))
X[64:128], Y[132:196] = q, q
I = np.eye(264)
h = H(1, zero).real
hop = h-H(0, zero).real
grad = np.array([H(1, e*np.pi/2).imag for e in np.eye(3)])
ports = np.column_stack([pairs[:, 0]//64 == j for j in (1, 2)])
assert np.all(ports.sum(axis=0) == 12)


def settle(V, penalty=0., dg=0.):
    """V spans the allowed subspace for both quadratures."""
    g = 1 + dg*ports[:, 0]
    d = np.zeros(264)
    free = V.T@(h+penalty*(X@X.T))@V
    for _ in range(80):
        w, U = eigh(free + V.T@(d[:, None]*V), subset_by_index=[0, 0])
        u = V@U[:, 0]
        u *= np.sign(u[128])
        z = np.sqrt(6.)*u
        a = z[pairs]
        r = np.linalg.norm(a, axis=1)/np.sqrt(2)
        assert 0 < min(r) <= max(r) < 1
        f = r/(1-r)
        old = d[pairs[:, 0]]
        d[pairs] = (g*f)[:, None]
        if max(abs(old-g*f)) < 2e-13:
            break
    else:
        raise AssertionError('Unsettled carrier')
    assert abs(z@z-6) < 1e-12
    B = free + V.T@((d-w[0])[:, None]*V)
    assert np.linalg.norm(B@(V.T@u)) < 2e-10
    D = np.zeros_like(h)
    for ij, v, l in zip(pairs, a, g/(2*r*(1-r)**2)):
        D[np.ix_(ij, ij)] = l*np.outer(v, v)
    drives = np.zeros((264, 4))
    drives[pairs, :2] = (f[:, None]*a)[:, :, None]*ports[:, None, :]
    drives[:, 2:] = np.column_stack([X@(X.T@z), Y@(Y.T@z)])
    energies = 4*(-np.log1p(-r)-r-r*r/2)@ports
    return u, w[0], B, B+V.T@D@V, V.T@drives, energies


def measurement(pin=None, penalty=0., verify=False):
    V = I if pin is None else qr(pin, mode='full')[0][:, pin.shape[1]:]
    u, mu, B, A, F, energy = settle(V, penalty)
    if pin is not None:
        assert np.linalg.norm(pin.T@u) < 1e-12
    b = V.T@u
    gap = eigvalsh(B, subset_by_index=[1, 1])[0]
    mass = eigvalsh(A, subset_by_index=[0, 0])[0]
    v = (grad@u)@V
    tensor = -.5*(u@hop@u)*np.eye(3)
    for i in range(3):
        for j in range(i):
            tensor[i,j] = tensor[j,i] = -u[:132]@grad[3-i-j,:132,132:]@u[132:]
    tensor -= v@solve(B+np.outer(b,b), v.T, assume_a='pos')
    beta = tensor[0,0]
    assert min(gap, mass, abs(beta)) > 1e-4
    # Direct Bloch check of the weakest principal direction.
    values, axes = eigh(tensor)
    k = .003
    delta = V.T@(H(1, k*axes[:, 0])-h)@V
    observed = eigvalsh(B+delta, subset_by_index=[0, 0])[0]/k**2
    assert abs(observed-values[0]) < 2e-5, (observed, values[0])
    a, c = X.T@u, Y.T@u
    pole = np.linalg.norm(a)*np.linalg.norm(c)/abs(beta)
    response = solve(A, np.column_stack([F, b]), assume_a='pos')
    R, m = response[:, :-1], response[:, -1]
    relaxed = -2*F.T@R
    fixed = -2*F.T@(R-np.outer(m, b@R)/(b@m))
    np.testing.assert_allclose(relaxed, relaxed.T, atol=1e-12)
    np.testing.assert_allclose(fixed, fixed.T, atol=1e-12)
    data = dict(mu=mu, beta=beta, minBeta=values[0], observed=observed, amplitudeGap=mass, phaseGap=gap,
                energy=energy.tolist(), mixed=relaxed[1, 0], fixedQ=fixed[1, 0],
                contrast=relaxed[3, 2], phase=pole, phaseControl=1/beta,
                launchOverlap=np.linalg.norm(a))
    if verify:
        step = .0001
        numeric = (settle(V, penalty, step)[-1][1]-settle(V, penalty, -step)[-1][1])/(2*step)
        assert abs(numeric-fixed[1, 0]) < 2e-9
        data['finiteDifference'] = numeric
        rows = []
        for k in [.01, .002, .001]:
            L = V.T@(H(1, np.array([k, 0., 0.]))-h)@V
            R = -2*F.T@solve(A+L, F, assume_a='pos')
            S = k*k*Y.T@V@solve(B+L, V.T@X, assume_a='her')
            np.testing.assert_allclose(R, R.conj().T, atol=1e-12)
            rows.append(dict(k=k, mixed=R[1, 0].real, scaled=k*k*abs(R[1, 0]),
                             phase=np.linalg.norm(S, ord=2)))
        assert abs(rows[-1]['phase']-pole) < 5e-4
        assert abs(rows[-1]['scaled']/rows[-2]['scaled']-.25) < 1e-5
        data['rows'] = rows
    return data


def metadata():
    base = measurement(verify=True)
    assert abs(base['phase']-.88446342) < 1e-7
    rotated = np.linalg.qr(np.random.default_rng(28).normal(size=(21,21)))[0]
    pins = [measurement(X[:, j:j+1], verify=j in (0, 7, 14)) for j in range(21)]
    other = [measurement((X@rotated)[:, j:j+1]) for j in range(21)]
    from det28_data import cosine_basis
    rotated_x=X@cosine_basis()
    cosine=[measurement(rotated_x[:, j:j+1]) for j in range(21)]
    total = measurement(X)
    sweep = [dict(t=t, **measurement(penalty=1/t-1)) for t in (.1,.01,.001,.0001,.00005)]
    assert [j for j, r in enumerate(pins) if r['minBeta'] < 0] == [14]
    assert all(r['minBeta'] > .02 for r in other)
    assert all(r["minBeta"]>.05 and r["fixedQ"]>.004 for r in cosine)
    for r in pins+other:
        assert r['mixed'] < -.01 and r['contrast'] < -.2
        assert r['fixedQ'] > .001 and r['phase'] > .8
    assert total['phase'] < 1e-12 and total['mixed'] < -.001
    lo, hi = sweep[-1], sweep[-2]
    assert abs(lo['phase']/hi['phase']-.5) < .001
    assert abs(lo['contrast']/hi['contrast']-.25) < .001
    assert abs(lo['mixed']/total['mixed']-1) < .002
    assert all(r['minBeta'] < 0 for r in sweep)
    return dict(base=base, pins=pins, rotated=other, cosine=cosine, total=total, sweep=sweep)


if __name__ == '__main__':
    data = json.dumps(metadata(), indent=2, allow_nan=False)
    path = Path(__file__).resolve().parent.parent/'scratch/det28/charge28.json'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data+'\n')
    print(data)
