"""Study 25. Three-dimensional perturbations about a real periodic carrier."""
from functools import lru_cache
import numpy as np
from acoustic import background
from records19 import lattice


@lru_cache(None)
def carrier():
    unit, mu, _, _, _ = background(6.)
    return np.sqrt(6.)*unit.reshape(2,132), float(mu)


def ball(depth):
    """Sites, shell indices, native hopping, contacts, carrier, carrier frequency."""
    xyz, layer, h, p = lattice(depth)
    base, mu = carrier()
    z = base[layer % 2].ravel()
    residual = h@z-mu*z
    residual[p] += excess(z[p])
    assert np.max(abs(residual.reshape(-1,132)[layer < depth]),initial=0) < 1e-12
    return xyz, layer, h, p, z, mu


def excess(q):
    r = np.sqrt(np.mean(abs(q)**2,axis=1))
    if np.max(r) >= 1:
        raise ValueError("Exceeded contact capacity")
    return q*(r/(1-r))[:,None]


def run(depth, initial, end=12., tol=2e-9, stride=.125):
    """Integrate regional source and crossing currents separately inside the ODE."""
    from scipy.integrate import solve_ivp
    xyz, layer, h, p, z, mu = ball(depth)
    n = len(z)
    shells = depth+1
    cells = np.flatnonzero(np.r_[True, np.diff(layer)!=0])
    edges = h.tocoo()
    sel = layer[edges.row//132] < layer[edges.col//132]
    i, j, w = edges.row[sel], edges.col[sel], edges.data[sel]
    assert np.all(layer[j//132]-layer[i//132] == 1)
    assert np.all(np.diff(layer[i//132]) >= 0)
    start = np.flatnonzero(np.r_[True, np.diff(layer[i//132])!=0])
    base = z[p]
    r0 = np.linalg.norm(base,axis=1)/np.sqrt(2)
    f0 = r0/(1-r0)
    initial = np.asarray(initial).ravel()
    if len(initial)>n:
        raise ValueError("Seed extends beyond boundary")
    y = np.zeros(n+shells+depth,complex)
    y[:len(initial)] = initial
    ids = p.ravel()
    peak = 0.
    def rhs(t,y):
        nonlocal peak
        v = y[:n]
        q = v[ids].reshape(-1,2)
        u = q+base
        r = np.hypot(abs(u[:,0]),abs(u[:,1]))/np.sqrt(2)
        peak = max(peak,r.max())
        if peak >= 1:
            raise ValueError("Exceeded contact capacity")
        df = r/(1-r)-f0
        out = np.empty_like(y)
        dv = out[:n]
        dv[:] = h@v-mu*v
        dv[ids] += (f0[:,None]*q+df[:,None]*u).ravel()
        dv *= -1j
        src = (q.imag[:,0]*base[:,0]+q.imag[:,1]*base[:,1])*df
        out[n:n+shells] = np.cumsum(np.add.reduceat(src,24*cells))
        out[n+shells:] = -2*np.add.reduceat(w*(v[i].conj()*v[j]).imag,start)
        return out
    t = np.linspace(0,end,round(end/stride)+1)
    sol = solve_ivp(rhs,(0,end),y,t_eval=t,method='DOP853',rtol=tol,atol=tol*1e-4)
    if not sol.success:
        raise RuntimeError(sol.message)
    power = np.cumsum(np.add.reduceat(abs(sol.y[:n])**2,132*cells,axis=0),axis=0)
    src = sol.y[n:n+shells].real
    flux = np.vstack((sol.y[n+shells:].real,np.zeros(len(t))))
    err = np.max(abs(power-power[:,0:1]+2*src+flux))
    assert err < 1e-6, (depth, end, err, peak)
    return dict(depth=depth,count=len(xyz),t=t.tolist(),sites=np.cumsum(np.bincount(layer)).tolist(),
                power=power.tolist(),source=src.tolist(),flux=flux.tolist(),peak=float(peak),error=float(err))
