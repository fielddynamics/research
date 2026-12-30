"""Study 25 long runs and independent controls. A full regeneration takes several minutes."""
import json
import numpy as np
from bound25 import solve
from core25_data import build, trial, study, seed, run


def complete(depth, end, cache):
    if cache:
        return json.loads((cache/f'full{depth}-{end}.json').read_text())
    x, _, _ = solve(depth,10.)
    return run(depth,x,end,tol=1e-11 if depth==6 else 2e-12)


def generate(cache):
    data = {k:study(k,cache) for k in ('law','bound','fall','aqual','full')}
    data['wide'] = trial('native',seed(),7,72,cache)
    data['compact'] = complete(3,72,cache)
    data['extend'] = complete(5,36,cache)
    data['bigger'] = complete(6,36,cache)
    for key in ('wide','compact','extend','bigger'):
        a=data[key]
        assert a['error'] < 1e-6 and a['peak'] < 1
        n=np.asarray(a['power'])
        np.testing.assert_allclose(n-n[:,:1]+2*np.array(a['source'])+a['flux'],0,atol=1e-6)
    assert abs(data['extend']['power'][-1][0]-data['bound']['rows'][2]['totalPower'])<1e-10
    assert data['wide']['count']==363
    return data


if __name__ == '__main__':
    build('TeamData25','team25_data.js',generate)
