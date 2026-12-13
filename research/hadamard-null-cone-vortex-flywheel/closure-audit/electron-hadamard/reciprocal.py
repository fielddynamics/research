"""Candidate reciprocal contact on Stage IX. No mass data enter this experiment.

The nonlinear term and repeated averaging are new hypotheses. Run with
OPENBLAS_NUM_THREADS=1 python3 -B reciprocal.py to build the data files.
"""
import numpy as np
from scipy.integrate import solve_ivp

import hadamard_closure as hc

H, C, O = hc.H, hc.C, hc.O
D = np.eye(36)[:, C]
# Row i in a chamber contains the three lateral tiles (i,j), j != i.
R = np.zeros((8,36))
for side in (0,1):
    for i in range(4):
        for j in range(4):
            if i != j:
                R[side*4+i, side*16+4*j+i] = 1
MEAN = np.ones((4,4))/4
WA = hc.vortex(1,0)
WB = np.roll(WA,16)
WAVE = (WA+WB)/np.sqrt(2)
ODD = D@np.repeat([1.,-1.],4)/np.sqrt(8)
E0 = np.eye(36)[O[0]]


def sweep():
    """Average of four pole choices, each averaging an order-three orbit."""
    result = np.zeros((4,4))
    for pole in range(4):
        idx = [j for j in range(4) if j != pole]
        perm = np.arange(4)
        perm[idx] = np.roll(idx,1)
        turn = np.eye(4)[perm]
        result += (np.eye(4)+turn+turn@turn)/12
    return result


def routes():
    face = np.zeros_like(R)
    edges = np.zeros_like(R)
    for i, center in enumerate(C):
        sites = hc.L[hc.L//16 == center//16]
        face[i,sites] = -H[center,sites]
        edges[i,hc.L] = -H[center,hc.L]/2
    return {'ring':R, 'face':face, 'all_bonds':edges}


def vertex(n, route=R):
    """36x36 map from local densities to central drives, one per chamber."""
    if n < 0:
        raise ValueError('Nonnegative pass count required')
    return D@np.kron(np.eye(2), np.linalg.matrix_power(sweep(), n))@route


def stationary(lam=2., phase=0.):
    return np.exp(1j*phase)*WAVE+(lam/8)*E0


def energy(x, lam, k):
    return np.vdot(x,H@x).real+2*lam*x.real@(k@(abs(x)**2))


def flow(x, lam, k):
    # Wirtinger derivative of the real energy. The last term is backreaction.
    return -1j*(H@x+lam*(k@(abs(x)**2)+2*x*(k.T@x.real)))


def referenced_energy(x, lam, k):
    # Alternative model. Replace the fixed phase reference by the scalar origin.
    return np.vdot(x,H@x).real+2*lam*np.real(x[32]*np.vdot(x,k@(abs(x)**2)))


def referenced_flow(x, lam, k):
    o = x[32]
    f = k@(abs(x)**2)
    derivative = o*f+E0*np.vdot(f,x)+2*x*(k.T@np.real(o*x.conj()))
    return -1j*(H@x+lam*derivative)


def linearization(x, lam, k):
    """Jacobian in stacked real and imaginary coordinates."""
    h = H+2*lam*np.diag(k.T@x.real)
    r = 2*lam*k*x.real[None,:]
    s = 2*lam*k*x.imag[None,:]
    return np.block([[s.T, h],[-h-r-r.T, -s]])


def frame(k):
    """Twice a normalized 36x9 Walsh sector. Integer for exact checks."""
    a = np.zeros((36,9),int)
    for side in (0,1):
        for i in range(4):
            for d in range(4):
                a[16*side+4*(i^d)+i,4*side+d] = hc.T[i,k]
    a[32+k,8] = 2
    return a


def real_frame(k):
    return np.kron(np.eye(2), frame(k)/2)


def spectrum(lam, n, phase=0.):
    j = linearization(stationary(lam,phase),lam,vertex(n))
    return np.linalg.eigvals(j)


def reduced(a, lam):
    """Balanced rings and the odd central scalar, in the prepared subspace."""
    left, right, b = a
    z = abs(left)**2-abs(right)**2
    v = lam*b.real/np.sqrt(2)
    return -1j*np.array([(1+v)*left-right, (1-v)*right-left,
                         3*b+lam*z/np.sqrt(8)])


def embed(a, lam):
    return a[0]*WA+a[1]*WB+a[2]*ODD+lam*E0/8


def pooled_drive(x):
    return (R@(abs(x)**2)).reshape(2,4).sum(axis=0)


def unpack(y):
    return y[:36]+1j*y[36:]


def largest_seed(lam=2.):
    """A single perturbation selected in the unsmoothed system for all runs."""
    j = linearization(stationary(lam),lam,vertex(0))
    sector = real_frame(2)
    w,v = np.linalg.eig(sector.T@j@sector)
    col = sector@v[:,w.real.argmax()]
    seed = (col*np.exp(-1j*np.angle(col[abs(col).argmax()]))).real
    return unpack(seed)/np.linalg.norm(seed)


def trajectory(n, seed, lam=2., amplitude=1e-6, end=36., count=145):
    k = vertex(n)
    base = stationary(lam)
    x0 = base + amplitude*seed
    out = solve_ivp(lambda t,x: flow(x, lam, k), (0.,end), x0,
                    t_eval=np.linspace(0,end,count), method='DOP853',
                    atol=2e-13, rtol=2e-12)
    if not out.success:
        raise RuntimeError(out.message)
    return out.t, out.y.T


def stress_rows():
    for lam in (1.,1.5,2.):
        for n in range(5):
            maxima = [np.linalg.eigvals(linearization(stationary(lam,phi),lam,
                       vertex(n))).real.max() for phi in np.linspace(0,2*np.pi,72,endpoint=False)]
            yield dict(coupling=lam, passes=n, contrast=3.**(-n),
                       origin_sq=lam**2/64, beta_pooled=lam**2/16,
                       min_growth=round(min(maxima),10), max_growth=round(max(maxima),10),
                       zero_phase_growth=round(maxima[0],10))


def routing_rows():
    for name, route in routes().items():
        for lam in (1.,2.):
            for n in range(5):
                k = vertex(n,route)
                rates = [np.linalg.eigvals(linearization(stationary(lam,phi),lam,k)).real.max()
                         for phi in np.linspace(0,2*np.pi,72,endpoint=False)]
                yield dict(route=name, coupling=lam, passes=n,
                           min_growth=round(min(rates),10), max_growth=round(max(rates),10),
                           zero_phase_growth=round(rates[0],10))


def trial_rows():
    seed = largest_seed()
    base = stationary()
    for n in (0,1,2,3):
        k = vertex(n)
        time, y = trajectory(n,seed)
        for t, x in zip(time,y):
            yield dict(passes=n, time=t, distance=np.linalg.norm(x-base),
                       energy_change=energy(x,2,k)-energy(y[0],2,k),
                       norm_sq=np.vdot(x,x).real, origin_sq=np.linalg.norm(x[O])**2)


if __name__ == '__main__':
    hc.save('feedback_stress.csv', stress_rows())
    hc.save('feedback_time.csv', trial_rows())
    hc.save('feedback_routes.csv', routing_rows())
