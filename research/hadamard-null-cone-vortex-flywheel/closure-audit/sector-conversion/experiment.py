"""Closed two-cell trial with an autonomous overlap coordinate. No energy sink."""
import numpy as np
from scipy.integrate import solve_ivp
from model import B, H, W, WC, ports, wave, axis, standing, power, hidden, parts, gradient, O

def contact(ring, kind, scale=1., block_origin=False):
    if kind in ("origin", "scalar_O", "polar_O"):
        # Diagnostic, new intercell bond. No face-to-face path in this trial.
        ids = {"origin": O, "scalar_O": O[:1], "polar_O": O[1:]}[kind]
        c = np.zeros_like(H, dtype=float)
        c[ids,ids] = -scale
    else:
        w = {"full": W, "filtered": WC, "none": W*0}[kind]
        legs = (ring,) if isinstance(ring, int) else ring
        c = -scale*sum(ports[i+4]@w@ports[i].T for i in legs)
    h = np.block([[H, c], [c.T, H]])
    if block_origin:
        off = O + [36+i for i in O]
        h[off,:] = 0
        h[:,off] = 0
    return h

def hamiltonian(y, h, mode):
    # First 36 coordinates: host. Next 36: guest. Last two: real q and momentum.
    z = y[:72]
    q,p = y[72:].real
    load = np.exp(-.5*q*q)
    hz = h@z
    e = .5*p*p+np.vdot(z,hz).real
    reaction = 0.
    if mode != "linear":
        for offset in (0,36):
            sl = slice(offset, offset+36)
            delta, grad = gradient(z[sl], parts, mode)
            hz[sl] += load*grad
            e += load*delta
            reaction += q*load*delta
    return e, np.r_[-1j*hz,p,reaction]

def run(ring=1, kind="filtered", mode="excess", host=wave, guest=wave, speed=1.,
        q0=-6., stop=22., tol=1.e-10, step=.05, scale=1., block_origin=False):
    h = contact(ring, kind, scale, block_origin)
    y0 = np.r_[B[0]@host, B[0]@guest, q0, speed]
    times = np.linspace(0,stop,round(stop/step)+1)
    sol = solve_ivp(lambda _,y: hamiltonian(y,h,mode)[1], (0,stop), y0, method="DOP853",
                    rtol=tol, atol=tol*.01, t_eval=times)
    assert sol.success
    e = np.array([hamiltonian(y,h,mode)[0] for y in sol.y.T])
    norm = (abs(sol.y[:72])**2).sum(axis=0)
    assert np.max(abs(sol.y[72:].imag))==0
    host = sol.y[:36].T
    dark = np.array([hidden(z) for z in host])
    return dict(t=times, q=sol.y[72].real, p=sol.y[73].real, dark=dark, total=dark.sum(axis=(1,2)),
                host=(abs(host)**2).sum(axis=1), origin=(abs(host[:,O])**2).sum(axis=1),
                err_E=np.max(abs(e-e[0])), err_N=np.max(abs(norm-norm[0])), state=sol.y.T)
