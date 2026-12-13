"""Nonrelativistic all-electron spherical spin-DFT in Hartree atomic units.

Scoring data are never imported here. The finite box is a numerical boundary,
especially important for anions with positive highest occupied eigenvalues.
"""
from dataclasses import dataclass
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.constants import physical_constants

EV = physical_constants["Hartree energy in eV"][0]
BOHR = physical_constants["Bohr radius"][0]*1e10
LNAME = "spdf"
MODELS = ("X", "PZ81", "KL")
ORDER = sorted([(n,l) for n in range(1,8) for l in range(min(n,4))],
               key=lambda nl:(sum(nl),nl[0]))


def fill(count):
    out = {}
    for n,l in ORDER:
        k = min(count,2*(2*l+1))
        if k:
            out[n,l] = k
            count -= k
        if not count:
            return out
    raise ValueError(count)


def label(cfg):
    return ".".join(f"{n}{LNAME[l]}{k}" for (n,l),k in sorted(cfg.items()) if k)


def configurations(z):
    """All allowed ns/(n-1)d transfers in d rows, f -> d options in f row."""
    cfg = fill(z)
    yield cfg
    for n, lo, hi in [(4,21,30),(5,39,48),(6,71,80)]:
        if lo <= z <= hi:
            for k in (1,2):
                if cfg[n-1,2]+k <= 10:
                    q = dict(cfg)
                    q[n,0] -= k
                    q[n-1,2] += k
                    yield {nl:c for nl,c in q.items() if c}
    if 57 <= z <= 70:
        for k in range(1,min(cfg[4,3],2)+1):
            q = dict(cfg)
            q[4,3] -= k
            q[5,2] = k
            yield {nl:c for nl,c in q.items() if c}


def spin_fills(cfg):
    # Spherical averages of maximum-spin subshell occupancies.
    up, down = {}, {}
    for (n,l),k in cfg.items():
        up[n,l] = min(k,2*l+1)
        if k>2*l+1:
            down[n,l] = k-2*l-1
    return up, down


def pz(rs, polarized):
    # Perdew & Zunger, Phys. Rev. B 23, 5048 (1981), Table XII.
    if polarized:
        a,b,c,d,g,b1,b2 = .01555,-.0269,.0007,-.0048,-.0843,1.3981,.2611
    else:
        a,b,c,d,g,b1,b2 = .0311,-.048,.0020,-.0116,-.1423,1.0529,.3334
    sr,lr = np.sqrt(rs),np.log(rs)
    h = 1+b1*sr+b2*rs
    return (np.where(rs<1, a*lr+b+c*rs*lr+d*rs,g/h),
            np.where(rs<1, a+rs*(c*(lr+1)+d),-g*(b1*sr/2+b2*rs)/h**2))


def xc(density, model):
    """Return energy per volume and both first derivatives, atomic units."""
    d = np.maximum(density,0.)
    n = np.maximum(d.sum(axis=0),1e-32)
    v = -np.cbrt(6/np.pi*d)
    energy = .75*(d*v).sum(axis=0)
    # A study may supply (energy per electron, spin potentials) for correlation.
    if callable(model):
        ec, vc = model(d)
        return energy+n*ec, v+vc
    if model == 'X':
        return energy,v
    if model == 'PZ81':
        rs = np.cbrt(3/(4*np.pi*n))
        z = np.clip((d[0]-d[1])/n,-1.,1.)
        norm = 2**(4/3)-2
        a,b = np.cbrt(1+z),np.cbrt(1-z)
        weight = ((1+z)*a+(1-z)*b-2)/norm
        dw = 4*(a-b)/(3*norm)
        e0,d0 = pz(rs,False)
        e1,d1 = pz(rs,True)
        ec = e0+(e1-e0)*weight
        v += ec-(d0+(d1-d0)*weight)/3
        v += (e1-e0)*dw*np.stack([1-z,-1-z])
    elif model == "KL":
        # A specified single-pole hypothesis, not determined by the graph.
        # R(iw)=p/(w^2+f^2), m=R/(1+R). Integrate -K(m)/pi per electron.
        f = .5*(3*np.pi**2*n)**(2/3)
        p = 16*np.pi*d[0]*d[1]/n
        om = np.sqrt(f*f+p)
        h = p/(om*(om+f))  # 1 - f/om
        ec = -.25*om*h*h
        df = .25*h*h*(3-h)
        dp = -h*(2-h)/(8*om)
        v += ec+2*f*df/3+dp*16*np.pi*d[::-1]**2/n
    else:
        raise ValueError(model)
    return energy+n*ec,v


class Grid:
    def __init__(self,z,points=720,box=55.):
        self.z = z
        r = np.sinh(np.linspace(0,np.arcsinh(box*z),points+2))/z
        h = np.diff(r)
        self.r = r[1:-1]
        self.h = h
        self.w = (h[1:]+h[:-1])/2
        self.vol = 4*np.pi*self.r**2*self.w
        self.diag = .5*(1/h[:-1]+1/h[1:])/self.w-z/self.r
        self.off = -.5/(h[1:-1]*np.sqrt(self.w[1:]*self.w[:-1]))
        self.size = points

    def multipole(self, weights, l=0):
        """r_<^l / r_>^(l+1) times radial bin weights, counting i=j once."""
        r = self.r
        left = np.cumsum(weights*r**l)/r**(l+1)
        right = np.cumsum((weights/r**(l+1))[::-1])[::-1]
        return left+r**l*(right-weights/r**(l+1))

    def levels(self, potential, l, number):
        diag = self.diag + l*(l+1)/(2*self.r**2) + potential
        _,vec = eigh_tridiagonal(diag,self.off,select="i",select_range=(0,number-1),
                                 check_finite=False,lapack_driver="stebz",tol=2e-12)
        vals = (diag[:,None]*vec**2).sum(axis=0)+2*(self.off[:,None]*vec[:-1]*vec[1:]).sum(axis=0)
        return vals,vec


@dataclass
class State:
    total: float
    v: np.ndarray
    rho: np.ndarray
    levels: dict
    iterations: int
    residual: float

    def outer(self):
        key = max(self.levels,key=lambda k:self.levels[k][0])
        return key,self.levels[key]


def solve(grid, cfg, model, guess=None, tolerance=2e-8, limit=65, mix=.45):
    if not cfg:
        return State(0., None, None, {}, 0, 0.)
    z,r = grid.z,grid.r
    fills = spin_fills(cfg)
    occ = []
    for spin in range(2):
        for l in sorted(set(l for n,l in fills[spin])):
            occ.append((spin,l,[(n,k) for (n,j),k in fills[spin].items() if j==l]))
    start = (sum(cfg.values())-.65)*(-np.expm1(-1.25*z**(1/3)*r))/r
    v = np.stack([start,start]) if guess is None else guess.copy()
    history = []
    closed = fills[0]==fills[1]
    for step in range(1,limit+1):
        weights = np.zeros_like(v)
        levels = {}
        one = 0.
        for spin,l,nk in occ:
            if spin == 1 and closed:
                for n,k in nk:
                    e,u = levels[0,n,l]
                    levels[1,n,l] = e,u
                    weights[1] += k*u**2
                    one += k*e
                continue
            es,us = grid.levels(v[spin],l,max(n-l for n,k in nk))
            for n,k in nk:
                e,u = es[n-l-1],us[:,n-l-1]
                levels[spin,n,l] = e,u
                weights[spin] += k*u**2
                one += k*e
        one -= (weights*v).sum()
        rho = weights/grid.vol
        charge = weights.sum(axis=0)
        vh = grid.multipole(charge)
        ex,vxc = xc(rho,model)
        total = one+.5*(charge@vh)+ex@grid.vol
        deviation = vh+vxc-v
        err = np.max(abs(deviation))
        if err<tolerance:
            return State(total,v,rho,levels,step,err)
        # Pulay extrapolation of both local spin potentials on the same grid.
        history.append((v+mix*deviation,deviation.ravel()))
        history = history[-7:]
        matrix = np.stack([h[1] for h in history])
        gram = matrix@matrix.T
        gram += np.eye(len(history))*max(1e-25,1e-13*np.trace(gram))
        coef = np.linalg.solve(gram,np.ones(len(history)))
        coef /= coef.sum()
        v = np.einsum("i,ijk->jk",coef,[h[0] for h in history])
    raise RuntimeError(f"SCF failed Z={z}, {label(cfg)}, {model}, residual {err}")
