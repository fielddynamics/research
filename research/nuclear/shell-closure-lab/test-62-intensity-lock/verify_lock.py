"""Test a reference-free two-contrast mismatch and the coherent pilot control."""
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"test-61-phase-drift"))
from verify_drift import sv, K, LEFT, orbit, save
from verify_boundary import Y, X, state, real, states, SWAP
sys.path.insert(0, str(Path(sv.__file__).parent/"research-loop/experiments"))
from internal_beat import exact_grades, address_map, singlet_pilot

U, V = [exact_grades()[2]@address_map(s) for s in (0, 1)]
pilot = U@singlet_pilot()[0]
COHERENT = 2*(U-V).T@np.diag(pilot**2)@(U-V)


def intensity(p):
    a, b = U@p, V@p
    d = abs(a)**2-abs(b)**2
    return d@d, 2*(U.T@(d*a)-V.T@(d*b))


def jacobian(p, rho, scale):
    a, b = U@p, V@p
    assert np.linalg.norm(abs(a)-abs(b)) < 1e-13
    h = sv.H0-np.eye(33)+rho*K
    v = real(sv.V@p)
    j = np.kron(np.array([[0., 1.], [-1., 0.]]), np.eye(33))
    d = np.column_stack([real(c*r-e*s) for c, e, r, s in zip(a, b, U, V)])
    return j@(np.kron(np.eye(2), h)+2/sv.CHI*np.outer(v, v)+4*scale*d@d.T)


def rhs(p, rho, scale):
    return sv.rhs(p)+1j*p-1j*(rho*(K@p)+scale*intensity(p)[1])


def rank_check(scale):
    import sympy as sp
    from sympy.polys.matrices import DomainMatrix
    from verify_boundary import exact, feedback, blocks

    # Exact original axis pair. v is sqrt(384) times the real state vector.
    z = sp.Matrix([1, sp.I, 0])
    vec = blocks(1)*sp.kronecker_product(z, sp.Matrix([1, 3, 0])).as_mutable()
    for i in range(33):
        if i not in LEFT:
            vec[i] *= sp.I
    v = vec.applyfunc(sp.re).col_join(vec.applyfunc(sp.im))
    y = v[33:, :].col_join(-v[:33, :])
    assert v.dot(v) == 384
    proj = sp.eye(66)-(v*v.T+y*y.T)/384
    left = v.copy()
    for i in range(66):
        if i % 33 not in LEFT:
            left[i] = 0
    u, w = exact(U), exact(V)
    d = (u.T*sp.diag(*(u*vec))-w.T*sp.diag(*(w*vec)))
    d = d.applyfunc(sp.re).col_join(d.applyfunc(sp.im))
    h = exact(sv.H0)-sp.eye(33)+21*feedback("filtered")
    t = sp.diag(exact(sv.V), exact(sv.V))*v
    j = sp.kronecker_product(sp.Matrix([[0, 1], [-1, 0]]), sp.eye(33))
    j = j*(sp.diag(h, h)+(sp.Rational(616, 59)*t*t.T+4*scale*d*d.T)/384)
    np.testing.assert_allclose(np.array(j, float), jacobian(state(sv.Z, Y, np.pi/2), 21, scale), atol=1e-13)
    m = proj*j*proj
    a = DomainMatrix.from_Matrix(m).to_field()
    row = DomainMatrix.from_Matrix(left.T*m).convert_to(a.domain)
    b = a*a
    ranks = [a.rank(), b.rank(), (b*a).rank(), b.vstack(row).rank()]
    assert ranks == ([46, 44, 44, 44] if scale else [35, 34, 34, 35])
    extra = {}
    if scale:
        # A nonzero rank increment counts independent secular slopes visible in a read.
        for key, read in [("individual_tiles", sp.eye(33)), ("separate_grades", u.col_join(w)),
                          ("coherent_difference", u-w)]:
            dv = sp.diag(*(read*vec))*read
            rows = dv.applyfunc(sp.re).row_join(dv.applyfunc(sp.im))*m
            test = b.vstack(DomainMatrix.from_Matrix(rows).convert_to(a.domain))
            extra[key] = test.rank()-ranks[1]
        assert list(extra.values()) == [2, 0, 2]
        save(HERE/"observability.csv", [extra])
    return dict(scale=scale, rank=ranks[0], rank_square=ranks[1], rank_cube=ranks[2],
                rank_augmented=ranks[3])


def simulate(rho, span, tol):
    _, split, swing, path = orbit(rho, .001)
    p0 = path(0.)
    times = np.linspace(0, span, 4*span+1)
    sol = solve_ivp(lambda t, p: rhs(p, rho, 1), (0., span), p0, method="DOP853",
                    rtol=tol, atol=tol*.01, t_eval=times)
    assert sol.success
    a = np.sum(abs(sol.y[LEFT])**2, axis=0)
    e = np.array([sv.energy(p)+rho*np.vdot(p, K@p).real+intensity(p)[0] for p in sol.y.T])
    err = np.max(abs(e-e[0]))
    assert err < 2e-8 and max(abs(np.sum(abs(sol.y)**2, axis=0)-1)) < 2e-9
    exact = .5+swing*np.sin(split*times)
    return a, exact


def main(draw):
    save(HERE/"ranks.csv", [rank_check(k) for k in (0, 1)])
    spectra = []
    rng = np.random.default_rng(621)
    for name, z in states():
        p, x = state(z, Y, np.pi/2), sv.embed(z)@X
        assert np.linalg.norm(intensity(p)[1])+np.linalg.norm(intensity(x)[1]) < 1e-14
        residual = np.linalg.norm(COHERENT@p-np.vdot(p, COHERENT@p)*p)
        assert residual > .02
        for rho in (0, 13, 17, 21, 30, 40):
            j = jacobian(p, rho, 1)
            v = rng.normal(size=33)+1j*rng.normal(size=33)
            v /= np.linalg.norm(v)
            eps = 1e-7
            diff = real((rhs(p+eps*v, rho, 1)-rhs(p-eps*v, rho, 1))/(2*eps))
            assert np.linalg.norm(diff-j@real(v)) < 5e-6
            growth = max(np.linalg.eigvals(j).real)
            assert (growth > 1e-6) == (rho in (0, 13, 40))
            spectra.append(dict(orientation=name, rho=rho, growth=float(growth) if growth>1e-6 else 0.,
                                pilot_residual=float(residual)))
    save(HERE/"spectra.csv", spectra)
    rows = []
    traces = {}
    for rho in (17, 21, 30):
        a, control = simulate(rho, 200, 2e-9)
        fine, _ = simulate(rho, 200, 2e-11)
        assert np.max(abs(a-fine)) < 1e-7
        traces[rho] = (fine, control)
        rows.append(dict(rho=rho, duration=200, samples=len(a),
                         return_only_max_shift=round(float(max(abs(control-.5))), 7),
                         with_intensity_max_shift=round(float(max(abs(fine-.5))), 7)))
    save(HERE/"simulation.csv", rows)
    print(rows)
    if draw:
        plot(traces)


def plot(traces):
    import matplotlib.pyplot as plt
    ink, blue, green = "#142D47", "#2455A5", "#007C70"
    plt.rcParams.update({"text.color": ink, "axes.labelcolor": ink, "xtick.color": ink,
                         "ytick.color": ink, "font.size": 10, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.spines.left": False,
                         "axes.spines.bottom": False})
    fig = plt.figure(figsize=(10, 9))
    fig.text(.07, .947, "FIELD DYNAMICS    /    NUCLEAR SHELL CLOSURE LAB                                         TEST 62",
             color=green, weight="bold")
    fig.text(.07, .889, "Comparing local intensity restrains drift", size=22, weight="bold")
    fig.text(.07, .849, "The same initial disturbance with two different boundary interactions, at return strength 21.", size=11)
    a = fig.add_axes([.114, .535, .81, .227])
    t = np.linspace(0, 200, 801)
    fine, control = traces[21]
    a.plot(t, 100*(control-.5), label="Filtered return alone", color=blue, lw=2.5)
    a.plot(t, 100*(fine-.5), label="With intensity comparison", color=green, lw=2.3)
    a.set(xlim=(0, 200), ylim=(-.5, 6), xlabel="Time in model units", ylabel="Shift in percentage points")
    a.set_title("Chamber A norm share relative to 50%", loc="left", weight="bold", pad=12)
    a.legend(loc="upper left", frameon=False)
    b = fig.add_axes([.114, .215, .81, .2])
    b.set_title("Largest sampled deviation at each return strength", loc="left", weight="bold", pad=10)
    b.set(ylim=(-.55, 2.55), xlim=(0, 16.5), xlabel="Absolute shift in percentage points")
    for i, (r, curves) in enumerate(traces.items()):
        for j, data in enumerate(curves):
            v = 100*max(abs(data-.5))
            y = 2-i+.16*(2*j-1)
            b.barh(y, v, height=.25, color=blue if j else green)
            b.text(v+.13, y, f"{v:.3f}", va="center", size=9)
    b.set_yticks([2, 1, 0], ["ρ = 17", "ρ = 21", "ρ = 30"])
    for ax, axis in [(a, "y"), (b, "x")]:
        ax.set_axisbelow(True)
        ax.grid(axis=axis, color="#DCE6EA")
        ax.tick_params(length=0, pad=6)
    fig.text(.07, .107, "The added term removes linear drift in this observable. Other neutral modes remain.", weight="bold", size=11)
    fig.text(.07, .064, "Initial exchange weights 50.05% and 49.95%   /   801 samples   /   Unit intensity coefficient, no scalar reference")
    fig.text(.07, .035, "The model has no physical time calibration. These finite trajectories do not establish long-term stability.", size=10)
    for ext in ("pdf", "png"):
        fig.savefig(HERE/f"intensity-lock.{ext}", dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--plot", action="store_true")
    main(parser.parse_args().plot)
