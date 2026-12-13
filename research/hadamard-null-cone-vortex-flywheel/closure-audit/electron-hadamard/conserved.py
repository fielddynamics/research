"""Exploratory U(1)-invariant feedback. The interaction is a new hypothesis.

No empirical energies or masses enter the model. Run hierarchy.py first
to reproduce the separate combinatorial enumeration.
"""
import math
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp

import reciprocal as r
from hierarchy import kernel, save, history_rows

TARGET = 1/16
UNIT_GAIN = Q(1,27)


def energy(x,k,g):
    return np.vdot(x,r.H@x).real+2*g*np.vdot(x,k@(abs(x)**2*x)).real


def flow(x,k,g):
    z = k.T@x
    return -1j*(r.H@x+g*(k@(abs(x)**2*x)+z.conj()*x*x+2*z*abs(x)**2))


def linearization(x,k,g):
    """Analytic directional derivatives in all 72 real directions."""
    d = np.hstack([np.eye(36),1j*np.eye(36)])
    y = x[:,None]
    z,dz = k.T@y,k.T@d
    density = abs(y)**2
    dn = y.conj()*d+y*d.conj()
    j = -1j*(r.H@d+g*(k@(density*d+y*dn)+dz.conj()*y*y+
                      2*z.conj()*y*d+2*dz*density+2*z*dn))
    return np.vstack([j.real,j.imag])


def coefficients(imbalance,phase):
    if not -1<=imbalance<=1:
        raise ValueError('Require -1 <= imbalance <= 1')
    return np.sqrt((1+imbalance)/2), np.sqrt((1-imbalance)/2)*np.exp(1j*phase)


def cubic(a,b):
    return (a*a*b.conjugate()+b*b*a.conjugate())/(8*np.sqrt(24))


def population(g,imbalance=0.,phase=0.):
    c = cubic(*coefficients(imbalance,phase))
    return brentq(lambda p:p-(g*abs(c))**2*(1-p)**3,0.,1.,xtol=1e-25)


def state(g,imbalance=0.,phase=0.):
    a,b = coefficients(imbalance,phase)
    p = population(g,imbalance,phase)
    return np.sqrt(1-p)*(a*r.WAVE+b*r.WAVE.conj())+g*(1-p)**1.5*cubic(a,b)*r.E0


def required_gain(imbalance=0.,phase=0.,target=TARGET):
    c = abs(cubic(*coefficients(imbalance,phase)))
    if not 0 < target < 1 or c<1e-15:
        raise ValueError('Need a nonzero source and a target strictly between zero and one')
    return np.sqrt(target)/(c*(1-target)**1.5)


def growth(x,k,g):
    j = linearization(x,k,g)
    return np.linalg.eigvals(j).real.max()


def scan_rows():
    # All distinct gains on closed supports plus unfiltered and four-pass controls.
    values = {Q(row['gain']) for row in history_rows()} | {Q(1), Q(1,81)}
    operators = [(str(t),kernel(t)) for t in sorted(values,reverse=True)]
    for g in np.linspace(1.,2.,11):
        for c in np.linspace(0.,1.,11):
            for phase in np.linspace(0.,np.pi/3,13):
                x = state(g,c,phase)
                for label,k in operators:
                    yield dict(coupling=g, imbalance=round(c,3), phase_over_pi=phase/np.pi,
                               contrast=label, origin_sq=abs(x[32])**2,
                               max_real=round(growth(x,k,g),10),
                               residual=np.linalg.norm(flow(x,k,g)))


def dynamic(imbalance,phase,g=2.,gain=UNIT_GAIN,end=24,delta=0.):
    """Start with zero origin amplitude. The exact equilibrium is not supplied."""
    a,b = coefficients(imbalance,phase)
    x = a*r.WAVE+b*r.WAVE.conj()
    if delta:
        rng = np.random.default_rng(33)
        x += delta*(rng.normal(size=36)+1j*rng.normal(size=36))/np.sqrt(72)
        x /= np.linalg.norm(x)
    k = kernel(gain)
    y = solve_ivp(lambda t,u:flow(u,k,g), (0.,end), x, method='DOP853',
                  t_eval=np.linspace(0,end,481), rtol=2e-12, atol=2e-14)
    if not y.success:
        raise RuntimeError(y.message)
    return y.t,y.y.T


def dynamic_rows():
    for c in (0.,.5,1.):
        ts,states = dynamic(c,0.)
        for t,x in zip(ts,states):
            yield dict(imbalance=c,time=t,origin_sq=abs(x[32])**2,
                       total_origin_sq=np.linalg.norm(x[r.O])**2,
                       norm_sq=np.vdot(x,x).real,energy=energy(x,kernel(UNIT_GAIN),2.))


def inverse_rows():
    for c,phase in [(0.,0.),(.5,0.),(.5,math.pi/3)]:
        g = required_gain(c,phase)
        x = state(g,c,phase)
        for n in range(7):
            k = kernel(Q(1,3**n))
            yield dict(imbalance=c, phase_over_pi=phase/math.pi, passes=n,
                       required_coupling=g,origin_sq=abs(x[32])**2,
                       max_real=round(growth(x,k,g),10))


if __name__=='__main__':
    rows = list(scan_rows())
    save('conserved_grid.csv',rows)
    save('conserved_time.csv',dynamic_rows())
    save('conserved_inverse.csv',inverse_rows())
    summaries = []
    for label in dict.fromkeys(t['contrast'] for t in rows):
        for g in sorted(set(t['coupling'] for t in rows)):
            subset = [t for t in rows if t['coupling']==g and t['contrast']==label]
            summaries.append(dict(contrast=label,coupling=g,total=len(subset),
                growing=sum(t['max_real']>1e-7 for t in subset),
                worst=max(t['max_real'] for t in subset)))
    save('conserved_summary.csv',summaries)
    print('Cases', len(rows), 'worst equilibrium residual',max(t['residual'] for t in rows))
    for label in dict.fromkeys(t['contrast'] for t in summaries):
        sub = [t for t in summaries if t['contrast']==label]
        print(label,sum(t['growing'] for t in sub),max(t['worst'] for t in sub))
