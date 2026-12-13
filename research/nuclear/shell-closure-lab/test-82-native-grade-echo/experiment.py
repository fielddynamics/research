"""Regenerate numerical checks and the conditional AME2020 comparison."""
import csv
import json

import numpy as np
from scipy.linalg import expm, svd
from echo import Echo, G_FAST, Z, MID, HERE, sv
from matter import inputs, C_XI, STENCIL, read


def unit(rng, n):
    v = rng.normal(size=n) + 1j*rng.normal(size=n)
    return v/np.linalg.norm(v)


def trials(e):
    rng = np.random.default_rng(8201)
    errors = []
    for _ in range(16):
        x = unit(rng, 21)
        z = e.pack(x)
        initial = np.sqrt(e.n)*z@e.code.T
        evolved = np.array([e.evolve(y).y[:, -1] for y in initial])
        target = x.copy()
        target[MID] *= -1
        errors.append(np.linalg.norm(e.decode(evolved)-target))
    return dict(trials=len(errors), max_error=float(max(errors)))


def sensitivity(e, name):
    out = []
    for b in np.linspace(0, 1, 9):
        z = np.sqrt([b,0,0,1-b,0,0,0,0])
        generator = e.generator(z)
        _, sigmas, vh = svd(expm(e.time*generator))
        y = e.analytic(z,0)
        direction = vh[0,:33] + 1j*vh[0,33:]
        end = e.evolve(y).y[:, -1]
        perturbed = e.evolve(y+1e-7*direction).y[:, -1]
        out.append(dict(branch=name, bright_fraction=b,
                        max_real_eigenvalue=np.linalg.eigvals(generator).real.max(),
                        linear_peak_gain=sigmas[0],
                        finite_perturbation_gain=np.linalg.norm(perturbed-end)/1e-7,
                        error=np.linalg.norm(end-e.analytic(z,e.time))))
    return out


def write(name, rows):
    with (HERE/name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def inventory(p, q, sign=1):
    # Project two serial pair prefixes into the Test 81 invariant contrasts.
    x = Z[:p%64].sum(axis=0) + sign*Z[:q%64].sum(axis=0)
    norm = np.linalg.norm(x)
    if norm < 1e-12:
        return np.zeros(21)
    return x/norm


def power(p, q, sign=1):
    return float(np.linalg.norm(inventory(p,q,sign)[MID])**2)


def free_scale_floor(vals, residuals):
    # Sum of absolute values is convex and piecewise linear. Its minimum
    # occurs at a knot unless it is constant, in which case zero suffices.
    use = abs(vals)>1e-12
    knots = np.r_[0., residuals[use]/vals[use]]
    return float(np.mean(abs(knots[:, None]*vals-residuals),axis=1).min())


def mass_test(e):
    sites, rows, obs = inputs()
    scale = -e.delta*C_XI
    results = []
    for (p,q,d),row,y in zip(sites[:400], rows, obs):
        def contrast(sign):
            return sum(w*power(p+d*i,q+d*j,sign) for i,j,w in STENCIL)
        residual = y-float(row['previous'])
        results.append(dict(Z=2*p,N=2*q,transfer=int(row['transfer']),
                            matched=int(row['matched']),residual_MeV=residual,
                            baseline=0.,prior=float(row['constant'])-float(row['previous']),
                            aligned=scale*contrast(1),opposed=scale*contrast(-1)))
    write('responses.csv', results)
    scores = {}
    for label in ['transfer','matched']:
        sub = [r for r in results if r['transfer'] and (label=='transfer' or r['matched'])]
        scores[label] = {'count':len(sub)}
        for key in ('baseline','prior','aligned','opposed'):
            vals = np.array([r[key] for r in sub])
            target = np.array([r['residual_MeV'] for r in sub])
            diff = vals-target
            scores[label][key] = dict(mae=float(np.mean(abs(diff))),
                                       rms=float(np.sqrt(np.mean(diff**2))),
                                       nonzero=int(sum(abs(vals)>1e-10)))
            if key in ('aligned','opposed'):
                scores[label][key]['free_scale_floor'] = free_scale_floor(vals,target)
    return scores


def alpha_comparison(e):
    mass = {(int(r['Z']),int(r['N'])):float(r['mass_excess_keV'])/1000
            for r in read('data/ame2020_mass_excess.csv')}
    out = []
    for k in range(1,6):
        extra = power(k,k)-k*power(1,1)
        out.append(dict(alpha_count=k, middle_power=power(k,k),
                        echo_only_MeV=-e.delta*C_XI*extra,
                        AME2020_MeV=k*mass[2,2]-mass[2*k,2*k]))
    write('alpha.csv',out)
    return out


def summary(e):
    return dict(gain=float(e.g), time=float(e.time), norm_squared=float(e.n),
                h=float(e.h), reference_plus_fraction=float(e.w),
                energy_difference=float(e.delta), conditional_MeV=float(-C_XI*e.delta))


if __name__ == '__main__':
    slow = Echo()
    fast = Echo(G_FAST,1)
    write('sensitivity.csv',sensitivity(slow,'four')+sensitivity(fast,'one'))
    alpha_comparison(slow)
    result = dict(four=summary(slow),one=summary(fast),
                  full_graph=trials(slow), mass_scores=mass_test(slow))
    output = json.dumps(result, indent=2)+'\n'
    (HERE/'results.json').write_text(output)
    print(output)
