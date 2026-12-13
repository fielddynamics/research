#!/usr/bin/env python3
"""Six complex site amplitudes and twelve compact dynamical U(1) links.

Outputs dimensionless probabilities, not a measurement or fit to a physical scale.
Run beside verify_gauge.py. Numerical trajectories never use the two-state reduction.
"""
import csv
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from verify_gauge import cell

R, v, S, edges, B, D = cell()
R, v, S, B, D = [np.array(q, float) for q in (R, v, S, B, D)]
tail, head = np.array(edges).T
U, V = abs(v)/np.sqrt(2), v/np.sqrt(2)
pi = np.eye(3)-np.ones((3, 3))/3
p8, p6 = U@pi@U.T, V@V.T
adj = np.ones((3, 3))-np.eye(3)
n = np.array([[0,-1,1],[1,0,-1],[-1,1,0]])
# Construct the driver independently from the prescribed face flux, not a site rotation.
a2 = D@np.array([3.,-1,-1,-1]*2)/4
a1 = np.kron([[0,1],[1,0]], n)[head, tail]
psi0 = U@np.exp(2j*np.pi*np.arange(3)/3)/np.sqrt(3)
zero = np.zeros(12)


def hamiltonian(a):
    matrix = 6*np.eye(6, dtype=complex)
    matrix[head, tail] = -np.exp(1j*a)
    matrix[tail, head] = -np.exp(-1j*a)
    return matrix


def current(psi, a):
    return -2*np.imag(psi[head].conj()*np.exp(1j*a)*psi[tail])


def norm2(z):
    return np.sum(abs(z)**2, axis=0)


def controls():
    rng = np.random.default_rng(806)
    close = lambda a, b: np.testing.assert_allclose(a, b, atol=4e-11, rtol=1e-11)
    for _ in range(128):
        a = rng.normal(size=12)
        chi = rng.normal(size=6)
        g = np.diag(np.exp(1j*chi))
        change = B.T@chi
        close(hamiltonian(a+change), g@hamiltonian(a)@g.conj().T)
        close(D.T@change, 0)
        close(hamiltonian(a + 2*np.pi*rng.integers(-3, 4, 12)), hamiltonian(a))
        # Transport states AND the boundary probe under a site rephasing.
        t, theta = rng.uniform(0, 8, size=2)
        pure = expm(-1j*t*hamiltonian(change))@g@psi0
        close(norm2(R@g.conj().T@pure), 0.)
        inside = rng.standard_normal(6)+1j*rng.standard_normal(6)
        inside = p8@inside
        inside /= np.linalg.norm(inside)
        dual = expm(-1j*t*hamiltonian(theta*a2))@inside
        base = expm(-1j*t*hamiltonian(theta*a1))@inside
        close(norm2(p6@base), 0.)
        b = 3*np.sin(theta)**2
        pred = b/(1+b)*np.sin(np.sqrt(1+b)*t)**2
        close(norm2(p6@dual), pred)
        close(norm2(R@dual)/2, pred)
        close(norm2(p8@dual)+norm2(p6@dual), 1.)
        close(norm2(np.ones(3)@V.T@dual), 0.)
        close(norm2(R@g.conj().T@expm(-1j*t*hamiltonian(theta*a2+change))@g@inside)/2, pred)
        close(current(g@inside, a+change), current(inside, a))
        close(B@current(inside, a), 2*np.real(inside.conj()*(-1j*hamiltonian(a)@inside)))
        # A generic single edge is a control for the longitudinal null.
    if norm2(np.ones(3)@V.T@expm(-1j*hamiltonian(np.eye(12)[0]))@psi0) < 1e-5:
        raise AssertionError("single-edge control")
    close(norm2(p6@expm(-1j*np.pi/4*hamiltonian(np.pi/2*a2))@psi0), .75)
    print("PASS  128 random gauge, charge-current and static transfer checks (seed 806)")
    print("PASS  single-edge axial leakage control and exact 75% static maximum")


def simulate(amp, speed=1., load=0., pattern=a2, tol=1e-11, samples=4001):
    # The common on-site 6I only gives a global phase. Removing it improves accuracy.
    # Unit electric stiffness, magnetic stiffness speed^2, site hopping one.
    def rhs(t, y):
        psi, a, e = y[:6], y[6:18].real, y[18:].real
        dotpsi = -1j*(hamiltonian(a)@psi-6*psi)
        dote = load*current(psi, a)-speed**2*D@np.sin(D.T@a)
        return np.concatenate((dotpsi, e, dote))

    horizon = 2*np.pi/(np.sqrt(3)*amp)  # one predicted weak-field exchange period
    times = np.linspace(0, horizon, samples)
    y0 = np.concatenate((psi0, amp*pattern, zero))
    sol = solve_ivp(rhs, (0., horizon), y0, method="DOP853", rtol=tol,
                    atol=tol/30, t_eval=times, max_step=.14)
    if not sol.success:
        raise RuntimeError(sol.message)
    psi, a, e = sol.y[:6], sol.y[6:18].real, sol.y[18:].real
    probability = norm2(p6@psi)
    # Independent comparison with the continuous Coulomb frame. The temporal
    # frame fixes reference probes at t=0 and parallel transports them in time.
    chi = np.linalg.pinv(B@B.T)@(B@a)
    coulomb_prob = norm2(p6@(np.exp(-1j*chi)*psi))
    if load == 0 and np.max(abs(probability-coulomb_prob)) > 1e-8:
        raise AssertionError("free field lost Coulomb gauge")
    gauss = B@e-load*(abs(psi)**2-1/6)
    link_product = psi[head].conj()*np.exp(1j*a)*psi[tail]
    energy = (.5*norm2(e)+speed**2*np.sum(1-np.cos(D.T@a), axis=0)
              -2*load*np.sum(link_product.real, axis=0))
    errors = [np.max(abs(norm2(psi)-1)), np.max(abs(gauss)), np.max(abs(energy-energy[0]))]
    if max(errors) > 3e-7:
        raise AssertionError(("drift", errors))
    if load == 0 and pattern is a2:
        parallel = np.outer(a2, a2@a)/6
        if max(np.max(abs(a-parallel)), np.max(abs(norm2(R@psi)/2-probability)),
               np.max(abs(np.ones(3)@V.T@psi))) > 1e-7:
            raise AssertionError("free Maxwell invariant sector")
    peak = int(np.argmax(probability))
    stats = [amp, speed, load, horizon, times[peak], probability[peak],
             probability[samples//2], *errors, np.max(coulomb_prob)]
    return stats, times, probability


def experiment():
    controls()
    runs = [
        ("dual", .2, 1., 0.), ("dual", .1, 1., 0.), ("dual", .05, 1., 0.),
        ("dual", .025, 1., 0.), ("slow", .1, .85, 0.), ("fast", .1, 1.15, 0.),
        ("central", .1, 1., 0.), ("loaded", .1, 1., .01),
        ("loaded", .1, 1., .1), ("loaded", .1, 1., 1.),
        ("unseeded", .1, 1., 1.)]
    rows, traces = [], {}
    for key, amp, speed, load in runs:
        pattern = {"central": a1, "unseeded": zero}.get(key, a2)
        stats, times, prob = simulate(amp, speed, load, pattern)
        if key in ("central", "unseeded") and stats[5] > 1e-15:
            raise AssertionError("inversion control")
        if key == "dual" and stats[5] < .98:
            raise AssertionError("weak-field prediction failed")
        if amp == .1:
            traces[key + ("_"+str(load) if key == "loaded" else "")] = prob
            grid = times
        rows.append([key]+stats)
        print(f"{key:10s} amplitude={amp:.3f} speed={speed:.2f} load={load:.2f}"
              f"  peak={stats[5]:.9f}  max drift={max(stats[7:10]):.2e}")
    # Refine the integrator tolerances and compare on the same grid.
    for load, label in [(0., "dual"), (1., "loaded_1.0")]:
        _, _, fine = simulate(.1, load=load, tol=5e-13)
        print(f"{label} tolerance refinement max difference = {np.max(abs(fine-traces[label])):.3e}")
        if np.max(abs(fine-traces[label])) > 2e-7:
            raise AssertionError("tolerance refinement")
    print("PASS  probe and fully loaded trajectories reproduced at tighter tolerance")
    with open("transfer.csv", "w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["pattern", "window_amplitude", "speed", "load", "t_end",
                         "sampled_t_peak", "sampled_peak_P6", "P6_halfway",
                         "norm_drift", "gauss_drift", "energy_drift", "coulomb_frame_peak"])
        writer.writerows(rows)
    np.savetxt("traces.csv", np.column_stack([grid, *traces.values()])[::8],
               fmt="%.11g", delimiter=",", comments="", header="time,"+",".join(traces))


if __name__ == "__main__":
    experiment()
