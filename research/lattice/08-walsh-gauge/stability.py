#!/usr/bin/env python3
"""Opposite circular populations, exact invariant sector and its stability."""
import csv
import sympy as sp
import numpy as np
from scipy.integrate import solve_ivp
from dynamics import U, V, a2, hamiltonian, current, D, B, norm2


def symbolic():
    # Pair state psi_h=(c U z_h + h b V z_h)/sqrt(2) for h=+1,-1.
    # Check the actual link currents for arbitrary complex c and b.
    ca, cb, ba, bb, t, s = sp.symbols("ca cb ba bb cos sin", real=True)
    c, b = ca+sp.I*cb, ba+sp.I*bb
    w = (-1+sp.I*sp.sqrt(3))/2
    from verify_gauge import cell, peierls
    _, pos, _, edges, incidence, _ = cell()
    u, v = abs(pos)/sp.sqrt(2), pos/sp.sqrt(2)
    a = sp.Matrix(a2.astype(int))
    H = peierls(a, edges, t, s)
    J = sp.zeros(12, 1)
    density = sp.zeros(6, 1)
    for hand in (1,-1):
        z = sp.Matrix([1, w, w.conjugate()])/sp.sqrt(3)
        if hand == -1:
            z = z.conjugate()
        columns = (u*z).row_join(hand*v*z)
        block = sp.Matrix([[7+t, -sp.sqrt(3)*s], [-sp.sqrt(3)*s, 5+t]])
        if (H*columns-columns*block).applyfunc(sp.expand) != sp.zeros(6,2):
            raise AssertionError("invariant wave sector")
        psi = columns*sp.Matrix([c, b])/sp.sqrt(2)
        for k, (i, j) in enumerate(edges):
            J[k] += 2*sp.im(sp.expand(psi[j].conjugate()*H[j,i]*psi[i]))
        density += psi.multiply_elementwise(psi.conjugate())
    norm = ca**2+cb**2+ba**2+bb**2
    target = a*(s*norm + 2*sp.sqrt(3)*t*(ca*ba+cb*bb))/6
    if (J-target).applyfunc(sp.expand) != sp.zeros(12,1):
        raise AssertionError("link backreaction")
    if (density-sp.ones(6,1)*norm/6).applyfunc(sp.expand) != sp.zeros(6,1):
        raise AssertionError("charge density")
    if incidence*a != sp.zeros(6,1):
        raise AssertionError("transverse current")
    speed, g, r = sp.symbols("v gamma r", real=True)
    # Coordinates Re(b), Im(b), theta, theta_dot in the rotating frame.
    jac = sp.Matrix([[0,-2,0,0],[2,0,sp.sqrt(3),0],[0,0,0,1],
                     [g*sp.sqrt(3)/3,0,g/6-4*speed**2,0]])
    poly = (r**2+4)*(r**2+4*speed**2-g/6)+2*g
    if sp.expand(jac.charpoly().as_expr(r)-poly) != 0:
        raise AssertionError("linearized characteristic polynomial")
    print("PASS  exact two-species wave closure, uniform combined density, all twelve currents")
    print("PASS  tangent polynomial (r^2+4)(r^2+4v^2-gamma/6)+2gamma")


def grade_response():
    """Independent linearization in density-matrix coordinates around P8/2."""
    from verify_gauge import cell, skew
    R, pos, signs, edges, incidence, faces = cell()
    v, u = pos/sp.sqrt(2), abs(pos)/sp.sqrt(2)
    P = sp.eye(3)-sp.ones(3)/3
    N = sp.Matrix([[0,-1,1],[1,0,-1],[-1,1,0]])
    rho = u*P*u.T/2
    L = 8*sp.eye(6)-R.T*R
    G = sp.Matrix([[j*k,k*i,i*j] for i,j,k in signs.tolist()])
    odd = signs.row_join(sp.Matrix([i*j*k for i,j,k in signs.tolist()]))
    p, x, y = [sp.Matrix(sp.symbols(n+'1:4',real=True)) for n in ('p','x','y')]
    def link(r):
        return faces*G*r/4
    def M(r):
        return v*sp.diag(*r)*N*u.T
    def A(r):
        return M(r)-M(r).T
    def C(r):
        return M(r)+M(r).T
    def require(value):
        if any(sp.expand(e) != 0 for e in value):
            raise AssertionError(value)
    require(skew(link(p),edges)-A(p))
    require(incidence*link(p))
    perturb = C(x)+sp.I*A(y)
    require(perturb.diagonal())
    deriv = -sp.I*(L*perturb-perturb*L) - A(p)*rho+rho*A(p)
    require(deriv-C(-2*y-p/2)-sp.I*A(2*x))
    q = sp.Matrix(sp.symbols('q1:5',real=True))
    spectator = faces*odd*q
    a = link(p)+spectator
    even = skew(spectator,edges)
    require(even*rho-rho*even)
    dj = sp.Matrix([-2*(sp.im(perturb[i,j])+a[k]*rho[i,j]) for k,(i,j) in enumerate(edges)])
    require(dj-2*link(y)-a/6)
    require(faces*faces.T*link(p)-4*link(p))
    print("PASS  all three grade-two density channels, exact linearization and current")
    print("PASS  all four grade-one/three potentials commute with the initial density")


def growth(speed, load):
    a = 4*speed**2-load/6
    return np.max(np.roots([1.,0.,4+a,0.,4*a+2*load]).real)


def run(seed, speed, load, end=45., tol=3e-11):
    # Full six sites for each of two species. Initial link displacement only.
    # Remove 8I from both wave equations, leaving the unperturbed pair fixed.
    z = np.exp(2j*np.pi*np.arange(3)/3)/np.sqrt(3)
    even = U@z
    start = np.concatenate((even/np.sqrt(2), even.conj()/np.sqrt(2), seed*a2, np.zeros(12)))
    def rhs(t, y):
        p, m, a, e = y[:6], y[6:12], y[12:24].real, y[24:].real
        dh = -1j*(hamiltonian(a)-8*np.eye(6))
        force = load*(current(p,a)+current(m,a))-speed**2*D@np.sin(D.T@a)
        return np.concatenate((dh@p, dh@m, e, force))
    ts = np.linspace(0, end, 4501)
    sol = solve_ivp(rhs, (0, end), start, t_eval=ts, method="DOP853", max_step=.08,
                    rtol=tol, atol=tol*1e-4)
    if not sol.success:
        raise RuntimeError(sol.message)
    p, m, a, e = sol.y[:6], sol.y[6:12], sol.y[12:24].real, sol.y[24:].real
    visible = norm2(V.T@p)+norm2(V.T@m)
    theta = (a2@a)/6
    density = abs(p)**2+abs(m)**2
    gauss = B@e-load*(density-1/6)
    # Check invariance and conservation without constraining the integration.
    from dynamics import head, tail
    bonds = (p[head].conj()*p[tail]+m[head].conj()*m[tail])*np.exp(1j*a)
    energy = .5*norm2(e)+speed**2*np.sum(1-np.cos(D.T@a),axis=0)-2*load*bonds.real.sum(axis=0)
    drift = max(np.max(abs(a-np.outer(a2,theta))), np.max(abs(density-1/6)),
                np.max(abs(gauss)), np.max(abs(energy-energy[0])))
    if drift > 1e-7:
        raise AssertionError(("invariance", drift))
    hits = np.flatnonzero(visible >= .1)
    return [seed,speed,load,growth(speed,load),visible.max(),ts[visible.argmax()],
            ts[hits[0]] if len(hits) else "",drift], ts, visible


if __name__ == "__main__":
    symbolic()
    grade_response()
    runs, traces = [], {}
    for key, seed, speed in [("exact_zero",0.,1.),("weak",1e-5,1.),("middle",1e-4,1.),
                             ("strong",1e-3,1.),("detuned",1e-3,1.4)]:
        row, ts, visible = run(seed, speed, 1.)
        runs.append(row)
        traces[key] = visible
        print(key, row)
    if runs[0][4]>1e-12 or runs[1][4]<.1 or runs[-1][4]>.01:
        raise AssertionError("instability controls")
    _, _, fine = run(1e-4, 1., 1., tol=1e-12)
    delta = np.max(abs(fine-traces["middle"]))
    print(f"Tolerance refinement, seed 1e-4, max probability change {delta:.3e}")
    if delta>1e-6:
        raise AssertionError("convergence")
    with open("stability.csv","w",newline="") as out:
        writer=csv.writer(out, lineterminator="\n")
        writer.writerow(["seed","speed","load","linear_growth","sampled_peak_P6",
                         "time_peak","first_10pct","drift"])
        writer.writerows(runs)
    np.savetxt("stability_traces.csv",np.column_stack([ts,*traces.values()])[::5],
               fmt="%.12g",delimiter=",",comments="",header="time,"+",".join(traces))
