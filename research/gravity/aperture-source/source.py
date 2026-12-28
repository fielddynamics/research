"""Study 22. Independent tests of aperture orientation, current and excitation.

The 60-state model, the two-cell current experiment and the static flux
experiment have separate state spaces. None feeds data into another.
"""
import csv
from pathlib import Path
import sys

import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp
import sympy as s

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'tetrad-comparisons'))
import comparisons as m

WORDS, V, CHI = m.WORDS, m.V, m.CHI
JA = s.Matrix(m.previous.st19.A)
JB = m.LAT
ROOT = s.exp(2*s.pi*s.I/3).expand(complex=True)
TILES = m.PAIRS
C = m.C
D = range(4)
SIGNED = m.WITNESS
SWAP_SIDES = m.swap(0, 2)
W = s.Matrix([[6, 1, 1, 1], [1, 0, 2, 2],
              [1, 2, 0, 2], [1, 2, 2, 0]])/9


def axis(i, j):
    """Common coordinate of two tips, in x,y,z order."""
    return (i ^ j)-1


def triple(x=(1, 0, -1)):
    return s.Matrix([x[axis(i, j)] for i, j in TILES])


def projection(b):
    return (CHI.T*b[:24, :])[0]/24


def pair_response(b, contrast):
    """Local radius and its quadratic form applied to the two face traces.

    contrast=0 sees only the common trace. At 1 the radius is the RMS.
    """
    if not 0 <= contrast <= 1:
        raise ValueError("Use a contrast weight between zero and one")
    z = b.reshape(12, 2)
    common = (z[:, 0]+z[:, 1])/2
    diff = (z[:, 0]-z[:, 1])/2
    radius = np.sqrt(abs(common)**2+contrast*abs(diff)**2)
    response = np.column_stack([common+contrast*diff, common-contrast*diff])
    return radius, response.ravel()


def site_gradient(psi, law, strength=1., contrast=1.):
    """Wirtinger derivative of the additional real boundary potential."""
    b = psi[:24]
    out = np.zeros_like(psi)
    if law == 'linear':
        return out
    if law == 'quartic':
        out[:24] = strength*abs(b)**2*b
        return out
    if law == 'global':
        r = np.linalg.norm(b)/np.sqrt(24)
    elif law == 'pair':
        radius, b = pair_response(b, contrast)
        r = np.repeat(radius, 2)
    else:
        raise ValueError(law)
    if np.max(r) >= 1:
        raise ValueError("Outside the vacancy domain")
    out[:24] = strength*b*r/(1-r)
    return out


def potential(psi, law, strength=1., contrast=1.):
    b = psi[:24]
    if law == 'linear':
        return 0.
    if law == 'quartic':
        return strength*np.sum(abs(b)**4)/2
    width = {'pair': 2, 'global': 24}[law]
    r = (pair_response(b, contrast)[0] if law == 'pair'
         else np.array([np.linalg.norm(b)/np.sqrt(width)]))
    if max(r) >= 1:
        raise ValueError("Outside the vacancy domain")
    return strength*width*np.sum(-2*r-2*np.log1p(-r)-r*r)


def initial(q, sigma=0):
    return s.zeros(24, 1).col_join((JB+sigma*JA)*q)


def evolve(times, law='pair', x=(1, 0, -1), sigma=0, g=1, u=1, strength=1.,
           link=m.LOCAL, initial_state=None, contrast=1.):
    """Full nonlinear 60-coordinate trajectory. No projection in the ODE."""
    h = np.asarray(m.joint(u, g, link), dtype=float)
    start = initial(triple(x), sigma) if initial_state is None else initial_state
    y = np.asarray(start, dtype=complex).ravel()

    def rhs(t, z):
        return -1j*(h@z+site_gradient(z, law, strength, contrast))

    sol = solve_ivp(rhs, (0, max(times)), y, t_eval=times, method='DOP853',
                    rtol=2e-13, atol=2e-15, max_step=min(max(times)/20, 0.005))
    if not sol.success:
        raise ArithmeticError(sol.message)
    return sol.y.T


def amplitude(states):
    return states[:, :24]@np.asarray(CHI, float).ravel()/24


def rate4(x, u=1, g=1, contrast=1):
    """Right-hand coefficient of t^4 for a real, zero-sum axial triple."""
    if sum(x):
        raise ValueError('This reduced formula requires a centred triple')
    cyclic = sum(abs(x[a])*(x[(a+1) % 3]-x[(a-1) % 3]) for a in range(3))
    return s.I*contrast*u*g*abs(g)*cyclic/48


def rate5(x, u=1, g=1):
    a, b, c = x
    return -s.I*u*g**3*(a-b)*(b-c)*(c-a)/60


def coefficients(q, sigma=0, u=1, g=1, link=m.LOCAL):
    """First two Taylor coefficients. Nonlinear corrections start later."""
    h = m.joint(u, g, link)
    psi = initial(q, sigma)
    return (-s.I*h*psi)[:24, :], (-h*h*psi/2)[:24, :]


def quartic_series(psi, h, order=6):
    """Direct complex cubic convolution in the full equations."""
    terms = [psi]
    for n in range(order):
        f = s.zeros(60, 1)
        for i in range(n+1):
            for j in range(n-i+1):
                f += terms[i].multiply_elementwise(terms[j].conjugate()
                                                 ).multiply_elementwise(terms[n-i-j])
        f[24:, :] = s.zeros(36, 1)
        terms.append(-s.I*(h*terms[n]+f)/(n+1))
    return [projection(z) for z in terms]


def face(side, ell):
    """Original face opposite ell. Column 0 is medial, then the three laterals.

    The grouping is by omitted face label, not by apex as in the Flower port.
    """
    lateral = JA if side == 'A' else JB
    base = m.previous.st19.cell.base[(4 if side == 'A' else 0)+ell]
    return s.eye(36)[:, base].row_join(lateral[:, [TILES.index((i, ell))
                                                 for i in D if i != ell]])


def pair_hamiltonian():
    """One constant state per sublattice, four identical-orientation bonds.

    Left TetB faces meet the corresponding right TetA faces. Use Proof 41's
    planar area matrix, with unit hopping and no uncovered-tip term.
    """
    z = -sum((face('B', ell)*W*face('A', ell).T for ell in D), s.zeros(36))
    return m.H.row_join(z).col_join(z.T.row_join(m.H))


def carrier_basis(q):
    return s.diag((JA*q).row_join(JB*q), (JA*q).row_join(JB*q))


def helicity():
    return triple([1, ROOT, ROOT.conjugate()])


def port_current(x, y):
    """B-to-A bond currents. Face ell, B corner i, A corner k."""
    return s.Matrix([s.Rational(4, 9)*s.im(s.conjugate(x[TILES.index((i, ell))])
                                           * y[TILES.index((k, ell))]).expand()
                     for i, j, k, ell in WORDS])


def cross_operator():
    """Coefficient of the signed current bilinear, used only as a diagnostic."""
    return m.pooled(0, 3)*s.diag(*CHI)*m.pooled(2, 3).T


# Independent continuum probe. Work in units GM = 1, with the gradient
# convention of Proof 48. Each admissible sphere must avoid the probes.
SHIFT = s.Matrix([s.Rational(1, 2), s.Rational(1, 4), 0])


def flux(displacement):
    values = []
    for w in WORDS:
        y = m.point(w)-displacement
        values.append(-V[:, w[3]].dot(y)/(s.sqrt(3)*y.dot(y)**s.Rational(3, 2)))
    return s.Matrix(values)


def sector_average(displacement, fraction=1, digits=45):
    """Solid angles of two triangles give the mean spherical normal flux.

    The patch is the face-order sector contracted about its aperture vertex.
    The limit at fraction 0 is computed independently in flux().
    """
    with mp.workdps(digits):
        def vec(v):
            return mp.matrix([mp.mpf(str(z)) for z in v])

        def dot(a, b):
            return mp.fdot(list(a), list(b))

        def triangle(a, b, c):
            x, y, z = mp.norm(a), mp.norm(b), mp.norm(c)
            det = abs(mp.det(mp.matrix([list(a), list(b), list(c)])))
            den = x*y*z+z*dot(a, b)+x*dot(b, c)+y*dot(c, a)
            return 2*mp.atan2(det, den)

        r = vec(displacement)
        tips = [vec(V[:, i]) for i in D]
        t = mp.mpf(str(fraction))
        if not 0 < t <= 1:
            raise ValueError('Use a linear fraction in (0,1]')
        total = mp.mpf(0)
        for sign, (i, j, k, ell) in zip(CHI, WORDS):
            a, b, c = tips[i], tips[j], tips[k]
            x = (2*a+b)/3
            z = (a+b+c)/3
            u = (4*a+b+c)/6
            v = (a+b)/2
            p, q, f = (x+t*(y-x)-r for y in (u, z, v))
            total += int(sign)*(triangle(x-r, p, q)+triangle(x-r, q, f))
        return total/(24*t*t*2*mp.sqrt(3)/9)


def report():
    times = np.array([.01, .02, .04, .08, .16, .24, .32])
    with (HERE/'response.csv').open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['time', 'chamber_sign', 'law', 'alpha_real', 'alpha_imag',
                    'occupied_fraction'])
        for sigma in [-1, 0, 1]:
            for law in ['linear', 'global', 'pair', 'quartic']:
                states = evolve(times, law, sigma=sigma)
                for t, psi, a in zip(times, states, amplitude(states)):
                    w.writerow([t, sigma, law, a.real, a.imag,
                                24*abs(a)**2/np.vdot(psi, psi).real])
    print('Mode normalization', SIGNED.dot(SIGNED))
    print('Reversed label convention', SWAP_SIDES*CHI == -CHI)
    x = [1, 0, -1]
    for sigma in [-1, 0, 1]:
        states = evolve([.01, .02, .1], sigma=sigma)
        print('Contact response, sigma', sigma, 'Im alpha / t^4',
              amplitude(states).imag / np.array([.01, .02, .1])**4)
    print('Contact asymptote', rate4(x))
    for eta in [0, .25, .5, 1]:
        t = np.array([.01, .02])
        scaled = amplitude(evolve(t, contrast=eta)).imag/t**4
        print('Contrast', eta, 'extrapolated Im alpha / t^4', 2*scaled[0]-scaled[1])
    print('Quartic Taylor coefficients', quartic_series(initial(triple()), m.joint()))
    q = helicity()
    print('Signed current, same phase order', projection(port_current(q, q)))
    print('Signed current, opposite phase order', projection(port_current(q, q.conjugate())))
    print('Current operator rank', m.rank(cross_operator()))
    print('Spherical displacement', list(SHIFT))
    print('Vertex flux coefficient', projection(flux(SHIFT)).evalf(16))
    with (HERE/'sampling.csv').open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['linear_fraction', 'area_fraction', 'signed_mean_flux_per_GM'])
        for n in range(21):
            t = mp.mpf(n)/20
            val = (mp.mpf(str(projection(flux(SHIFT)).evalf(25))) if not n
                   else sector_average(SHIFT, t))
            w.writerow([mp.nstr(t, 8), mp.nstr(t*t, 8), mp.nstr(val, 15)])
            if n % 5 == 0:
                print('Linear fraction', t, 'mean coefficient', mp.nstr(val, 15))


if __name__ == '__main__':
    report()
