"""Closed-surface tests of a trial carrier-phase potential, Study 25."""
import json

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root

from field25 import ball, excess
from throat25 import seed


class Cuts:
    """Dimensionless graph flux, with zero exterior perturbation."""

    def __init__(self, xyz, layer):
        depth = int(layer.max())
        self.n = len(layer)
        self.inner = layer < depth
        self.guess = -.4*(depth-layer[self.inner])
        # Nearest-neighbor bonds. Check valence and layer orientation.
        dr = xyz[:, None, :] - xyz[None, :, :]
        i, j = np.where(((dr**2).sum(axis=2) == 3) & (layer[:, None] < layer[None, :]))
        self.i, self.j = i, j
        self.missing = 4 - np.bincount(np.r_[i, j], minlength=self.n)
        assert np.all(self.missing >= 0) and not self.missing[self.inner].any()
        assert np.all(layer[j] == layer[i]+1)
        # Include every site inside each sphere, including inward-pointing edges.
        r2 = (xyz**2).sum(axis=1)
        self.radii2 = np.unique(r2[r2 < r2[~self.inner].min()])
        self.inside = np.vstack([layer <= k for k in range(depth)] +
                                [r2 <= k for k in self.radii2]).astype(int)
        self.crossing = self.inside[:, i]-self.inside[:, j]

    def divergence(self, f):
        return np.bincount(self.i, f, self.n)-np.bincount(self.j, f, self.n)

    def drive(self, phi, d):
        norm2 = np.bincount(self.i, d*d, self.n) + np.bincount(self.j, d*d, self.n)
        return .5*np.sqrt(norm2+self.missing*phi**2)

    def flux(self, phi, nonlinear):
        d = phi[self.j]-phi[self.i]
        if not nonlinear:
            return d
        g = self.drive(phi, d)
        gain = g/(1+g)
        return d*.5*(gain[self.i]+gain[self.j])

    def measure(self, phi, nonlinear):
        f = self.flux(phi, nonlinear)
        flux = self.crossing@f
        np.testing.assert_allclose(flux, self.inside@self.divergence(f), atol=1e-14)
        return flux

    def control(self, nonlinear):
        # Solve for a unit positive charge, fixing the last layer at zero.
        phi = np.zeros(self.n)
        def residual(inner):
            phi[self.inner] = inner
            div = self.divergence(self.flux(phi, nonlinear))
            div[0] -= 1
            return div[self.inner]
        sol = root(residual, self.guess, tol=1e-11)
        assert sol.success and max(abs(residual(sol.x))) < 1e-10, (sol.message, sol.fun)
        flux = self.measure(phi, nonlinear)
        assert max(abs(flux-1)) < 1e-10
        return dict(center=float(phi[0]), flux=flux.tolist())


def release(depth, x, tol=2e-9):
    xyz, layer, h, p, z, mu = ball(depth)
    cuts = Cuts(xyz, layer)
    v0 = np.zeros(len(z), complex)
    v0[:132] = x
    base = z[p]
    nz = excess(base)

    def rhs(_, v):
        f = h@v-mu*v
        f[p] += excess(base+v[p])-nz
        return -1j*f

    assert np.max(abs(rhs(0., np.zeros_like(v0)))) == 0
    times = np.linspace(0., 4., 65)
    sol = solve_ivp(rhs, (0., times[-1]), v0, method='DOP853', t_eval=times,
                    rtol=tol, atol=tol*1e-4)
    assert sol.success
    local = z.reshape(-1, 132)
    phi = (sol.y.T.imag.reshape(len(times), -1, 132)*local).sum(axis=2)/(local**2).sum(axis=1)
    result = dict(depth=depth, cells=len(layer), times=times.tolist(),
                  bonds=abs(cuts.crossing).sum(axis=1).tolist(),
                  radii2=cuts.radii2.tolist(), tolerance=tol)
    # Bond signs test robustness under any strictly positive conductances.
    delta = phi[:, cuts.j]-phi[:, cuts.i]
    result['drops'] = [dict(low=float(v.min()), high=float(v.max()))
                       for k in range(depth)
                       for v in [delta[-1, layer[cuts.i] == k]]]
    # Each edge contributes twice at half weight. Sort by descending drive.
    mask = layer[cuts.i] == 2
    endpoints = np.r_[cuts.i[mask], cuts.j[mask]]
    drive = cuts.drive(phi[-1], delta[-1])[endpoints]
    contributions = np.tile(delta[-1, mask]/2, 2)
    partial = np.cumsum(contributions[np.argsort(-drive)])
    result['largestPrefix'] = float(partial.max())
    for name, nonlinear in [('linear', False), ('aqual', True)]:
        f = np.array([cuts.measure(a, nonlinear) for a in phi])
        result[name] = dict(control=cuts.control(nonlinear), flux=f.tolist(),
                            coarseMeanFlux=((f[:-2:2]+f[2::2]).mean(axis=0)/2).tolist(),
                            meanFlux=((f[:-1]+f[1:]).mean(axis=0)/2).tolist(),
                            fluxOfMean=cuts.measure((phi[:-1]+phi[1:]).mean(axis=0)/2,
                                                     nonlinear).tolist())
    return result


def metadata():
    x = seed()
    small, large = release(3, x), release(4, x)
    for result in (small, large):
        assert result["drops"][1]["low"] > .004 and result["largestPrefix"] < -.00024
    checks = {}
    for name in ('linear', 'aqual'):
        rows = large[name]
        f = np.asarray(rows['flux'])[:, :3]
        g = np.asarray(small[name]['flux'])[:, :3]
        boundary = np.max(abs(f-g), axis=0)
        assert np.max(boundary/np.max(abs(f), axis=0)) < .001
        for k in ('meanFlux', 'fluxOfMean', 'coarseMeanFlux'):
            assert rows[k][1] > 0 > rows[k][2]
        assert f[-1, 1] > 0 > f[-1, 2]
        checks[name] = dict(maxDepthChange=boundary.tolist(),
                            maxRelativeToPeak=(boundary/np.max(abs(f), axis=0)).tolist())
    return dict(small=small, large=large, checks=checks)


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2, allow_nan=False))
