"""Regional phase balance and a driven steady control. See LAW25.md."""
import json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root
from records19 import force
from field25 import ball
from throat25 import seed


def metadata():
    _, layer, h, pairs, z, mu = ball(2)
    baseline = force(z[:, None], h, pairs)[:, 0]
    # Native force difference imposes zero exterior perturbation, even at the rim.
    def derivative(v):
        return -1j*(force((z+v)[:, None], h, pairs)[:, 0]-baseline-mu*v)

    # Use explicit directed hopping entries crossing each cut, independently
    # of the native sparse matrix product in derivative.
    links = h.tocoo()
    levels = np.repeat(layer, 132)
    masks = [levels <= j for j in range(3)]
    cuts = []
    for keep in masks:
        crossed = keep[links.row] & ~keep[links.col]
        cuts.append((links.row[crossed], links.col[crossed], links.data[crossed]))

    def currents(v):
        return np.array([-2*w @ (v[i].real*v[j].imag-v[i].imag*v[j].real)
                         for i,j,w in cuts])

    def contact(p):
        r = np.linalg.norm(p[pairs], axis=1)/np.sqrt(2.)
        assert max(r) < 1.
        return r/(1.-r)

    f0 = contact(z)
    def sources(v):
        s = (contact(z+v)-f0)*np.sum(z[pairs]*v.imag[pairs], axis=1)
        return np.array([s[m[pairs[:, 0]]].sum() for m in masks])

    def regional(x):
        return np.array([x[m].sum() for m in masks])

    def check(v):
        dv = derivative(v)
        dq = regional(2*(v.conj()*dv).real)
        s, j = sources(v), currents(v)
        # Total-field continuity on the two interior cuts (full coordination).
        total = regional(2*((z+v).conj()*dv).real)+currents(z+v)
        err = max(max(abs(dq+2*s+j)), max(abs(total[:2])))
        assert err < 1e-12
        return dict(source=s.tolist(), outwardFlux=j.tolist(), powerRate=dq.tolist(),
                    error=err)

    rng = np.random.default_rng(2501)
    random = check(.03*(rng.normal(size=z.size)+1j*rng.normal(size=z.size)))
    assert min(abs(np.array(random['outwardFlux'][:2]))) > 1e-6

    # Clamp every first-shell site, solving only the unforced central equation.
    v = np.zeros(z.size, complex)
    drive = .10+.20j
    v[levels == 1] = drive*z[levels == 1]
    def residual(x):
        v[:132] = x[:132]+1j*x[132:]
        d = derivative(v)[:132]
        return np.r_[d.real, d.imag]

    result = root(residual, np.r_[drive.real*z[:132], drive.imag*z[:132]],
                  options={'xtol': 1e-11})
    error = np.linalg.norm(residual(result.x))
    assert result.success and error < 1e-11
    control = []
    for x in (v, v.conj()):
        c = check(x)
        control.append(dict(source=c['source'][0], outwardFlux=c['outwardFlux'][0],
                            totalFlux=currents(z+x)[0], residual=np.linalg.norm(derivative(x)[:132])))
    assert control[0]['source'] > 1e-4
    assert abs(control[0]['source']+control[1]['source']) < 1e-14
    for c in control:
        assert max(abs(c['totalFlux']), abs(2*c['source']+c['outwardFlux']), c['residual']) < 1e-11

    # Independent time integration of both terms on the right-hand side.
    initial = np.zeros(z.size, complex)
    initial[:132] = seed()
    q0 = regional(abs(initial)**2)
    def rhs(t, y):
        x = y[:-6]
        return np.r_[derivative(x), sources(x), currents(x)]

    sol = solve_ivp(rhs, (0., 3.), np.r_[initial, np.zeros(6)], method='DOP853',
                    rtol=1e-12, atol=1e-15, t_eval=[.5, 1., 2., 3.])
    assert sol.success
    rows = []
    for t, y in zip(sol.t, sol.y.T):
        x = y[:-6]
        check(x)
        dq = regional(abs(x)**2)-q0
        s, j = y[-6:].real.reshape(2, 3)
        err = max(abs(dq+2*s+j))
        assert err < 1e-10 and j[-1] == 0.
        rows.append(dict(t=t, change=dq.tolist(), sourceIntegral=s.tolist(),
                         outwardIntegral=j.tolist(), error=err))
    assert abs(j[0]) > 1e-6 and abs(s[0]) > 1e-6
    return dict(random=random, control=control, depth=2, release=rows)


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2, allow_nan=False))
