"""Spin-resolved Lindhard RPA and forward KL, in Hartree per electron.

Standalone Python 3. No reference files or fitted physical coefficients.
NumPy and SciPy suffice. Run with --help for table and direct modes.
"""
import argparse
import csv
from functools import lru_cache
import numpy as np
from numpy.polynomial import chebyshev as ch
from scipy.special import roots_legendre

PI = np.pi
K0 = (9 * PI / 4)**(1/3)
NAMES = ("RPA", "FKL")


def lindhard(x, y):
    """Dimensionless F(q/(2k), omega/(qk)) at imaginary frequency."""
    x, y = np.broadcast_arrays(x, y)
    radius = np.hypot(x, y)
    near = radius < 4.
    a, b = x[near], y[near]
    out = np.empty_like(radius)
    # The static endpoint F(1,0)=1/2 has a removable log singularity.
    den = (1-a)**2+b*b
    logratio = np.log1p(4*a/np.where(den==0,1.,den))
    out[near] = (.5 + (1-a*a+b*b)*logratio/(8*a)
                 - .5*b*np.arctan2(2*b, b*b+a*a-1))
    # Expand the complex log before subtracting large terms at high momentum.
    zinv = 1/(x[~near]+1j*y[~near])
    w = zinv**2
    s = 0.
    for j in range(12, -1, -1):
        s = s*w + 1/((2*j+1)*(2*j+3))
    out[~near] = (zinv*s).real/x[~near]
    return out


@lru_cache(None)
def gauss(order):
    nodes, weights = roots_legendre(order)
    return .5*(nodes+1), .5*weights


def measure(zeta, order=20):
    """Return U/rs and weights in x^3 dx dy, including the infinite tails."""
    zeta = abs(float(zeta))
    if not 0 <= zeta <= 1:
        raise ValueError("spin polarization must be in [-1,1]")
    spin = [(1+s*zeta)**(1/3) for s in (1, -1) if 1+s*zeta > 0]
    # Split at each spin Fermi surface and resolve its weak log singularity.
    edges = {0., .0001, .001, .01, .1, .5, 1., 2., 6., 30., 150., 750.}
    for a in spin:
        edges.update([.1*a, .98*a, a, 1.02*a])
    edges = np.array(sorted(edges))
    t, w = gauss(order)
    dx = np.diff(edges)[:, None]
    x = np.r_[(edges[:-1, None]+dx*t).ravel(), edges[-1]/(1-t)][:, None]
    wx = np.r_[(dx*w).ravel(), edges[-1]*w/(1-t)**2][:, None]
    v, wv = gauss(2*order+8)
    scale = np.maximum(x, 1.)
    y = scale*(v/(1-v))**2
    wy = 2*scale*wv*v/(1-v)**3
    response = sum(a*lindhard(x/a, y/a) for a in spin)/2
    if not np.all(response > 0):
        raise ArithmeticError("nonpositive Lindhard response")
    return (response/(PI*K0*x**2)).ravel(), (x**3*wx*wy).ravel()


def kernels(u):
    """L=u-log(1+u) and W=log(1+u)-u/(1+u)."""
    log = np.log1p(u)
    l = u-log
    small = u < .001
    v = u[small]
    l[small] = v**2*(.5-v*(1/3-v*(.25-v*(.2-v/6))))
    # L+W=u*m. Compute W from this sum only where cancellation is mild.
    w = log-u/(1+u)
    w[small] = v*v/(1+v)-l[small]
    return l, w


def direct(rs, zeta=0., order=20):
    """For scalar or vector rs, return energies in columns RPA and FKL."""
    rs = np.asarray(rs, dtype=float)
    if np.any(rs <= 0) or not np.all(np.isfinite(rs)):
        raise ValueError("rs must be positive")
    base, weights = measure(zeta, order)
    value = np.empty((rs.size, 2))
    for i, r in enumerate(rs.ravel()):
        l, w = kernels(r*base)
        value[i] = -12/PI*(K0/r)**2*np.array([weights@l, weights@w])
    return value.reshape(rs.shape+(2,))


def pz81(rs, zeta):
    """Published local correlation parameterization, used only for comparison."""
    r = np.asarray(rs, dtype=float)
    def branch(a, b, c, d, g, b1, b2):
        return np.where(r < 1, (a+c*r)*np.log(r)+b+d*r,
                        g/(1+b1*np.sqrt(r)+b2*r))
    e0 = branch(.0311, -.048, .002, -.0116, -.1423, 1.0529, .3334)
    e1 = branch(.01555, -.0269, .0007, -.0048, -.0843, 1.3981, .2611)
    h = ((1+zeta)**(4/3)+(1-zeta)**(4/3)-2)/(2**(4/3)-2)
    return e0+(e1-e0)*h


def build(path, nr=112, ns=48, order=20):
    """Project quadrature values onto a tensor Chebyshev grid in log rs and d.

    d=(1-zeta^2)^(1/3). Interpolate the endpoint and the divided difference
    (e(zeta)-e(1))/d^3 separately. This keeps both spin potentials finite.
    """
    lo, hi = np.log([1.e-3, 1.e11])
    a, b = ch.chebpts1(nr), ch.chebpts1(ns)
    rs = np.exp((a+1)*.5*(hi-lo)+lo)
    scale = (1+rs)**.75
    end = direct(rs, 1., order)
    diff = []
    for d in .5*(1+b):
        zeta = np.sqrt(1-d**3)
        diff.append((direct(rs, zeta, order)-end)*(scale/d**3)[:, None])
    # Interpolation of integral data only. No PZ81 or atom data enter.
    ia = np.linalg.inv(ch.chebvander(a, nr-1))
    ib = np.linalg.inv(ch.chebvander(b, ns-1))
    endpoint = ia@(scale[:, None]*end)
    coeff = np.einsum("ik,kjm,lj->mil", ia, np.transpose(diff,(1,0,2)), ib)
    np.savez(path, lo=lo, hi=hi, endpoint=endpoint.T, coeff=coeff, order=order)


class Table:
    """Evaluate energy, rs*dE/drs and dE/dzeta from a saved projection."""
    def __init__(self, path, model="FKL"):
        ix = NAMES.index(model)
        with np.load(path) as tab:
            self.lo, self.hi = float(tab["lo"]), float(tab["hi"])
            end, coeff = tab["endpoint"][ix], tab["coeff"][ix]
        # d^3 = ((1+b)/2)^3. Evaluate d^3 * diff as products so that the
        # endpoint derivative is well defined even at full polarization.
        self.end = end
        self.dend = ch.chebder(end)
        self.coeff = coeff
        self.dx = ch.chebder(coeff, axis=0)
        self.db = ch.chebder(coeff, axis=1)

    def __call__(self, density):
        """Lattice 09 callback. Return e_c and d(n*e_c)/dn_spin in Hartree."""
        d = np.asarray(density, dtype=float)
        if d.shape[0] != 2 or np.any(d < 0):
            raise ValueError("provide up and down densities in atomic units")
        n = np.maximum(d.sum(axis=0),1e-32)
        z = np.clip((d[0]-d[1])/n, -1., 1.)
        e, er, ez = self.evaluate(np.cbrt(3/(4*np.pi*n)),z)
        return e, e-er/3+ez*np.stack([1-z,-1-z])

    def evaluate(self, rs, zeta):
        r, z = np.broadcast_arrays(np.asarray(rs,float), np.asarray(zeta,float))
        t = np.log(r)
        if np.any((t<self.lo-1.e-12)|(t>self.hi+1.e-12)|(np.abs(z)>1.000000000001)):
            raise ValueError("outside table domain")
        z = np.clip(z, -1., 1.)
        scale = (1+r)**(-.75)
        x = 2*(t-self.lo)/(self.hi-self.lo)-1
        h = 1-z*z
        d = np.cbrt(h)
        b = 2*d-1
        # Dense basis evaluation avoids materializing the product tensor.
        nr, ns = self.coeff.shape
        vx = ch.chebvander(x.ravel(), nr-1)
        vb = ch.chebvander(b.ravel(), ns-1)
        def ev(c):
            return np.einsum("ij,ij->i",vx[:,:c.shape[0]]@c,
                             vb[:,:c.shape[1]]).reshape(r.shape)
        f = ev(self.coeff)
        e = scale*((vx@self.end).reshape(r.shape)+h*f)
        et = (scale*((vx[:,:-1]@self.dend).reshape(r.shape)+h*ev(self.dx))
              *2/(self.hi-self.lo) - .75*r/(1+r)*e)
        ez = -2*z*scale*(f+(2*d/3)*ev(self.db))
        return e, et, ez


def grid(path, order):
    r = np.unique(np.r_[np.geomspace(.01,50,61),.1,1.,2.,5.,10.,20.])
    with open(path, "w", newline="") as fp:
        w = csv.writer(fp, lineterminator="\n")
        w.writerow(["rs","zeta","RPA_Ha","FKL_Ha","PZ81_Ha","FKL_minus_PZ81_Ha"])
        for z in np.linspace(0,1,11):
            values = direct(r,z,order)
            for radius, (l,f), p in zip(r,values,pz81(r,z)):
                w.writerow([radius,z,l,f,p,f-p])


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--rs",type=float,nargs="+",default=[.01,.1,1.,2.,5.,10.,50.])
    p.add_argument("--zeta",type=float,default=0.)
    p.add_argument("--order",type=int,default=20)
    p.add_argument("--grid",help="save spin and density comparisons to CSV")
    p.add_argument("--table",help="save Chebyshev coefficients to NPZ")
    p.add_argument("--nr",type=int,default=112)
    p.add_argument("--ns",type=int,default=48)
    args = p.parse_args()
    if not 0 <= args.zeta <= 1 or min(args.rs) <= 0 or args.order < 2:
        p.error("require positive rs, zeta in [0,1] and order >= 2")
    if args.grid:
        grid(args.grid,args.order)
    if args.table:
        build(args.table,args.nr,args.ns,args.order)
    print("rs          zeta        RPA_Ha           FKL_Ha           PZ81_Ha")
    for r,(l,f),p in zip(args.rs,direct(args.rs,args.zeta,args.order),pz81(args.rs,args.zeta)):
        print(f"{r:10.4g}  {args.zeta:.6f}  {l: .12f}  {f: .12f}  {p: .12f}")
