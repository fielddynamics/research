"""Four directly coupled circular inputs. Run with --plot to regenerate the figure."""
import argparse
from decimal import Decimal as D, getcontext
from itertools import combinations, product
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

from verify_four_reads import port, SIGNS

HERE = Path(__file__).resolve().parent
getcontext().prec = 40


def data():
    # AME2020 neutral-atom excesses in keV from the earlier receiver calculation.
    a = D('28.295662378')
    m = list(map(D, ['2424.91587', '4941.672', '0', '-4737.00217']))
    q = [D(0)]+[(i*m[0]-x)/1000 for i, x in enumerate(m, 1)]
    e = (D(5).sqrt()-2)/2
    delta = 2*q[3]-q[4]
    assert delta == D('.11282957')
    return dict(helium=float(a), epsilon=float(e), one_input_MeV=float(a*e),
                measured_MeV=[float(x) for x in q[2:]],
                golden_baseline_MeV=[float(i*a*e) for i in range(2,5)],
                residual_MeV=[float(q[i]-i*a*e) for i in range(2,5)],
                face_deficit_MeV=float(delta), face_deficit_percent=float(100*delta/(2*q[3])),
                universal_pair_violation_MeV=float(q[3]-3*q[2]),
                per_input_ceiling_from_faces=float(delta/2),
                per_input_ceiling_from_pair=float(q[2]-q[3]/3))


def polar_basis(native):
    H = native['H']
    e, v = np.linalg.eigh(H)
    triplet = np.isclose(e, e[1], atol=1e-12, rtol=0)
    assert sum(triplet) == 3
    P = v[:, triplet] @ v[:, triplet].T
    Y = P[:, native['V']]/np.sqrt(P[33,33])
    np.testing.assert_allclose(Y.T@Y, np.eye(3), atol=1e-13)
    np.testing.assert_allclose(H@Y, e[1]*Y, atol=1e-13)
    _, inversion = port.port_geometry(native)
    np.testing.assert_allclose(inversion@Y, -Y, atol=1e-13)
    return e[1], Y


def network(native, W, n, opposite):
    # The port from i to j is labeled j. Match outer tiles by transposing i and j.
    def face(i, j, offset):
        labels = [i]+[k for k in range(4) if k not in (i, j)]
        return [native['idx'][j+offset, k+offset] for k in labels]+[native['base'][j+offset]]
    K = np.zeros((36*n, 36*n))
    for i, j in combinations(range(n), 2):
        left = 36*i+np.array(face(i, j, 0))
        right = 36*j+np.array(face(j, i, 4 if opposite else 0))
        K[np.ix_(left, right)] = W
        K[np.ix_(right, left)] = W.T
    return K


def states(Y, hand):
    axes = SIGNS[:len(hand)]
    u = axes*np.array([1,-1,0])/np.sqrt(2)
    v = np.cross(axes/np.sqrt(3), u)
    h = (u+1j*np.array(hand)[:, None]*v).T/np.sqrt(2)
    F = np.zeros((36*len(hand), len(hand)), complex)
    for i in range(len(hand)):
        F[36*i:36*i+36, i] = Y @ h[:,i]
    np.testing.assert_allclose(F.conj().T@F, np.eye(len(hand)), atol=1e-13)
    return F, h


def envelope(B):
    """A feasible phase set and a semidefinite upper bound for every phase."""
    n = len(B)
    def f(theta):
        z = np.exp(1j*theta)
        local = z.conj()*(B@z)
        return -local.real.sum(), -2*local.imag

    eig, vec = np.linalg.eigh(B)
    starts = [np.zeros(n), np.angle(vec[:,-1]), 2*np.pi*np.arange(n)/n]
    best = min((minimize(f, x, jac=True, method='BFGS', tol=1e-12)
                for x in starts), key=lambda res: res.fun)
    z = np.exp(1j*best.x)
    d = (z.conj()*(B@z)).real
    shift = max(0., -np.linalg.eigvalsh(np.diag(d)-B)[0])
    cap = min(n*eig[-1], d.sum()+n*shift, abs(B).sum())
    assert -best.fun <= cap + 1e-10
    return float(-best.fun), float(cap), z


def audit():
    r = data()
    native = port.load_geometry()
    lam, Y = polar_basis(native)
    scale = r['helium']/abs(lam)
    r.update(eigenvalue=lam, MeV_per_unit=scale)
    results = {}
    rng = np.random.default_rng(416)
    checks, patterns = 0, 0
    worst = 0.
    for label, W in [('full',port.FULL), ('filtered',port.FILTERED)]:
        for opposite in (False, True):
            branch = []
            for n in (2, 3, 4):
                K = network(native, W, n, opposite)
                H = np.kron(np.eye(n),native['H'])-K
                low, high = -np.inf, -np.inf
                for hand in product([1,-1], repeat=n):
                    F, h = states(Y, hand)
                    B = scale*(F.conj().T @ K @ F)
                    value, cap, z = envelope(B)
                    patterns += 1
                    high = max(high, cap)
                    if value > low:
                        low = value
                        best_split = min(hand.count(-1),hand.count(1))
                    for phase in [z, *np.exp(1j*rng.uniform(0,2*np.pi,(5,n)))]:
                        psi = F @ phase
                        direct = scale*(n*lam-np.vdot(psi,H@psi).real)
                        projected = np.vdot(phase, B@phase).real
                        worst = max(worst, abs(projected-direct))
                        assert abs(direct-projected) < 1e-10 and direct <= cap+1e-10
                        if len(set(hand)) == 1:
                            J = B[0,1].real
                            np.testing.assert_allclose(B, J*(np.ones((n,n))-np.eye(n)), atol=1e-13)
                            S = abs(phase.sum())**2
                            np.testing.assert_allclose(projected, J*(S-n), atol=1e-12)
                            np.testing.assert_allclose(np.linalg.norm(h@phase)**2, (4*n-S)/3,
                                                       atol=1e-12)
                            if n == 4:
                                np.testing.assert_allclose(np.linalg.norm(h@phase)**2,
                                                           (3*n-projected/J)/3, atol=1e-12)
                        checks += 1
                assert high-low < 1e-9, (label,opposite,n,low,high)
                branch.append(dict(cells=n, maximum_MeV=low, upper_MeV=high,
                                   minority_count=best_split, same_hand_J_MeV=J))
            results[label+('_opposite' if opposite else '_same')] = branch
    r.update(branches=results, handedness_cases=patterns, phase_checks=checks,
             max_projection_error_MeV=worst)
    return r



def plot(r):
    import matplotlib.pyplot as plt
    navy, teal, orange, gray = '#152f46','#007469','#b64d1f','#43576c'
    plt.rcParams.update({'text.color':navy, 'axes.labelcolor':gray, 'xtick.color':gray,
                         'ytick.color':gray, 'font.size':10, 'pdf.fonttype':42,
                         'axes.spines.top':False,'axes.spines.right':False,
                         'axes.edgecolor':'#bfcbd5'})
    fig, (a,b) = plt.subplots(1,2,figsize=(11.6,5.65))
    fig.subplots_adjust(left=.074,right=.96,top=.73,bottom=.24,wspace=.3)
    fig.text(.052,.897,'When four vortices rotate together',weight='bold',fontsize=21)
    fig.text(.053,.826,'A tetrahedral model with four local phases, six direct links and a central directional response',fontsize=11,color=gray)
    theta = np.linspace(0,np.pi,181)
    # Two co-rotating pairs with a relative phase offset.
    S = 16*np.cos(theta/2)**2
    a.plot(np.degrees(theta), (S-4)/12*100,lw=2.5,color=teal,label='Direct work')
    a.plot(np.degrees(theta), (16-S)/16*100,lw=2.5,color=orange,label='Central signal')
    a.set(xlim=(0,180), xticks=[0,45,90,135,180],ylim=(-40,112),
          xlabel='Phase difference between two pairs (degrees)',
          ylabel='Fraction of each maximum (%)')
    a.legend(frameon=False,loc='lower left')
    a.set_title('A    What synchronizing the phases does',loc='left',weight='bold',pad=12)
    a.axhline(0,color=gray,lw=.7)
    x=np.arange(3)
    for dx,values,label,color in [(-.17,r['measured_MeV'],'AME2020',navy),
            (.17,[row['maximum_MeV'] for row in r['branches']['full_same']],'Six-link model',teal)]:
        b.bar(x+dx,values,width=.31,label=label,color=color)
        for i,y in enumerate(values):
            b.text(i+dx,y+(.38 if y>0 else -.99),f'{y:.2f}',ha='center',color=color,weight='bold')
    b.axhline(0,color=gray,lw=.7)
    b.set(xticks=x, xticklabels=['⁸Be','¹²C','¹⁶O'],ylim=(-1.8,16.5),
          ylabel='Extra binding relative to helium (MeV)')
    b.set_title('B    Does the same rule transfer?',loc='left',weight='bold',pad=12)
    b.legend(loc='upper left',frameon=False)
    for ax in (a,b):
        ax.set_axisbelow(True)
        ax.grid(axis='y',color='#dfe8ee')
    fig.text(.05,.083,'A   Equal handedness on four tetrahedral axes. The central signal measures squared amplitude. Each curve has its own scale.',color=gray,fontsize=9.5)
    fig.text(.05,.042,'B   Full Flower matrix with same-chamber matching. Helium fixes the trial energy scale. The link count is 1, 3 and 6 respectively.',color=gray,fontsize=9.5)
    for suffix in ['pdf','png']:
        fig.savefig(HERE/('tetrahedral-drive.'+suffix),dpi=175)
    plt.close(fig)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plot',action='store_true')
    args = parser.parse_args()
    report = audit()
    (HERE/'tetrahedral-drive.json').write_text(json.dumps(report,indent=2)+'\n')
    print(report['phase_checks'], 'phase tests. Largest projection error (MeV)',
          report['max_projection_error_MeV'])
    if args.plot:
        plot(report)
