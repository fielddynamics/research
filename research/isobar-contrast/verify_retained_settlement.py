"""Conditional four-port settlement model. Run with --plot for PDF and PNG."""
import argparse
from fractions import Fraction
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, minimize

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / 'receiver-energy.json').read_text())
ALPHA = DATA['alpha_binding_MeV']
# AME2020 neutral atom excesses (keV), He, Be, C and O, in that order.
MASSES = list(map(Fraction, ['2424.91587', '4941.672', '0', '-4737.00217']))
OBS = [float((n * MASSES[0] - m) / 1000) for n, m in enumerate(MASSES, 1)]
COMMON = np.ones((4, 4)) / 4
DIFF = np.eye(4) - COMMON


EPS = 2/17


def boundary(rho):
    # Equal squared response diverted from each isolated input, with
    # normalized cross-inner-product rho between the four boundary reads.
    return 1-EPS*(1-rho), 1-EPS*(1+3*rho)


def block(n, u, c, direct=True, drive=1.):
    """Return optimum work per cell, local share and receiver magnitude."""
    p = ((4-n)*u + n*c)/4
    a = np.sqrt(n*p)
    b = brentq(lambda b: b/(1-b) - drive + p*b*(int(direct)-1/(1+a*b)),
               0, .9, xtol=1e-15)
    s = a*b
    return ((1+drive)*b + np.log1p(-b) + (s-np.log1p(s)-int(direct)*s*s/2)/n,
            b, s/(1+s))


def evaluate(u, c, direct=True, drive=1.):
    rows = [block(n, u, c, direct, drive) for n in range(1, 5)]
    j, b, q = np.transpose(rows)
    work = np.arange(1, 5)*(j-j[0])
    return dict(u=u, c=c, direct=direct, drive=drive, share=b.tolist(),
                receiver_norm=q.tolist(), work_per_cell=j.tolist(),
                compact_release=work.tolist(), MeV_per_unit=ALPHA/j[0],
                compact_MeV=(work*ALPHA/j[0]).tolist())


def partitions(n):
    """All unlabeled groupings of labeled cells, without repeated group orders."""
    if n == 0:
        yield ()
        return
    for part in partitions(n-1):
        yield part + ((n-1,),)
        for i, group in enumerate(part):
            yield part[:i] + (group + (n-1,),) + part[i+1:]


def independent(n, u, c, direct, rng):
    """Minimize with n distinct b and four receiver coordinates, without reduction."""
    T = (np.sqrt(u)*DIFF + np.sqrt(c)*COMMON)[:, :n]

    def cost(y):
        b, q = y[:n], y[n:]
        z = T @ b
        r = np.linalg.norm(q)
        if r >= 1:
            return np.inf, np.zeros_like(y)
        value = (-2*b - np.log1p(-b)).sum() - r - np.log1p(-r) - q@z
        value += .5*int(direct)*(z@z)
        grad = np.r_[b/(1-b) - 1 + T.T@(int(direct)*z-q), q/(1-r)-z]
        return value, grad

    # Small independent starting perturbations remove any imposed symmetry.
    y = np.r_[rng.uniform(.32, .59, n), rng.uniform(-.06, .06, 4)]
    sol = minimize(cost, y, jac=True, method='SLSQP',
                   bounds=[(0, .92)]*n + [(-.95, .95)]*4,
                   options={'ftol': 1e-14, 'maxiter': 300})
    j, b, q = block(n, u, c, direct)
    err = abs(sol.fun+n*j)
    spread = max(abs(sol.x[:n]-b).max(), abs(np.linalg.norm(sol.x[n:])-q))
    assert sol.success and err < 1e-10 and spread < 2e-6, (n, u, c, sol)
    return err, spread


def mixtures(rng):
    """Optimize random partial sharing over all partitions, including asymmetric ones."""
    worst, count = 0., 0
    parts = list(partitions(4))
    assert len(set(parts)) == len(parts) == 15
    for u, c in [(1., 0.), (1., .48), (.2, .9), (.3, .3), boundary(1.)]:
        T = np.sqrt(u)*DIFF + np.sqrt(c)*COMMON
        best = max(sum(len(g)*block(len(g), u, c)[0] for g in part)
                   for part in parts)
        for _ in range(8):
            weights = rng.dirichlet(np.full(15, .3))
            grams, w = [], []
            for part, weight in zip(parts, weights):
                for g in part:
                    t = np.zeros_like(T)
                    t[:, g] = T[:, g]
                    grams.append(t.T@t)
                    w.append(weight)
            grams, w = np.array(grams), np.array(w)

            def energy(b):
                gb = grams @ b
                s = np.sqrt(np.maximum(gb @ b, 0))
                h = s*s/2-s+np.log1p(s)
                return ((-2*b-np.log1p(-b)).sum()+w@h,
                        b/(1-b)-1+(w*s/(1+s))@gb)

            result = minimize(energy, rng.uniform(.25, .65, 4), jac=True,
                              bounds=[(0, .95)]*4, method='L-BFGS-B',
                              options={'ftol': 1e-15, 'gtol': 1e-10})
            assert np.max(abs(result.jac)) < 1e-6 and -result.fun <= best+1e-11
            worst = max(worst, float(np.ptp(result.x)))
            count += 1
    return dict(partitions=len(parts), asymmetric_mixtures=count,
                largest_local_share_spread=worst)


def checks():
    assert OBS == list(DATA['observed_extra_binding_MeV'].values())
    rng = np.random.default_rng(1612)
    errors = [independent(n, u, c, direct, rng) for direct in [True, False]
              for n in range(1, 5) for u, c in
              [(1, 0), (0, 1), (1, .48), (1, 1), (0, 0), *rng.random((8, 2))]]
    count = 0
    for u in np.linspace(0, 1, 41):
        for c in np.linspace(0, 1, 41):
            _, pair, triple, four = evaluate(u, c)['compact_release']
            if c <= u:
                assert four >= 2*triple - 1e-13
            else:
                assert max(pair, triple, four) < 0
            count += 1
    return dict(gain_grid_points=count, independent_minimizations=len(errors),
                max_energy_error=max(e[0] for e in errors),
                max_share_error=max(e[1] for e in errors), **mixtures(rng))


def calculate():
    cases = {'contrast': (1., 0.), 'equal': (1., 1.), 'common': (0., 1.)}
    for key in ['full', 'filtered']:
        kernel = DATA[key]['projected_kernel']
        u, c = kernel['contrast'], kernel['common']
        assert np.isclose(kernel['diagonal'], (3*u+c)/4)
        assert np.isclose(kernel['off_diagonal'], (c-u)/4)
        cases[key] = (u, c)
        cases[key+'_normalized'] = (u/c, 1.)
    roots = [brentq(lambda c: evaluate(1., c)['compact_release'][i], 0, 1)
             for i in (1, 2, 3)]
    assert roots[0] < roots[1] < roots[2]
    critical = [brentq(lambda rho: evaluate(*boundary(rho))['compact_release'][i],
                        0, 1) for i in (2, 3)]
    assert 0 < critical[1] < critical[0] < 1
    for rho in np.linspace(-1/3, 1, 101):
        u, c = boundary(rho)
        T = np.sqrt(u)*DIFF + np.sqrt(c)*COMMON
        D = EPS*((1-rho)*np.eye(4)+rho*np.ones((4, 4)))
        np.testing.assert_allclose(T.T@T+D, np.eye(4), atol=1e-14, rtol=0)
        assert np.linalg.eigvalsh(D).min() >= -1e-14
        for n in range(1, 5):
            b = np.r_[np.ones(n), np.zeros(4-n)]
            np.testing.assert_allclose(b@D@b/n, EPS*(1+(n-1)*rho), atol=1e-14)
    cases.update(independent_boundary=boundary(0.), shared_boundary=boundary(1.),
                 amplitude_control=(1., (1-4*EPS)**2))
    _, pair, triple, four = evaluate(*boundary(1.))['compact_release']
    assert pair < 0 < triple < four
    assert np.isclose((13/21)/(1+13/21), .5-EPS)
    return dict(ame_extra_MeV=OBS,
                impedance=dict(epsilon=EPS, coherence_zeroes_n34=critical,
                               shared_diverted_fractions=[n*EPS for n in range(1,5)],
                               local_shift_only_contrast=evaluate(1., 0., drive=13/21),
                               local_shift_only_full=evaluate(*cases['full'], drive=13/21)), ame_Q4_minus_2Q3_MeV=round(OBS[3]-2*OBS[2], 9),
                full_energy={k: evaluate(*v) for k, v in cases.items()},
                coupling_only={k: evaluate(*v, False) for k, v in cases.items()},
                u1_zeroes_c_for_n234=roots, u1_pair_threshold=evaluate(1., roots[0]),
                checks=checks())


def plot(data):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.ticker import MultipleLocator

    ink, gray = '#172f44', '#425d71'
    colors = ['#a64718', '#126e69', '#304da4']
    plt.rcParams.update({'font.size': 10, 'text.color': ink, 'axes.labelcolor': ink,
                         'xtick.color': gray, 'ytick.color': gray, 'pdf.fonttype': 42})
    fig = plt.figure(figsize=(11, 6.1), facecolor='white')
    fig.text(.065, .91, 'Four helium cells and the 2/17 boundary', fontsize=20,
             weight='bold')
    fig.text(.065, .855, 'One local settlement per cell   /   One collective receiver   /   Equal boundary weights',
             color=gray, fontsize=11)
    ax = fig.add_axes([.075, .245, .43, .49])
    bx = fig.add_axes([.60, .245, .35, .49])
    for panel in (ax, bx):
        panel.spines[['left', 'top', 'right']].set_visible(False)
        panel.spines['bottom'].set_color('#bccbd4')
        panel.tick_params(length=0, pad=6)
        panel.grid(axis='y', color='#e0e7ea', lw=.8)
        panel.set_axisbelow(True)
        panel.axhline(0, color=gray, lw=.9)
    ax.set_title('A    How much coherence is needed?', loc='left', weight='bold', pad=14)
    x = np.linspace(0, 1, 351)
    ys = np.array([evaluate(*boundary(rho))['compact_MeV'][1:] for rho in x])
    lo, hi = data['impedance']['coherence_zeroes_n34'][0], 1.
    ax.axvspan(lo, hi, color='#d8ece4', zorder=-1)
    for y, label, color in zip(ys.T, ['⁸Be', '¹²C', '¹⁶O'], colors):
        ax.plot(x, y, color=color, lw=2.4, label=label)
    ax.legend(ncol=3, frameon=False, loc='upper left', columnspacing=.9, handlelength=1.4)
    ax.axvline(lo, color='#145a4b', lw=.9, ls='--')
    ax.text(lo-.02, -4.7, 'ρ = 0.9474', ha='right', color='#145a4b', fontsize=10)
    ax.set(xlim=(0,1), ylim=(-5.25,2.05), ylabel='Compact release  (MeV)',
           xlabel='Boundary coherence ρ   ·   independent to fully shared')
    ax.xaxis.set_major_locator(MultipleLocator(.2))
    bx.set_title('B    A test independent of scale', loc='left', weight='bold', pad=14)
    bx.axhspan(0, .17, color='#e8effb')
    bx.text(.5, .105, 'Allowed by the model', ha='center', color=colors[2], weight='bold')
    bx.text(.5, .056, 'if three bind and two separate', ha='center', color=colors[2])
    delta = data['ame_Q4_minus_2Q3_MeV']
    bx.scatter([.5], [delta], s=80, c=colors[0])
    bx.text(.5, delta+.03, f'AME2020    {1000*delta:+.2f} keV', ha='center',
            weight='bold', color=colors[0])
    bx.set(xlim=(0,1), ylim=(-.155,.17), xticks=[], yticks=[-.1,-.05,0,.05,.1,.15],
           ylabel=r'$Q_4 - 2Q_3$  (MeV)', xlabel='2 × ¹²C → ¹⁶O + 2 × ⁴He')
    fig.text(.065, .085, 'A   The shaded interval gives a compact pair above threshold and bound triples and quartets. Helium sets the energy unit.', color=gray, fontsize=9.5)
    fig.text(.065, .047, 'B   The inequality holds for all common and contrast gains in the model. It excludes the measured rearrangement energy.', color=gray, fontsize=9.5)
    for suffix in ['pdf', 'png']:
        fig.savefig(HERE / ('retained-settlement.'+suffix), dpi=180)
    plt.close(fig)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plot', action='store_true')
    args = parser.parse_args()
    report = calculate()
    (HERE / 'retained-settlement.json').write_text(json.dumps(report, indent=2)+'\n')
    print(report['checks'])
    print('Zeroes at u = 1', report['u1_zeroes_c_for_n234'])
    print('Measured Q4 - 2Q3 (MeV)', report['ame_Q4_minus_2Q3_MeV'])
    if args.plot:
        plot(report)
