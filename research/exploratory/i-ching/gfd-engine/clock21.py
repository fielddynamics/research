"""Study 21. Weak exterior clocks on the moving relay and four-leaf fields."""
import numpy as np

from observer19 import clocks, probe
from registration21 import check_symmetry, SITES, EPS, series
from relay21 import simulate
from tree21 import run
from reference.gfd64.model import act

SITE = 13
START = 10.
FLIPS = (-1, 0, 3)
CONFIGS = tuple((SITE, i) for i in FLIPS)
REFLECT = [0, 2, 1]

def observe(field, g=1., rtol=1e-10):
    base = None if field is None else field.reshape(-1)
    obs = clocks(None, depth=2, configs=CONFIGS, background=base, g=g, rtol=rtol)
    return np.array([[q['t'], q['power']] for q in obs]).T

def sample(vac, field, word, **kwargs):
    time, power = observe(field, **kwargs)
    ppm = (1-vac/time)*1e6
    return dict(word=word, time=time.tolist(), power=power.tolist(),
                ppm=ppm.tolist(), floor=float(np.ptp(ppm)/2))

def snapshot(t, z, start=START):
    assert not z[0,SITE].any()
    index, = np.flatnonzero(np.isclose(t, start))
    return z[index]

def metadata():
    vac, _ = observe(None)
    t, z = simulate()
    field = snapshot(t, z)
    rows = [sample(vac, field[:,:,w], w) for w in range(4)]
    # Repeat in an interval where the 16-tile read passes at all three sites.
    start = 10.35
    during = sample(vac, snapshot(t, z, start)[:,:,1], 1)
    during['t'] = start
    region = (t>=start-1e-9)&(t<=start+max(during['time'])+.05)
    assert t[region][-1] >= start+max(during['time'])
    assert all(series(z[region,s])['fixed'].min()>2*EPS for s in SITES)
    tree_words = (0, 1)
    quad = snapshot(*run(words=tree_words, duration=START))
    tree = [sample(vac, quad[:,:,j], w) for j,w in enumerate(tree_words)]
    times = np.array([r['time'] for r in rows])
    err = np.max(abs(times - times[[0,2,1,3]][:,REFLECT]))
    assert err < 1e-10
    return dict(t=START, site=SITE, flips=list(FLIPS), vac=vac.tolist(),
                rows=rows, tree=tree, during=during, swap_error=float(err))

def check_finite(field, row, epsilon=1e-5):
    """Check each predicted maximum by evolving finite positive/negative pulses."""
    from scipy.integrate import solve_ivp
    from relay21 import lattice, force

    _, _, h, pairs = lattice(2)
    # Pulse columns are ordered by probe, quadrature, then sign.
    x = np.repeat(field.reshape(-1,1), 12, axis=1)
    a = 132*SITE + np.arange(64)
    v = np.stack([probe(i) for i in FLIPS])
    x[a+64] += epsilon*np.kron(v.T, [[1,-1,1j,-1j]])

    def rhs(t,y):
        return -1j*force(y.reshape(x.shape), h, pairs).ravel()

    def power(y):
        q = y.reshape(x.shape)[a].reshape(64,3,2,2)
        diff = (q[...,0]-q[...,1])/(2*epsilon)
        return np.mean(abs(np.einsum('kip,ik->ip', diff,v))**2, axis=1)

    times = np.array(row['time'])
    offsets = np.array([-1e-5,0.,1e-5])
    ts = times[:,None]+offsets
    sol = solve_ivp(rhs, (0,ts.max()), x.ravel(), method='DOP853',
                    rtol=2e-11, atol=2e-14, dense_output=True)
    assert sol.success
    peak = np.array([[power(sol.sol(t))[i] for t in grid]
                     for i,grid in enumerate(ts)])
    assert np.max(abs(peak[:,1]-row['power']))<1e-7
    assert np.all(peak[:,1,None]>peak[:,[0,2]])

def audit():
    check_symmetry(2)
    for j, k in enumerate(REFLECT):
        assert np.array_equal(act([1,0,2,3])@probe(FLIPS[j]), -probe(FLIPS[k]))
    result = metadata()
    vac = np.array(result['vac'])
    assert abs(vac[1]-vac[2])<1e-11
    for group in ('rows','tree'):
        for r in result[group]:
            print(group, r['word'], np.round(r['ppm'],4),
                  'minimax residual', round(r['floor'],4),flush=True)
            assert r['floor']>15
        signed, left, right = result[group][1]['ppm']
        assert left<0<signed<right and (left+right)/2-signed>75
    early, middle, late = result['during']['ppm']
    assert 0<early<middle<late and result['during']['floor']>80
    print('passing interval', np.round(result['during']['ppm'],4),flush=True)
    field = snapshot(*simulate())[:,:,1]
    r = result['rows'][1]
    # Removing the contact force for the measurement leaves a linear tangent.
    null = sample(vac, field, 1, g=0.)
    assert max(abs(np.array(null['ppm'])))<.001
    # Global background phase rotates the two probe quadratures.
    rotated = sample(vac, field*np.exp(.73j), 1, rtol=1e-11)
    assert max(abs(np.array(rotated['ppm'])-r['ppm']))<.001
    check_finite(field, r)
    quad = snapshot(*run(words=(1,),duration=START))[:,:,0]
    check_finite(quad, result['tree'][1])
    print('PASS reflection, linear null, gauge phase and finite-pulse clocks')

if __name__=='__main__':
    audit()
