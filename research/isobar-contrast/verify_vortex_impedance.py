"""Four individual vortex ports. Exact propagation moments and conditional work."""
import argparse
from itertools import product
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, minimize
from verify_four_reads import SIGNS, port
from verify_receiver_energy import native_matrices, star
from verify_retained_settlement import ALPHA, EPS, OBS, block

HERE = Path(__file__).resolve().parent
N = SIGNS/np.sqrt(3)
U = SIGNS * np.array([1, -1, 0])/np.sqrt(2)
V = np.cross(N, U)
J1 = block(1, 1-EPS, 1-EPS)[0]
SCALE = ALPHA/J1


def circular(hand):
    """Each column is a normalized transverse vector in the common frame."""
    return (U + 1j*np.asarray(hand)[:, None]*V).T / np.sqrt(2)


def propagation():
    # All four leaves stay attached. Drive the two real tangents of each Origin.
    h, bonds = native_matrices()  # also checks all 24 port symmetries
    native = port.load_geometry()
    O = native['O']
    B = np.zeros((180, 8), dtype=np.int64)
    tangent = []
    for i, s in enumerate(SIGNS):
        u = s*np.array([1, -1, 0])
        t = np.column_stack([u, np.cross(s, u)])
        tangent.append(t)
        B[36*(i+1)+np.asarray(O[1:]), 2*i:2*i+2] = t
    target = np.vstack([np.zeros(8, dtype=int), np.hstack(tangent)])
    result = {}
    for name, links in bonds.items():
        H = star(h, links)
        M = np.rint(54*H).astype(np.int64)
        np.testing.assert_allclose(M/54, H, atol=1e-15, rtol=0)
        # Upper bound on every intermediate entry through order five.
        assert 2*int(np.max(np.abs(M).sum(axis=1)))**5 < 2**63
        y = B.copy()
        for k in range(1, 6):
            y = M@y
            expected = -(8*54**5//9)*target if name == 'full' and k == 5 else 0
            np.testing.assert_array_equal(y[O], expected)
        e, vec = np.linalg.eigh(H)
        transfer = vec[O]
        src = vec.T@B
        err = 0.
        for t in np.linspace(0, 24, 121):
            r = (transfer * np.exp(-1j*t*e)) @ src
            g = np.vdot(target, r)/np.vdot(target, target) if name == 'full' else 0.
            err = max(err, np.max(np.abs(r-g*target)))
        assert err < 1e-11
        result[name] = dict(tangent_moments_first_four_zero=True,
                            fifth_moment='-8/9' if name == 'full' else '0',
                            samples=121, max_transfer_residual=float(err))
    return result


def ceiling(lam):
    """Monotonicity of H gives a relaxed bound attained for flat top modes."""
    p = 1-EPS*lam
    j = block(4, p, p)[0]
    return 4*SCALE*(j-J1)


def solve(G, phases):
    # Minimize at fixed phases with all four local responses free to vary.
    z = np.exp(1j*np.asarray(phases))
    gram = (z.conj()[:, None]*G*z[None, :]).real
    A = np.eye(4)-EPS*gram
    assert np.linalg.eigvalsh(A).min() > .52

    def energy(b):
        s = np.sqrt(b @ A @ b)
        h = s*s/2-s+np.log1p(s)
        return ((-2*b-np.log1p(-b)).sum()+h,
                b/(1-b)-1+s/(1+s)*(A@b))

    res = minimize(energy, np.full(4, .47), jac=True, method='L-BFGS-B',
                   bounds=[(0., .95)]*4, options={'ftol': 1e-15, 'gtol': 1e-11})
    assert np.max(abs(res.jac)) < 1e-6
    b = res.x
    local = EPS*(gram@b)/b
    net = (b*b)@local/(b@b)
    np.testing.assert_allclose(net, EPS*np.vdot(z*b, G@(z*b)).real/(b@b))
    return dict(shares=b.tolist(), local_quadratic_allocations=local.tolist(),
                fraction=net, release_MeV=SCALE*(-res.fun-4*J1))


def audit():
    rng = np.random.default_rng(417)
    result = {}
    spin_checks, random_checks = 0, 0
    for hand in product([1, -1], repeat=4):
        X = circular(hand)
        G = X.conj().T@X
        m = np.array(hand)@N
        cross = np.cross(m, np.eye(3)).T
        np.testing.assert_allclose(X@X.conj().T, 4*np.eye(3)/3+.5j*cross, atol=1e-14)
        for i in range(4):
            for j in range(4):
                expected = (1+hand[i]*hand[j]*(N[i]@N[j]))/2
                np.testing.assert_allclose(abs(G[i, j]), expected, atol=1e-14)
        lam = 4/3+np.linalg.norm(m)/2
        ev, mode = np.linalg.eigh(G)
        np.testing.assert_allclose(ev[-1], lam)
        cap = ceiling(lam)
        spin_checks += 1
        for _ in range(12):
            ph = rng.uniform(-np.pi, np.pi, 4)
            trial = solve(G, ph)
            assert trial['release_MeV'] <= cap + 1e-9
            assert trial['fraction'] <= EPS*lam + 1e-12
            random_checks += 1
        count = min(hand.count(-1), hand.count(1))
        if count != 1:
            ph = [0, 0, np.pi, np.pi] if count == 0 else np.angle(mode[:, -1])
            np.testing.assert_allclose(solve(G, ph)['release_MeV'], cap, atol=1e-9)
        result[str(count)] = dict(largest_eigenvalue=lam, fraction_ceiling=EPS*lam,
                                  compact_release_ceiling_MeV=cap)
    X = circular([1, 1, -1, -1])
    G = X.conj().T@X
    ph = np.array([0., np.pi, -np.pi/6, 5*np.pi/6])
    phase = np.exp(1j*ph)
    np.testing.assert_allclose(G@phase, (4/3+2/np.sqrt(3))*phase, atol=1e-14)
    sweep = [solve(G, ph + np.array([theta, 0, 0, 0])) for theta in
             np.linspace(0, 2*np.pi, 181)]
    np.testing.assert_allclose(sweep[0]['shares'], sweep[-1]['shares'])
    # In the optimal phase frame a sign reversal swaps only 3 and 4.
    b = np.array([point['shares'] for point in sweep])
    np.testing.assert_allclose(b, b[::-1, [0, 1, 3, 2]], atol=1e-7, rtol=0)
    np.testing.assert_allclose([p['release_MeV'] for p in sweep],
                               [p['release_MeV'] for p in sweep[::-1]], atol=1e-10)
    s = np.sqrt((1-np.array([p['fraction'] for p in sweep]))*(b*b).sum(axis=1))
    gain = s/(1+s)
    lhs = (1/((1-b[:, 2])*(1-b[:, 3]))+gain*(1-2*EPS/3))*(b[:, 2]-b[:, 3])
    rhs = gain*(2*EPS/3)*b[:, 0]*np.sin(np.linspace(0, 2*np.pi, len(sweep)))
    mirror_error = float(np.max(abs(lhs-rhs)))
    assert mirror_error < 1e-7
    critical = brentq(ceiling, 1, 4)
    lam = result['2']['largest_eigenvalue']
    assert lam < critical < 4
    absolute = {str(n): n*SCALE*(1-np.log(2)-J1) for n in [3, 4]}
    for n in [3, 4]:
        assert absolute[str(n)] < OBS[n-1]
    np.testing.assert_allclose(absolute['4'], ceiling(1/EPS))
    return dict(passive_ceiling_MeV=absolute, native=propagation(), epsilon=EPS, helium_scale=SCALE,
                handedness_patterns=spin_checks, random_phase_tests=random_checks,
                by_minority_count=result, zero_release_eigenvalue=critical,
                necessary_diverted_fraction=EPS*critical,
                orthogonal_common_channel_minimum=(critical-lam)/(4-lam),
                arbitrary_fixed_diagonal_ceiling_MeV=ceiling(4),
                measured_release_MeV=OBS[3], phase_origin_rad=ph.tolist(),
                max_mirror_identity_error=mirror_error, phase_steps=len(sweep),
                optimal=sweep[0], plus_quarter_turn=sweep[45], minus_quarter_turn=sweep[135],
                one_reversed=sweep[90]), sweep


def plot(report, sweep):
    import matplotlib.pyplot as plt
    navy, gray, teal, gold, blue = '#162e46', '#445970', '#00776c', '#af5121', '#4755ac'
    plt.rcParams.update({'font.size':10, 'font.family':'DejaVu Sans', 'text.color':navy,
                         'axes.labelcolor':gray, 'xtick.color':gray, 'ytick.color':gray,
                         'axes.spines.top':False, 'axes.spines.right':False,
                         'axes.edgecolor':'#afc2cb', 'pdf.fonttype':42})
    fig, (left, right) = plt.subplots(1, 2, figsize=(11.6, 5.7))
    fig.subplots_adjust(left=.08, right=.965, bottom=.25, top=.735, wspace=.26)
    fig.text(.05, .91, 'Four vortex responses in an oxygen-16 model', fontsize=20, weight='bold')
    fig.text(.05, .84, 'Each port has its own 2/17 boundary weight. The shared response also depends on spin direction and phase.', fontsize=11, color=gray)
    frac = np.array([x['fraction_ceiling'] for x in report['by_minority_count'].values()]+[4*EPS])*100
    left.bar(range(4), frac, color=[navy, navy, teal, '#c3cdda'], width=.65)
    for idx, height in enumerate(frac):
        left.text(idx, height+1, f'{height:.2f}%', ha='center', weight='bold')
    line = report['necessary_diverted_fraction']*100
    left.axhline(line, color=gold, ls='--', lw=1.35)
    left.text(-.34, line+1.55, f'Binding threshold   {line:.2f}%', color=gold)
    left.set(xticks=range(4), xticklabels=['4 + 0', '3 + 1', '2 + 2', 'Aligned\ncontrol'],
             ylabel='Upper bound on diverted drive (%)', ylim=(0,54))
    left.set_title('A    Split by rotation direction', loc='left', pad=12, weight='bold')
    right.set_title('B    Change the phase of one vortex', loc='left', pad=12, weight='bold')
    x = np.linspace(0,360,len(sweep))
    b = np.array([s['shares'] for s in sweep])
    for i, (label, col, ls) in enumerate([('Shifted vortex',gold,'-'),('Same rotation',blue,'--'),('Opposite A',teal,'-'),('Opposite B',navy,':')]):
        right.plot(x, b[:, i], lw=2.4, color=col, ls=ls, label=label)
    np.testing.assert_allclose(b[:,2], b[::-1,3], atol=1e-7, rtol=0)
    right.set(ylabel='Local settled share', xlabel='Phase shift from optimum (degrees)',
              xlim=(0,360), xticks=[0,90,180,270,360], ylim=(.437,.470))
    right.legend(loc='upper center', bbox_to_anchor=(.5, 1.02), ncol=2, frameon=False, fontsize=8.6, columnspacing=1.1)
    for a in (left,right):
        a.grid(axis='y',color='#e2e9ed')
        a.set_axisbelow(True)
    fig.text(.05,.095,'A   The aligned control permits four parallel responses. A tetrahedron of transverse circular inputs cannot reach it.', color=gray)
    fig.text(.05,.047,'B   All four local shares relax at each phase in the 2 + 2 configuration. Reversing the phase shift swaps the two opposite responses.',color=gray)
    for suffix in ['png', 'pdf']:
        fig.savefig(HERE/('vortex-impedance.'+suffix), dpi=175)
    plt.close(fig)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plot', action='store_true')
    args = parser.parse_args()
    report, sweep = audit()
    (HERE/'vortex-impedance.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))
    if args.plot:
        plot(report, sweep)
