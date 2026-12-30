"""Independent field-to-core-to-field transfer checks for Study 31."""
import json
from pathlib import Path
from subprocess import check_output
import numpy as np
from scipy.integrate import solve_ivp
from reference.gfd64.model import full, tiles, f, c, contacts

H = full()
S, W = H[:128, :128], H[128:, :128]
axes = np.vstack([np.eye(3, dtype=int), -np.eye(3, dtype=int)])
U = np.column_stack([np.ones(6)/np.sqrt(6), axes/np.sqrt(2)])
Q = np.eye(6) - U @ U.T
K = np.eye(6) - 0.5 * ((axes @ axes.T) == 0)
# Integer coordinates in the reference are in quarters of a side half-length.
J = np.array([[int(f[i % 64] == c[i % 64] and
                     tuple((4 if i < 64 else -4)*v) in tiles[i % 64])
               for i in range(128)] for v in axes])
D = Q @ J
B = U @ W
modes = {'original': (W, np.zeros((4,4))), 'lift': (B, 0*K),
         'oct': (B, K), 'corner': (B+D, K)}
pairs = np.vstack([contacts, contacts + 64])


def check(x,y):
    np.testing.assert_allclose(x, y, rtol=1e-11, atol=1e-11)


def algebra():
    check(W @ W.T, 8*np.eye(4))
    check(U.T @ U, np.eye(4))
    check(K @ U, U * [-1,1,1,1])
    check(K @ Q, 2*Q)
    check(Q @ Q, Q)
    check(J @ J.T, 4*np.eye(6))
    check((J.sum(axis=0) > 0).sum(), 24)
    check(D @ W.T, np.zeros((6,4)))
    check(D @ D.T, 4*Q)
    check((B+D).T @ (B+D), W.T @ W + D.T @ D)
    assert np.linalg.matrix_rank(D, tol=1e-12) == 2
    assert np.linalg.matrix_rank(B+D) == 6
    delta = np.zeros(128)
    delta[1], delta[2] = 1/np.sqrt(2), -1/np.sqrt(2)
    check(W @ delta, np.zeros(4))
    check(np.linalg.norm(D @ delta)**2, 0.5)
    check(np.linalg.norm(D[:,1])**2, 1/3)
    check(D[:,0], np.zeros(6))
    # Integer Krylov test. 6Q = 6I - 11^T - 3 axes axes^T.
    sixD = (6*np.eye(6, dtype=int)-np.ones((6,6),dtype=int)-3*axes@axes.T) @ J
    check(sixD,6*D)
    s = S.astype(int).astype(object)
    v = (2*W.T).astype(int).astype(object)
    for _ in range(len(s)):
        assert not (sixD @ v).any()
        v = s @ v
    probes = W.T/np.sqrt(8)
    response = []
    for w in [-3., 0.5, 1.5, 4.]:
        out = {'frequency':w}
        for key, (b,k) in modes.items():
            m = b.T @ np.linalg.solve(w*np.eye(len(k))-k, b)
            alpha = 8/w if key in ('original','lift') else 8/(w+1)
            beta = 8/w if key in ('original','lift') else 8/(w-1)
            target = probes @ np.diag([alpha,beta,beta,beta]) @ probes.T
            if key == 'corner':
                target += D.T @ D/(w-2)
            check(m, target)
            check(probes.T @ m @ probes, np.diag([alpha,beta,beta,beta]))
            out[key] = [alpha, beta, float(delta @ m @ delta)]
        response.append(out)
    return response


def pulse(key, g=1, tile=1):
    b,k = modes[key]
    h = np.block([[S, b.T], [b, k]])
    z = np.zeros(len(h), complex)
    z[tile] = np.sqrt(6)
    def rhs(t, y):
        F = h @ y
        r = np.linalg.norm(y[pairs], axis=1)/np.sqrt(2)
        assert r.max() < 1
        F[pairs] += (g*r/(1-r))[:,None]*y[pairs]
        return -1j*F
    times = np.arange(257)/64
    if g:
        sol = solve_ivp(rhs, [0,4], z, method='DOP853', rtol=1e-12, atol=1e-14, t_eval=times)
        assert sol.success
        y = sol.y
    else:
        w,V = np.linalg.eigh(h)
        y = V @ ((V.T @ z)[:,None] * np.exp(-1j*w[:,None]*times))
    check(np.sum(abs(y)**2, axis=0), 6)
    return y


def engine_samples():
    """Run the actual JS engine independently for the same free pulse."""
    js = """
    const c=require('./core31')
    for(const g of [0,1])for(const key of c.models){
      const e=c.launch('off',1,g,key)
      e.step(1)
      console.log(JSON.stringify([g,key,Array.from(e.x),Array.from(e.y)]))
    }"""
    out = {}
    for row in check_output(['node','-e',js],cwd=Path(__file__).resolve().parent).splitlines():
        g,k,x,y = json.loads(row)
        out[g,'original' if k == 'native' else k] = np.array(x)+1j*np.array(y)
    return out


def metadata():
    result = {'response':algebra()}
    engine = engine_samples()
    for g in [0,1]:
        trials = {key:pulse(key,g) for key in modes}
        orig = trials['original']
        check(trials['lift'][:128], orig[:128])
        check(trials['lift'][128:], U @ orig[128:])
        check(Q @ trials['oct'][128:], 0)
        check(Q @ pulse('corner',g,0)[128:], 0)
        diff = U.T @ (trials['corner'][128:]-trials['oct'][128:])
        if not g:
            check(diff,0)
        else:
            assert np.linalg.norm(diff[:,64]) > .03
        row = {'projectedCoreDifference':float(np.linalg.norm(diff[:,64]))}
        for name,z in trials.items():
            engine_error = np.max(np.abs(engine[g,name]-z[:,64]))
            assert engine_error < 1e-9
            core = z[128:,64]
            dark = np.linalg.norm(Q @ core)**2 if len(core)==6 else 0.
            error = np.linalg.norm(z[:128,64]-orig[:128,64])
            if name in ('oct','corner'):
                assert error > .01
            if name == 'corner':
                assert dark > .0001
            row[name] = dict(engineError=float(engine_error), surfaceError=float(error), darkPower=float(dark),
                             corePower=float(np.linalg.norm(core)**2))
        result['linear' if g==0 else 'unit'] = row
    return result


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2))
